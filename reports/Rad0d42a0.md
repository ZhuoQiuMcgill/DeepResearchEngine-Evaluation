# Build a high-performance AVX2 GEMM

A high-performance double-precision GEMM should combine **cache blocking, panel packing, an AVX2/FMA register microkernel, and parallel ownership of independent output tiles**. The operation is \(C\leftarrow\alpha AB+\beta C\), with approximately \(2MNK\) floating-point operations for an \(M\times K\) by \(K\times N\) product ([Netlib DGEMM specification](https://www.netlib.org/lapack/explore-html/dd/d09/group__gemm_ga1e899f8453bcbfde78e91a86a2dab984.html)). AVX2 processes **four double-precision values per 256-bit vector**, while FMA computes a vector multiply and add with one final rounding ([Intel Vectorization Performance Quantification](https://www.intel.com/content/dam/develop/external/us/en/documents/vectorization-performance-quantifi-755040.pdf#page=4); [Intel C++ Compiler Intrinsics Reference](https://www.intel.com/content/dam/develop/external/us/en/documents/cpp_compiler_classic.pdf#page=1435)). Blocking keeps frequently reused data in progressively faster memory levels instead of repeatedly fetching individual elements from slower memory ([Intel Optimization Reference Manual: Cache Blocking](https://cdrdv2-public.intel.com/671488/248966-Software-Optimization-Manual-V1-048.pdf)). Packing changes strided source panels into layouts that permit contiguous vector loads and cheap broadcasts. On multi-core CPUs, threads should primarily divide ownership of \(C\) tiles while keeping the reduction dimension sequential for each tile, avoiding synchronization-heavy reductions. The exact register and cache block sizes are architecture-specific and must be tuned on the target processor rather than treated as universal AVX2 constants.

## Blocking raises reuse across the memory hierarchy

For non-transposed row-major GEMM,

\[
C_{ij}=\sum_{p=0}^{K-1}A_{ip}B_{pj}.
\]

All six permutations of the three scalar loops produce the same mathematical expression, although they produce very different memory-access patterns; floating-point results can differ slightly because addition is not perfectly associative ([Netlib DGEMM source](https://www.netlib.org/lapack/explore-html/d7/d2b/dgemm_8f_source.html)). A direct implementation is useful as a correctness reference, but it repeatedly accesses strided elements and does not explicitly exploit cache capacity.

Blocking divides the computation into several levels:

\[
\begin{aligned}
A_{\text{block}} &: M_C\times K_C,\\
B_{\text{panel}} &: K_C\times N_C,\\
C_{\text{microtile}} &: M_R\times N_R.
\end{aligned}
\]

The intended placement is **the \(C\) microtile in registers, the packed \(A\) block mainly in L2, and the larger packed \(B\) panel in L3 or memory**, subject to the actual cache hierarchy ([BLIS many-threaded GEMM paper](https://www.cs.utexas.edu/~flame/pubs/blis3_ipdps14.pdf)). The approximate packed sizes are

\[
S_A=8M_CK_C\text{ bytes},\qquad
S_B=8K_CN_C\text{ bytes},
\]

because a double occupies 8 bytes. These are starting constraints, not guarantees: cache associativity, TLB reach, prefetching, competing threads, and cache sharing also influence the best values ([Anatomy of High-Performance Matrix Multiplication](https://www.cs.utexas.edu/~flame/books/TOMS.pdf)).

A practical row-major packed representation is:

```text
Ap[i * kc + p] = A[ic + i, pc + p]
Bp[p * jb + j] = alpha * B[pc + p, jc + j]
```

The source leading dimensions remain independent:

```c
static void pack_A(const double *restrict A, size_t lda,
                   size_t ib, size_t kb, double *restrict Ap)
{
    for (size_t i = 0; i < ib; ++i)
        for (size_t p = 0; p < kb; ++p)
            Ap[i * kb + p] = A[i * lda + p];
}

/* Scaling B during packing removes alpha from the hot reduction loop. */
static void pack_B_alpha(const double *restrict B, size_t ldb,
                         size_t kb, size_t jb, double alpha,
                         double *restrict Bp)
{
    for (size_t p = 0; p < kb; ++p)
        for (size_t j = 0; j < jb; ++j)
            Bp[p * jb + j] = alpha * B[p * ldb + j];
}
```

Here `lda`, `ldb`, and `ldc` are strides measured in doubles, not bytes. For non-transposed row-major matrices, valid minimum strides are `lda >= K`, `ldb >= N`, and `ldc >= N`; larger values permit padding between logical rows ([Netlib DGEMM source documentation](https://netlib.org/lapack/explore-html/d7/d2b/dgemm_8f_source.html)). Packing is worthwhile when the copied panel is reused enough times to amortize its cost; it can hurt small or one-use problems ([Anatomy of High-Performance Matrix Multiplication](https://www.cs.utexas.edu/~flame/books/TOMS.pdf)).

The inner register tile should normally use an \(N_R\) that is a multiple of four when vectorizing adjacent output columns. Candidate shapes such as \(4\times4\), \(4\times8\), \(6\times8\), and \(8\times4\) are starting points only: 64-bit x86 provides **16 architectural YMM registers**, and accumulators must share those registers with operands, addresses, and temporaries ([Intel 64 and IA-32 Architectures Software Developer’s Manual](https://cdrdv2-public.intel.com/843827/253665-sdm-vol-1-dec-24.pdf#page=327)).

## Map each FMA to a register-resident output tile

A vectorized row-major kernel represents four adjacent output columns with one `__m256d`. For a \(4\times4\) tile, four accumulators represent four output rows:

```text
c0 = C[row 0, columns 0..3]
c1 = C[row 1, columns 0..3]
c2 = C[row 2, columns 0..3]
c3 = C[row 3, columns 0..3]
```

At reduction index \(p\), the kernel loads \(B[p,0..3]\), broadcasts each \(A[i,p]\), and performs

\[
C[i,0..3]\mathrel{+}=A[i,p]B[p,0..3].
\]

The relevant intrinsics are `_mm256_loadu_pd`, `_mm256_storeu_pd`, `_mm256_broadcast_sd`, and `_mm256_fmadd_pd` ([Intel C++ Compiler Intrinsics Reference](https://www.intel.com/content/dam/develop/external/us/en/documents/cpp_compiler_classic.pdf#page=1435); [Microsoft x86 Intrinsics List](https://learn.microsoft.com/en-us/cpp/intrinsics/x86-intrinsics-list?view=msvc-170)).

```c
#include <immintrin.h>
#include <stddef.h>

/*
 * Computes:
 *
 *     C[0:4, 0:4] <- A_p[0:4,0:K] * B_p[0:K,0:4] + beta*C
 *
 * Packed A:
 *     A_p[i * K + p] = A[i,p]
 *
 * Packed B:
 *     B_p[p * 4 + j] = B[p,j]
 *
 * The pointers need not be 32-byte aligned.
 */
#if defined(__GNUC__) || defined(__clang__)
__attribute__((target("avx2,fma")))
#endif
static void kernel_4x4(size_t K,
                       const double *restrict A_p,
                       const double *restrict B_p,
                       double *restrict C,
                       size_t ldc,
                       double beta)
{
    __m256d c0, c1, c2, c3;

    if (beta == 0.0) {
        /* BLAS permits C to be uninitialized when beta is zero. */
        c0 = _mm256_setzero_pd();
        c1 = _mm256_setzero_pd();
        c2 = _mm256_setzero_pd();
        c3 = _mm256_setzero_pd();
    } else {
        const __m256d vb = _mm256_set1_pd(beta);

        c0 = _mm256_mul_pd(vb, _mm256_loadu_pd(C + 0 * ldc));
        c1 = _mm256_mul_pd(vb, _mm256_loadu_pd(C + 1 * ldc));
        c2 = _mm256_mul_pd(vb, _mm256_loadu_pd(C + 2 * ldc));
        c3 = _mm256_mul_pd(vb, _mm256_loadu_pd(C + 3 * ldc));
    }

    /*
     * Unroll the reduction by four. This reduces loop-control overhead
     * and exposes independent FMA work to the processor.
     */
    size_t p = 0;
    for (; p + 3 < K; p += 4) {
        const __m256d b0 = _mm256_loadu_pd(B_p + (p + 0) * 4);
        const __m256d b1 = _mm256_loadu_pd(B_p + (p + 1) * 4);
        const __m256d b2 = _mm256_loadu_pd(B_p + (p + 2) * 4);
        const __m256d b3 = _mm256_loadu_pd(B_p + (p + 3) * 4);

        /* p + 0 */
        c0 = _mm256_fmadd_pd(
            _mm256_broadcast_sd(A_p + 0 * K + p + 0), b0, c0);
        c1 = _mm256_fmadd_pd(
            _mm256_broadcast_sd(A_p + 1 * K + p + 0), b0, c1);
        c2 = _mm256_fmadd_pd(
            _mm256_broadcast_sd(A_p + 2 * K + p + 0), b0, c2);
        c3 = _mm256_fmadd_pd(
            _mm256_broadcast_sd(A_p + 3 * K + p + 0), b0, c3);

        /* p + 1 */
        c0 = _mm256_fmadd_pd(
            _mm256_broadcast_sd(A_p + 0 * K + p + 1), b1, c0);
        c1 = _mm256_fmadd_pd(
            _mm256_broadcast_sd(A_p + 1 * K + p + 1), b1, c1);
        c2 = _mm256_fmadd_pd(
            _mm256_broadcast_sd(A_p + 2 * K + p + 1), b1, c2);
        c3 = _mm256_fmadd_pd(
            _mm256_broadcast_sd(A_p + 3 * K + p + 1), b1, c3);

        /* p + 2 */
        c0 = _mm256_fmadd_pd(
            _mm256_broadcast_sd(A_p + 0 * K + p + 2), b2, c0);
        c1 = _mm256_fmadd_pd(
            _mm256_broadcast_sd(A_p + 1 * K + p + 2), b2, c1);
        c2 = _mm256_fmadd_pd(
            _mm256_broadcast_sd(A_p + 2 * K + p + 2), b2, c2);
        c3 = _mm256_fmadd_pd(
            _mm256_broadcast_sd(A_p + 3 * K + p + 2), b2, c3);

        /* p + 3 */
        c0 = _mm256_fmadd_pd(
            _mm256_broadcast_sd(A_p + 0 * K + p + 3), b3, c0);
        c1 = _mm256_fmadd_pd(
            _mm256_broadcast_sd(A_p + 1 * K + p + 3), b3, c1);
        c2 = _mm256_fmadd_pd(
            _mm256_broadcast_sd(A_p + 2 * K + p + 3), b3, c2);
        c3 = _mm256_fmadd_pd(
            _mm256_broadcast_sd(A_p + 3 * K + p + 3), b3, c3);
    }

    for (; p < K; ++p) {
        const __m256d b = _mm256_loadu_pd(B_p + p * 4);

        c0 = _mm256_fmadd_pd(
            _mm256_broadcast_sd(A_p + 0 * K + p), b, c0);
        c1 = _mm256_fmadd_pd(
            _mm256_broadcast_sd(A_p + 1 * K + p), b, c1);
        c2 = _mm256_fmadd_pd(
            _mm256_broadcast_sd(A_p + 2 * K + p), b, c2);
        c3 = _mm256_fmadd_pd(
            _mm256_broadcast_sd(A_p + 3 * K + p), b, c3);
    }

    _mm256_storeu_pd(C + 0 * ldc, c0);
    _mm256_storeu_pd(C + 1 * ldc, c1);
    _mm256_storeu_pd(C + 2 * ldc, c2);
    _mm256_storeu_pd(C + 3 * ldc, c3);
}
```

The unroll factor of four is illustrative. Unrolling reduces branch and index-update overhead and supplies independent operations that can hide FMA latency, but excessive unrolling increases register pressure and may cause spills ([Intel Optimization Reference Manual, Volume 2](https://cdrdv2-public.intel.com/821614/356477-Optimization-Reference-Manual-V2-050.pdf#page=83)). A four-lane FMA represents **eight scalar FLOPs**: four multiplications and four additions ([Intel Optimization Reference Manual](https://cdrdv2-public.intel.com/814198/248966-Optimization-Reference-Manual-V1-049.pdf#page=517)).

FMA computes \(\operatorname{round}(ab+c)\), whereas separate multiplication and addition round the product before adding it. Consequently, FMA is often more accurate but can produce different low-order bits from a non-FMA reference ([Intel Floating-Point Consistency](https://www.intel.com/content/dam/develop/external/us/en/documents/pdf/fp-consistency-121918.pdf#page=16)). Numerical tests should therefore use tolerances rather than demand bitwise equality.

Use unaligned loads unless the allocator and every accessed row address guarantee 32-byte alignment. `_mm256_load_pd` requires alignment, while `_mm256_loadu_pd` does not ([Intel C++ Compiler Intrinsics Reference](https://www.intel.com/content/dam/develop/external/us/en/documents/cpp_compiler_classic.pdf#page=1527); [Intel C++ Compiler Intrinsics Reference](https://www.intel.com/content/dam/develop/external/us/en/documents/cpp_compiler_classic.pdf#page=1528)). Compile the kernel with AVX2 and FMA enabled, for example `-O3 -mavx2 -mfma`; use runtime dispatch when the binary must also run on CPUs without those features ([GCC x86 Options](https://gcc.gnu.org/onlinedocs/gcc/x86-Options.html); [GCC x86 Built-in Functions](https://gcc.gnu.org/onlinedocs/gcc-12.3.0/gcc/x86-Built-in-Functions.html)).

## Drive the kernel with packed cache blocks

The macro-kernel should iterate over column panels, reduction blocks, and row blocks:

```text
for jc = 0 .. N step NC
    for pc = 0 .. K step KC
        pack B[pc:pc+kc, jc:jc+jb]
        for ic = 0 .. M step MC
            pack A[ic:ic+ib, pc:pc+kb]
            invoke microkernels over C[ic:ic+ib, jc:jc+jb]
```

The first reduction block uses the caller’s \(\beta\); later blocks use \(\beta_{\text{eff}}=1\). This preserves

\[
C=\alpha A_0B_0+\beta C+\alpha A_1B_1+\cdots
\]

without repeatedly applying the original \(\beta\). The rule follows directly from the BLAS contract \(C\leftarrow\alpha AB+\beta C\) ([Netlib DGEMM specification](https://www.netlib.org/lapack/explore-html/dd/d09/group__gemm_ga1e899f8453bcbfde78e91a86a2dab984.html)).

```c
#include <stddef.h>
#include <stdlib.h>

enum { MC = 128, NC = 256, KC = 256 };
enum { MR = 4, NR = 4 };

static void kernel_edge(size_t mr, size_t nr, size_t k,
                        const double *restrict Ap, size_t a_stride,
                        const double *restrict Bp, size_t b_stride,
                        double *restrict C, size_t ldc,
                        double beta)
{
    for (size_t i = 0; i < mr; ++i) {
        for (size_t j = 0; j < nr; ++j) {
            double sum = 0.0;

            for (size_t p = 0; p < k; ++p)
                sum += Ap[i * a_stride + p] *
                       Bp[p * b_stride + j];

            C[i * ldc + j] =
                (beta == 0.0)
                ? sum
                : sum + beta * C[i * ldc + j];
        }
    }
}

static void dispatch_kernel(size_t mr, size_t nr, size_t k,
                            const double *Ap, size_t a_stride,
                            const double *Bp, size_t b_stride,
                            double *C, size_t ldc, double beta)
{
    if (mr == MR && nr == NR) {
        kernel_4x4(k, Ap, Bp, C, ldc, beta);
    } else {
        /* The edge path uses the actual packed B row stride. */
        kernel_edge(mr, nr, k, Ap, a_stride,
                    Bp, b_stride, C, ldc, beta);
    }
}

int dgemm_blocked_row_major(
    size_t M, size_t N, size_t K,
    double alpha,
    const double *restrict A, size_t lda,
    const double *restrict B, size_t ldb,
    double beta,
    double *restrict C, size_t ldc)
{
    if (M == 0 || N == 0)
        return 0;

    if (A == NULL || B == NULL || C == NULL)
        return -1;

    if (lda < K || ldb < N || ldc < N)
        return -2;

    if (K == 0 || alpha == 0.0) {
        for (size_t i = 0; i < M; ++i)
            for (size_t j = 0; j < N; ++j)
                C[i * ldc + j] =
                    (beta == 0.0) ? 0.0 : beta * C[i * ldc + j];
        return 0;
    }

    double *Ap = malloc(MC * KC * sizeof(*Ap));
    double *Bp = malloc(KC * NC * sizeof(*Bp));

    if (Ap == NULL || Bp == NULL) {
        free(Ap);
        free(Bp);
        return -3;
    }

    for (size_t jc = 0; jc < N; jc += NC) {
        const size_t jb = (N - jc < NC) ? N - jc : NC;

        for (size_t pc = 0; pc < K; pc += KC) {
            const size_t kb = (K - pc < KC) ? K - pc : KC;

            pack_B_alpha(B + pc * ldb + jc, ldb,
                         kb, jb, alpha, Bp);

            for (size_t ic = 0; ic < M; ic += MC) {
                const size_t ib = (M - ic < MC) ? M - ic : MC;

                pack_A(A + ic * lda + pc, lda,
                       ib, kb, Ap);

                const double beta_eff = (pc == 0) ? beta : 1.0;

                for (size_t jr = 0; jr < jb; jr += NR) {
                    const size_t nr = (jb - jr < NR) ? jb - jr : NR;

                    for (size_t ir = 0; ir < ib; ir += MR) {
                        const size_t mr = (ib - ir < MR) ? ib - ir : MR;

                        dispatch_kernel(
                            mr, nr, kb,
                            Ap + ir * kb, kb,
                            Bp + jr, jb,
                            C + (ic + ir) * ldc + (jc + jr),
                            ldc, beta_eff);
                    }
                }
            }
        }
    }

    free(Ap);
    free(Bp);
    return 0;
}
```

The outer extents use

\[
i_b=\min(M_C,M-i_c),\quad
j_b=\min(N_C,N-j_c),\quad
k_b=\min(K_C,K-p_c),
\]

so arbitrary dimensions are supported. Full tiles use the AVX2 kernel; partial rows or columns use scalar cleanup that never reads outside valid packed data. Alternative strategies include masked operations or zero-padded temporary tiles, but AVX2 lacks the convenient general masking model provided by AVX-512, making scalar cleanup a straightforward safe baseline ([Netlib DGEMM specification](https://www.netlib.org/lapack/explore-html/dd/d09/group__gemm_ga1e899f8453bcbfde78e91a86a2dab984.html)).

The block sizes above are merely tuning hooks. A reasonable initial process is to select \(M_R,N_R\) from register pressure, choose \(K_C\) so packed panels fit the intended cache, then sweep nearby \(M_C,N_C,K_C\) values. BLIS examples show that block sizes vary substantially between architectures, so no universal AVX2 tuple exists ([BLIS Configuration How-To](https://github.com/flame/blis/blob/master/docs/ConfigurationHowTo.md)).

## Parallelize output ownership, not the reduction

The safest multi-core strategy assigns each thread a complete output row block for a fixed \((j_c,p_c)\). Every thread reads the same immutable packed \(B\) panel, packs its own \(A\) block, and writes a disjoint region of \(C\). Parallelizing the \(K\) loop instead would make several threads update the same \(C\) tile and require private partial results or a reduction ([BLIS Multithreading Documentation](https://github.com/flame/blis/blob/master/docs/Multithreading.md)).

```c
#include <omp.h>
#include <stdlib.h>

void dgemm_blocked_omp(
    size_t M, size_t N, size_t K,
    double alpha,
    const double *A, size_t lda,
    const double *B, size_t ldb,
    double beta,
    double *C, size_t ldc)
{
    double *Bp = malloc(KC * NC * sizeof(*Bp));
    if (Bp == NULL)
        return;

    #pragma omp parallel proc_bind(close) shared(Bp)
    {
        /* Each thread writes only its own Ap workspace. */
        double *Ap = malloc(MC * KC * sizeof(*Ap));

        for (size_t jc = 0; jc < N; jc += NC) {
            const size_t jb = (N - jc < NC) ? N - jc : NC;

            for (size_t pc = 0; pc < K; pc += KC) {
                const size_t kb = (K - pc < KC) ? K - pc : KC;

                /*
                 * One thread fills Bp. The implicit single barrier
                 * publishes the completed panel to all consumers.
                 */
                #pragma omp single
                {
                    pack_B_alpha(B + pc * ldb + jc, ldb,
                                 kb, jb, alpha, Bp);
                }

                /*
                 * Each iteration owns C[ic:ic+ib, jc:jc+jb].
                 * The implicit barrier prevents early Bp overwrite.
                 */
                #pragma omp for schedule(static)
                for (size_t ic = 0; ic < M; ic += MC) {
                    const size_t ib = (M - ic < MC) ? M - ic : MC;

                    pack_A(A + ic * lda + pc, lda,
                           ib, kb, Ap);

                    const double beta_eff = (pc == 0) ? beta : 1.0;

                    for (size_t jr = 0; jr < jb; jr += NR) {
                        const size_t nr = (jb - jr < NR) ? jb - jr : NR;

                        for (size_t ir = 0; ir < ib; ir += MR) {
                            const size_t mr = (ib - ir < MR)
                                            ? ib - ir : MR;

                            dispatch_kernel(
                                mr, nr, kb,
                                Ap + ir * kb, kb,
                                Bp + jr, jb,
                                C + (ic + ir) * ldc + (jc + jr),
                                ldc, beta_eff);
                        }
                    }
                }
            }
        }

        free(Ap);
    }

    free(Bp);
}
```

The `single` barrier is necessary before consumers read `Bp`, and the `omp for` completion barrier is necessary before the next reduction block overwrites it ([OpenMP 5.2 `single` construct](https://www.openmp.org/spec-html/5.2/openmpse62.html); [OpenMP 5.2 work-distribution constructs](https://www.openmp.org/spec-html/5.2/openmpch11.html)). `schedule(static)` suits regular GEMM because each row block has nearly equal work ([OpenMP 5.2 Reference Guide](https://www.openmp.org/wp-content/uploads/OpenMPRefGuide-5.2-Web-2024.pdf)).

If there are too few row blocks to occupy all threads, collapse the independent output-tile loops or distribute column blocks as well. OpenMP’s `collapse` clause creates one logical iteration space from nested loops ([OpenMP 5.2 Specification, `collapse` Clause](https://www.openmp.org/wp-content/uploads/OpenMP-API-Specification-5-2.pdf#page=113)). Use fewer threads for small matrices, because packing, barriers, and team overhead can exceed useful arithmetic.

For shared-memory systems, bind threads to physical cores and use static ownership. On multi-socket systems, sharing a packed panel within a socket and replicating panels across NUMA domains can reduce remote traffic; first-touch initialization and explicit affinity can improve locality ([Intel oneMKL: Managing Multi-core Performance](https://www.intel.com/content/www/us/en/docs/onemkl/developer-guide-linux/2026-0/managing-multi-core-performance.html); [OpenMP 5.2 Specification, Thread Affinity](https://www.openmp.org/wp-content/uploads/OpenMP-API-Specification-5-2.pdf#page=248)). OpenMP does not guarantee complete elimination of false sharing: unusual `ldc` values or small boundary tiles can still place different threads’ writes on one cache line.

Do not combine application-level OpenMP parallelism with a threaded BLAS call unless the BLAS is configured for one thread. OpenBLAS explicitly warns about this form of oversubscription ([OpenBLAS Usage Documentation](https://github.com/OpenMathLib/OpenBLAS/blob/develop/USAGE.md)).

## Validate correctness before tuning throughput

The reference result is

\[
C_{ij}=\alpha\sum_{p=0}^{K-1}A_{ip}B_{pj}+\beta C_{ij}.
\]

Validation should compare the implementation with a trusted reference DGEMM and, for smaller matrices, with a higher-precision result ([Netlib DGEMM source documentation](https://www.netlib.org/lapack/explore-html/d7/d2b/dgemm_8f_source.html); [JAX numerical-accuracy documentation](https://proxy.goincop1.workers.dev/https/docs.jax.dev/en/latest/accuracy.html)). Test zero and nonzero \(\alpha\), zero and nonzero \(\beta\), \(K=0\), padded leading dimensions, multiple \(K_C\) blocks, multiple \(N_C\) panels, and dimensions just below and above tile boundaries.

A mixed error criterion is useful:

\[
|x-y|\leq \text{atol}+\text{rtol}|y|.
\]

Also record maximum absolute error, relative or Frobenius-norm error, and maximum ULP distance. Do not require bitwise identity: FMA, loop unrolling, vectorization, and parallel execution can change the reduction tree and rounding path ([IEEE 754 implementation differences](https://grouper.ieee.org/groups/msc/ANSI_IEEE-Std-754-2019/background/addendum.html)).

Measure nominal GEMM performance as

\[
\text{GFLOP/s}
=\frac{2MNK}{t\,10^9},
\]

using the conventional \(2MNK\) operation count ([Netlib Level 3 BLAS operations](https://www.netlib.org/lapack/lawnspdf/lawn107.pdf)). Separate packing time, kernel time, and end-to-end time where possible. A kernel can approach the compute roof while the complete implementation loses performance to copying, synchronization, edge handling, or memory traffic.

Benchmark at least square, tall-skinny, short-wide, small-\(K\), and edge-heavy shapes. Include dimensions that fit within a cache, dimensions whose panels fit but whose full matrices do not, and dimensions exceeding the last-level cache. Use warm-up calls, preallocated buffers, fixed initialization, controlled thread counts, and recorded affinity; `perf stat` can collect cycles and cache-related counters ([Google Benchmark user guide](https://github.com/google/benchmark/blob/main/docs/user_guide.md); [perf-stat manual](https://man7.org/linux/man-pages/man1/perf-stat.1.html)).

## Conclusion

The implementation should separate concerns: a portable driver validates dimensions and semantics, packers create predictable panel layouts, an AVX2/FMA microkernel keeps a small \(C\) tile in registers, and OpenMP assigns independent output blocks to threads. The most important correctness rules are to apply \(\beta\) only on the first \(K\)-block, avoid invalid edge loads, preserve leading dimensions, and synchronize packed-panel reuse.

Performance depends on the target CPU and workload. Tune register blocking and unrolling until the FMA pipelines are fed without spills, select cache blocks empirically, reuse packed panels, bind threads appropriately, and compare end-to-end results rather than kernel-only measurements. Keep a scalar or baseline-SIMD fallback and dispatch to AVX2/FMA only after confirming both CPU and operating-system support ([GCC x86 Built-in Functions](https://gcc.gnu.org/onlinedocs/gcc-12.3.0/gcc/x86-Built-in-Functions.html)).
