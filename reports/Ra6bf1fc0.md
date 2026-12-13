# Building a Fast AVX2 GEMM in C

A high-performance double-precision GEMM (general matrix-matrix multiplication) on an AVX2/FMA multi-core CPU combines four techniques. Blocking splits the work into cache-sized panels, packing copies those panels into contiguous buffers, a register-resident microkernel built from AVX2 intrinsics and fused multiply-adds does the arithmetic, and the outer loops are divided among cores so that no two threads write the same part of C. For the example Haswell-class Xeon E5-2640 v3 (8 cores, **2.20 GHz AVX clock, 16 double-precision flops per cycle per core**), the theoretical peak is **281.6 GFLOP/s** ([Microway](https://www.microway.com/knowledge-center-articles/detailed-specifications-intel-xeon-e5-2600v3-haswell-ep-processors/); [Wikipedia: FLOPS](https://en.wikipedia.org/wiki/Floating_point_operations_per_second)). A naive triple loop has about 0.125 flop per byte of memory traffic, so it is memory-bound and far below that peak. In one measured case, a naive loop nest on an i7-8700K reached only **0.47 GFLOPS (0.6% of peak)** with Clang, while expert BLIS reached **63.12 GFLOPS** ([arXiv 2003.00532](https://arxiv.org/pdf/2003.00532)). The best-documented AVX2 double-precision kernels are a 6×8 register tile in BLIS and a 4×8 tile in OpenBLAS ([arXiv 2003.00532](https://arxiv.org/pdf/2003.00532); [OpenBLAS KERNEL.HASWELL](https://github.com/OpenMathLib/OpenBLAS/blob/develop/kernel/x86_64/KERNEL.HASWELL)). Sources disagree on which outer loop to parallelise and on whether packing pays for small matrices, and the sections below flag each point where it matters. Correctness should be checked against a reference BLAS with a residual scaled by machine precision, and speed should be reported as GFLOP/s with the clock frequency controlled.

## Operation counts and peak speed set the ceiling

Here, **GEMM** means the update C = αAB + βC, where A is m×k, B is k×n and C is m×n. **Double precision** means 64-bit floating-point numbers (8 bytes each). **AVX2** provides 256-bit vector registers that hold four doubles, and **FMA** (fused multiply-add) computes a×b+c in one instruction with a single rounding ([Computing and Informatics 2017](https://cai.type.sk/content/2017/5/using-avx2-instruction-set-to-increase-performance-of-high-performance-computing-code/3264.pdf)). A **microkernel** is the small routine that updates a register-sized tile of C. **GFLOP/s** is billions of floating-point operations per second, and **arithmetic intensity** is the number of flops performed per byte moved from memory ([MOMMS](https://arxiv.org/pdf/1904.05717)).

The standard operation count is **2mnk flops**. Each multiply-add counts as two flops, and the α and β scaling adds only lower-order terms that are usually neglected ([FLAWN #76](https://www.cs.utexas.edu/~flame/pubs/FLAWN76.pdf)). Some benchmarks quote 2n³ for square matrices, which is the same count with m = n = k ([arXiv 2004.11059](https://arxiv.org/pdf/2004.11059)). An FMA does not change the flop count; it only halves the instruction count for the same work.

Peak double-precision speed follows from a simple formula:

**Peak FLOP/s = clock rate × cores × flops per cycle per core**

On Haswell through Skylake, each core has two 256-bit FMA units, each handling four doubles, and each FMA counts as two operations. That gives 2 × 4 × 2 = **16 flops per cycle per core** ([Intel Community](https://community.intel.com/t5/Software-Tuning-Performance/Xeon-D-DP-flops-calculation/m-p/1601732?profile.language=en); [CERN CoDaS 2019 slides](https://indico.cern.ch/event/814979/contributions/3401193/attachments/1831477/3105158/comp_arch_codas_2019.pdf)). The sources do not include a vendor optimisation manual, so this figure rests on secondary sources.

For the Xeon E5-2640 v3, the calculation is shown below. The AVX clock of 2.20 GHz and 8 cores come from the Microway table.

| Quantity | Value | Source |
|---|---|---|
| Cores | 8 | [Microway](https://www.microway.com/knowledge-center-articles/detailed-specifications-intel-xeon-e5-2600v3-haswell-ep-processors/) |
| AVX clock | 2.20 GHz | [Microway](https://www.microway.com/knowledge-center-articles/detailed-specifications-intel-xeon-e5-2600v3-haswell-ep-processors/) |
| Flops per cycle per core | 16 | [Wikipedia: FLOPS](https://en.wikipedia.org/wiki/Floating_point_operations_per_second) |
| Peak (all cores) | 8 × 16 × 2.20 = 281.6 GFLOP/s | Author's arithmetic |
| Peak per core | 35.2 GFLOP/s | Author's arithmetic |

The AVX turbo clock of 3.40 GHz in the same table would give a single-core upper bound of 54.4 GFLOP/s, but the all-core AVX turbo is not stated. Dolbeau notes that theoretical peak depends on the instruction set and the frequency behaviour, not only the base clock, and that the AVX frequency applies to 256-bit AVX instructions ([Dolbeau, peak.pdf](http://dolbeau.name/dolbeau/publications/peak.pdf)).

Arithmetic intensity decides whether a loop is limited by arithmetic or by memory. A roofline model caps attainable speed at the smaller of peak and intensity × bandwidth ([MOMMS](https://arxiv.org/pdf/1904.05717)). A naive inner loop does two flops (one multiply, one add) and loads two doubles, or 16 bytes, with no reuse. That gives **2/16 = 0.125 flop/byte** (the author's derivation). The notes give no sustained memory bandwidth for this CPU, so the crossover point is unknown. If a bandwidth of 50 GB/s is assumed for illustration, the naive loop is capped at about 0.125 × 50 = 6.25 GFLOP/s, roughly 2% of peak. Blocking raises the reuse. Multiplying N×N matrices does O(N³) flops on O(N²) data, so the intensity grows as O(N) in an ideal-cache model ([Wence, tiling notes](https://teaching.wence.uk/comp52315/notes/tiling/)).

## Blocking and packing keep reused data close to the cores

Blocking reorganises the triple loop so that each piece of data is loaded from slow memory once and reused many times from fast cache. The GotoBLAS and BLIS designs use five nested loops around a microkernel. In the Low et al. numbering, which counts six loops, the block sizes are **nc** (columns of B per panel), **kc** (depth of each k-block), and **mc** (rows of A per block), with register-tile sizes **mr** and **nr** ([Low et al., ACM TOMS](https://www.cs.utexas.edu/~flame/pubs/TOMS-BLIS-Analytical.pdf)).

| Loop (outer to inner) | Steps through | Packed buffer made | Data reused |
|---|---|---|---|
| 1 (jc) | n in steps of nc | none | sets the B panel width |
| 2 (pc) | k in steps of kc | B block, kc×nc | B block reused across m/mc row blocks |
| 3 (ic) | m in steps of mc | A block, mc×kc | A block reused across nc/nr column tiles |
| 4 (jr) | n in steps of nr | none | B micro-panel reused across mc/mr rows |
| 5 (ir) | m in steps of mr | none | C micro-tile accumulated over kc steps |

Source for the reuse column: [Low et al., Table I](https://www.cs.utexas.edu/~flame/pubs/TOMS-BLIS-Analytical.pdf).

Each block size is capped by the cache level that must hold the data reused by its loop. The Low et al. analysis gives a rule for kc that keeps the B micro-panel in L1 while A micro-panels stream through it:

**C_Ar ≤ ⌊(W_L1 − 1) / (1 + nr/mr)⌋** and **kc = C_Ar × N_L1 × C_L1 / (mr × S_data)**

Here W_L1 is the L1 associativity, N_L1 is the number of cache sets, C_L1 is the cache-line size in bytes, S_data is the element size in bytes, and C_Ar is the number of ways per set given to A ([Low et al., §4.3](https://www.cs.utexas.edu/~flame/pubs/TOMS-BLIS-Analytical.pdf)). Haswell's L1 data cache is **32 KB and 8-way** ([Real World Tech](https://www.realworldtech.com/haswell-cpu/5/)), with **64-byte lines** ([NASA evaluation](https://ntrs.nasa.gov/api/citations/20170000291/downloads/20170000291.pdf)). That gives N_L1 = 32768 / (8 × 64) = 64 sets. For a 6×8 tile, the bound gives C_Ar ≤ ⌊7/(1 + 8/6)⌋ = 3, and then

kc = 3 × 64 × 64 / (6 × 8) = **256**

This reproduces the kc = 256 in BLIS's Haswell configuration ([BLIS Haswell header](https://github.com/flame/blis/blob/master/config/haswell/bli_family_haswell.h)). That header also contains a disabled block with different values, so it is a compile-time default, not a verified tuned set. The same formula gives kc = 256 for Sandy Bridge in the Low et al. validation, which is consistent with their table ([Low et al., Table III](https://www.cs.utexas.edu/~flame/pubs/TOMS-BLIS-Analytical.pdf)).

For mc, Goto and van de Geijn suggest that the packed A block should occupy about half of L2 ([Goto & van de Geijn, §6.4](https://www.cs.utexas.edu/~flame/pubs/GotoTOMS_final.pdf)). For Haswell's 256 KB L2 and kc = 256, that rule gives mc ≈ (128 KB) / (256 × 8 bytes) ≈ 64 (the author's inference). The BLIS value is mc = 72. The validated Sandy Bridge value of mc = 96 fills about 75% of its L2, so the sources disagree on how full L2 should be. No source gives a closed formula for nc from L3 size. Low et al. note that most processors they studied had no L3, so nc was "for all practical purposes, redundant" there. BLIS uses nc = 4080 on Haswell.

Packing copies each mc×kc block of A into a buffer, arranged as row micro-panels of mr×kc, and each kc×nc block of B into column micro-panels of kc×nr ([Low et al., §3.2](https://www.cs.utexas.edu/~flame/pubs/TOMS-BLIS-Analytical.pdf)). Inside the microkernel, both buffers are then read with unit stride, and the packed data is aligned to cache-line boundaries so aligned loads can be used. Packing also avoids cache-set conflicts, because the micro-panels are placed so that they do not evict one another in L1 ([Low et al., §4.3.3](https://www.cs.utexas.edu/~flame/pubs/TOMS-BLIS-Analytical.pdf)).

The copy cost is O(mk + nk) element moves, compared with 2mnk flops for the multiply. For large square problems the share is small, but the copies are memory-bound, so their time share is larger than the element count suggests ([GEMMFIP](https://arxiv.org/pdf/2302.08417)). On an ARMv8 machine, LibShalom measured packing overhead below 3% for large matrices but as high as 50% for small GEMMs such as M = 32 ([LibShalom, SC'21](https://eprints.whiterose.ac.uk/id/eprint/177559/6/sc21.pdf)). That is not an AVX2 measurement.

Sources disagree about whether packing pays when one dimension is small. FlashGEMM says that when M is small, packing B is advantageous ([FlashGEMM, ACM](https://dl.acm.org/doi/10.1145/3760784)). Intel says that GEMM without explicit packing can outperform a packing-based one when m or n is small ([Intel, Reducing Packing Overhead](https://techdecoded.intel.io/resources/reducing-packing-overhead-in-matrix-matrix-multiplication/)). The two statements concern different dimensions and different platforms, and the notes do not decide between them. This report therefore recommends packing for large problems with m, n and k all reasonably big, and treats small or skinny shapes as a measurement decision.

Block sizes are also disputed in method. Low et al. report that their analytic values matched expert-chosen BLIS values on three of four machines, and they argue that empirical search is unnecessary for this operation ([Low et al., §5](https://www.cs.utexas.edu/~flame/pubs/TOMS-BLIS-Analytical.pdf)). ATLAS-style systems instead search empirically within bounds ([Yotov et al.](https://www.cs.cornell.edu/courses/cs612/2003sp/projects/fftw/final.pdf)). The analytic model missed on AMD Kaveri, where its mc was 1,792 against a measured best of 1,368, so a short sweep around the analytic value is cheap insurance.

## A register-resident microkernel hides FMA latency

The microkernel keeps a tile of C in vector registers for the whole k-loop, so C is read and written only once per tile. AVX2 has **16 ymm registers, each holding four doubles**. The tile shape is limited by how many registers the accumulators use, and by how many independent FMA chains are needed to keep the hardware busy.

| Tile (mr×nr, 4-wide vectors) | Accumulator registers | FMAs per k step | Vector loads of B and broadcasts of A per k step | Source |
|---|---|---|---|---|
| 4×8 (OpenBLAS Haswell) | 8 | 8 | 2 loads, 4 broadcasts | [OpenBLAS KERNEL.HASWELL](https://github.com/OpenMathLib/OpenBLAS/blob/develop/kernel/x86_64/KERNEL.HASWELL); counts from author's arithmetic |
| 6×8 (BLIS Haswell) | 12 | 12 | 2 loads, 6 broadcasts | [arXiv 2003.00532](https://arxiv.org/pdf/2003.00532); counts from author's arithmetic |
| 3×16 | 12 | 12 | 4 loads, 3 broadcasts | [arXiv 2003.00532](https://arxiv.org/pdf/2003.00532); counts from author's arithmetic |
| 12×4 (BLASFEO's optimal Haswell double kernel) | 12 | 12 | 1 load, 4 broadcasts | [BLASFEO, arXiv 1704.02457](https://arxiv.org/pdf/1704.02457); counts from author's arithmetic |

The latency-throughput rule explains the accumulator target. On Haswell, FMA has **latency 5 and throughput two per cycle**, so about **5 × 2 = 10 independent accumulators** are needed to keep both FMA units busy ([Agner Fog](https://www.agner.org/optimize/microarchitecture.pdf)). BLASFEO also states that a DGEMM kernel needs at least 10 accumulator registers ([BLASFEO, arXiv 1902.08115](https://arxiv.org/pdf/1902.08115)). A 6×8 tile (12 accumulators) meets that bound. A 4×8 tile (8 accumulators) does not, which is the author's inference, and no source measures OpenBLAS's 4×8 FMA utilisation on Haswell. Newer cores have shorter latency: uops.info measures **latency 4 on Ice Lake** ([uops.info](https://uops.info/html-instr/VFMADD231PD_YMM_YMM_YMM.html)), so the accumulator target falls to 8.

Register budget is the second limit. The MLIR study counts MR·NR/4 accumulators, plus one register per A value and one for B. For a 6×8 tile that is 12 + 6 + 1 = 19 registers, which is more than the 16 available, so the compiler spills to memory. Reordering the loads reduces the count to 15 ([arXiv 2003.00532](https://arxiv.org/pdf/2003.00532)). In that study, the spilled 6×8 kernel ran at about **40 GFLOPS**, against about **51 GFLOPS for 4×8 and 62 GFLOPS for 3×16**, on an i7-8700K. The study calls this a "cliff", and the kernel was compiler-generated, not BLIS's hand-written assembly ([arXiv 2003.00532](https://arxiv.org/pdf/2003.00532)). The 6×8 tile is therefore chosen because it has enough accumulators for the latency and fits the register file when operands are scheduled carefully.

The four intrinsics used in a double-precision microkernel do the following:

- **`_mm256_loadu_pd(p)`** loads four doubles from address p into a register. The "u" means unaligned is allowed. The aligned version `_mm256_load_pd` faults if the address is not 32-byte aligned ([ETH Zürich slides](https://acl.inf.ethz.ch/teaching/fastcode/2022/slides/07-simd-avx.pdf)).
- **`_mm256_broadcast_sd(p)`** reads one double from any alignment and copies it into all four lanes ([ETH Zürich slides](https://acl.inf.ethz.ch/teaching/fastcode/2023/slides/07-simd-avx.pdf)).
- **`_mm256_fmadd_pd(a, b, c)`** computes a × b + c on four lanes at once, with one rounding ([Intel documentation](https://www.intel.com/content/www/us/en/develop/documentation/cpp-compiler-developer-guide-and-reference/top/compiler-reference/intrinsics/intrinsics-for-avx2/intrinsics-for-fused-multiply-add-operations/mm-fmadd-pd-mm256-fmadd-pd.html)).
- **`_mm256_storeu_pd(p, v)`** writes four doubles back to memory, again without an alignment requirement.

On modern Intel cores, an unaligned load is not slower than an aligned one when it stays within one cache line, according to a discussion thread that is weak evidence ([dotnet/corefx issue 33566](https://github.com/dotnet/corefx/issues/33566)). On Sandy Bridge, unaligned loads were reported as much slower ([Intel Community](https://community.intel.com/t5/Intel-Moderncode-for-Parallel/Shifted-load/m-p/1108514)). BLIS's packed buffers are allocated with 32-byte alignment so that aligned loads can be used there ([arXiv 2003.00532](https://arxiv.org/pdf/2003.00532)). No source compares the two inside a full Haswell DGEMM kernel.

Unrolling the k loop gives the scheduler more independent loads and FMAs to overlap. In the MLIR study, unrolling k by 4 raised a 4×8 kernel from **20.25 to 23.27 GFLOPS**, about 15%, on the i7-8700K ([arXiv 2003.00532](https://arxiv.org/pdf/2003.00532)). No source gives the unroll factor used by BLIS or OpenBLAS, so the factor should be treated as a tuning choice.

The kernel below is an illustrative rewrite of the packed 4×4 teaching kernel in the LAFF-On course ([LAFF-On, Unit 3.3.6](https://www.cs.utexas.edu/~flame/laff/pfhp/week3-micokernel-with-packing.html)). It is not a production kernel, and its performance is not reported in the sources.

```c
#include <immintrin.h>   // AVX/AVX2/FMA intrinsics; compile with -mavx2 -mfma

// Updates a 4x4 tile of C:  C[0:4, 0:4] += Ap * Bp
//   Ap: packed A micro-panel, 4 values per k step  (4 x k, contiguous)
//   Bp: packed B micro-panel, 4 values per k step  (k x 4, contiguous)
//   C : column-major, leading dimension ldc
void kernel_4x4(int k, const double *Ap, const double *Bp,
                double *C, int ldc)
{
    // One 256-bit register per column of the C tile: 4 rows at once.
    // These 4 accumulators stay in registers for the whole k loop.
    __m256d c0 = _mm256_loadu_pd(C + 0 * ldc);
    __m256d c1 = _mm256_loadu_pd(C + 1 * ldc);
    __m256d c2 = _mm256_loadu_pd(C + 2 * ldc);
    __m256d c3 = _mm256_loadu_pd(C + 3 * ldc);

    for (int p = 0; p < k; p++) {
        // One load: the 4 values of A used at this step (one per row).
        __m256d a = _mm256_loadu_pd(Ap);

        // Four broadcasts: one B value per column, copied to all 4 lanes.
        // Each FMA performs 4 multiply-adds: c_j[i] += a[i] * B[p][j].
        c0 = _mm256_fmadd_pd(a, _mm256_broadcast_sd(Bp + 0), c0);
        c1 = _mm256_fmadd_pd(a, _mm256_broadcast_sd(Bp + 1), c1);
        c2 = _mm256_fmadd_pd(a, _mm256_broadcast_sd(Bp + 2), c2);
        c3 = _mm256_fmadd_pd(a, _mm256_broadcast_sd(Bp + 3), c3);

        // Packed data is contiguous, so each step simply moves forward.
        Ap += 4;
        Bp += 4;
    }

    // Write the tile back once, after all k steps.
    _mm256_storeu_pd(C + 0 * ldc, c0);
    _mm256_storeu_pd(C + 1 * ldc, c1);
    _mm256_storeu_pd(C + 2 * ldc, c2);
    _mm256_storeu_pd(C + 3 * ldc, c3);
}
```

A 6×8 production kernel has the same shape, with 12 accumulators, two vector loads of B per step, and six broadcasts of A. BLISlab, a teaching sandbox from the BLIS team, includes an AVX/AVX2 intrinsics kernel for Haswell, but its source was not retrieved, and the paper leaves it as an exercise ([BLISlab, arXiv 1609.00076](https://arxiv.org/pdf/1609.00076v1)).

## Splitting outer loops across cores avoids write conflicts

Parallelism belongs on loops whose iterations write different parts of C. The k loop (pc) is the exception: every iteration adds into the same C block, so splitting it causes races. Smith et al. note that splitting it needs locks or per-thread copies of C that are summed afterwards, and suggest it only for special cases such as small C ([Smith et al., IPDPS'14](https://www.cs.utexas.edu/~flame/pubs/blis3_ipdps14.pdf)).

The choice among the other loops depends on which caches each core shares. The BLIS documentation gives a decision rule ([BLIS Multithreading.md](https://github.com/flame/blis/blob/master/docs/Multithreading.md)), summarised here with the buffer behaviour from Smith et al.:

| Loop split | Cache topology where recommended | What each thread owns | What threads share |
|---|---|---|---|
| JC (outer column panels) | Private L3 per compute unit, e.g., multi-socket | Its own B panel; no shared packed buffers | Nothing packed |
| IC (row blocks of A) | Private L2 per core, shared L3 | Its own packed A block (in L2) | The packed B panel |
| JR (column micro-panels) | Cores share L2, private L1 | Its own B micro-panel (in L1) | One packed A block |

Sources: [BLIS Multithreading.md](https://github.com/flame/blis/blob/master/docs/Multithreading.md); [Smith et al., IPDPS'14](https://www.cs.utexas.edu/~flame/pubs/blis3_ipdps14.pdf); [Architecture-Aware Configuration, arXiv 1506.08988](https://arxiv.org/pdf/1506.08988).

These recommendations do not fully agree in practice. A BLIS-style study on an 8-core Xeon E5-2630 v3 at 2.4 GHz parallelised the JR loop and reached **245 GFLOPS**, about 80% of the 307 GFLOP/s that the peak formula gives at that clock (author's arithmetic). Its nc, kc, mc were 4032, 256 and 72 ([Catalán et al., arXiv 1804.07017](https://arxiv.org/pdf/1804.07017)). Smith et al., however, report that on Xeon Phi splitting the JR loop alone performs poorly because each thread gets too little work ([Smith et al., IPDPS'14](https://www.cs.utexas.edu/~flame/pubs/blis3_ipdps14.pdf)). The report therefore follows the decision rule above: choose the loop by the cache topology of the target CPU, and check it by measurement. OpenBLAS partitions C into regions along m and n in its threaded level-3 driver, which also avoids overlapping writes ([OpenBLAS level3_thread.c](https://fossies.org/linux/OpenBLAS/driver/level3/level3_thread.c)).

Load balance is a matter of divisibility. Smith et al. report load-imbalance "divots" when mr times the thread count does not divide m ([Smith et al., IPDPS'14](https://www.cs.utexas.edu/~flame/pubs/blis3_ipdps14.pdf)). With static scheduling, the number of row blocks per thread should be kept as even as possible. Smith et al. also report that IC-loop splitting suffers when m is smaller than mc times the thread count. The sources give no general balancing rule.

Buffer ownership follows from the split. Under an IC split, each thread packs its own A block and reads a shared B panel. Under a JR split, the threads share one A block and each reads a different B micro-panel. Catalán et al. describe the JR case: all threads collaborate to pack Ac and Bc, the buffers are shared, and each thread operates on a distinct micro-panel of Bc ([Catalán et al., arXiv 1804.07017](https://arxiv.org/pdf/1804.07017)). Synchronisation points follow from this. A barrier is needed after the shared buffer is packed and before any thread reads it, and another before the buffer is overwritten. The OpenMP default barrier at the end of `omp for` provides this unless `nowait` is used ([OpenMP SC'05 tutorial](https://www.openmp.org/wp-content/uploads/omp-in-action-SC05.pdf)). The sources do not show the exact barrier placement in current BLIS or OpenBLAS.

The skeleton below uses the JR split. It is an illustrative pattern, not a listing from a source. The B panel is packed by the master thread, and the implicit barriers at the ends of the `omp for` loops protect both shared buffers.

```c
#include <omp.h>
#include <stdlib.h>

// Illustrative pattern: JR (loop 4) split across threads, packed buffers shared.
// Assumes MC, KC, NC, MR, NR, pack_A_block, pack_B_panel, and
// microkernel_MRxNR are defined elsewhere (see the kernel above).
void gemm_jr_parallel(int m, int n, int k,
                      const double *A, const double *B,
                      double *C, int ldc)
{
    // Shared buffers: allocated once, aligned to 32 bytes for aligned loads.
    double *Ac = aligned_alloc(32, MC * KC * sizeof(double));  // shared A block
    double *Bc = aligned_alloc(32, KC * NC * sizeof(double));  // shared B panel

    for (int jc = 0; jc < n; jc += NC) {                 // loop 1: serial
        int nb = (n - jc < NC) ? n - jc : NC;
        for (int pc = 0; pc < k; pc += KC) {             // loop 2: never split
            int kb = (k - pc < KC) ? k - pc : KC;
            pack_B_panel(kb, nb, &B[pc + jc * k], k, Bc);  // master packs B

            #pragma omp parallel                         // team starts here
            {
                for (int ic = 0; ic < m; ic += MC) {     // loop 3: every thread walks it
                    int mb = (m - ic < MC) ? m - ic : MC;

                    // Pack the shared A block cooperatively: each thread packs
                    // a slice of the row micro-panels.
                    #pragma omp for schedule(static)
                    for (int ir = 0; ir < mb; ir += MR)
                        pack_A_rows(&A[(ic + ir) + pc * m], m, kb, Ac, ir);
                    // Implicit barrier: Ac is complete before anyone reads it.

                    // Loop 4 (jr): each thread gets distinct column micro-panels.
                    #pragma omp for schedule(static)
                    for (int jr = 0; jr < nb; jr += NR)
                        for (int ir = 0; ir < mb; ir += MR)
                            microkernel_MRxNR(kb, &Ac[ir * kb],
                                              &Bc[jr * kb],
                                              &C[(ic + ir) + (jc + jr) * ldc],
                                              ldc);
                    // Implicit barrier: no thread repacks Ac while another still reads it.
                }
            }
        }
    }
    free(Ac);
    free(Bc);
}
```

The thread settings should be made outside the code, for example:

```bash
export OMP_NUM_THREADS=8          # one thread per physical core
export OMP_PLACES=cores           # one place per physical core
export OMP_PROC_BIND=close        # keep threads together when they share cache
./gemm_bench
```

For an IC split, the pattern changes: each thread allocates its own Ac inside the parallel region and packs its own row block, while B is shared. The BLIS documentation and a GitHub design both describe this pattern, but no single published listing with all the buffer and barrier details was found ([gemm_multiThreads README](https://github.com/ditatteda01/gemm_multiThreads)).

Pinning matters for performance consistency. The OpenMP course guidance is to set OMP_PLACES=cores so that one thread sits on each core, and to choose OMP_PROC_BIND=close or spread ([FAU HPC course](https://moodle.nhr.fau.de/mod/page/view.php?id=1928)). On a four-core Skylake, an OpenBLAS issue reports that pinning reduced the spread of matrix-multiply run times from 6.23–8.94 s to 5.44–5.49 s ([OpenBLAS issue #1653](https://github.com/OpenMathLib/OpenBLAS/issues/1653)). That is a single-machine result. If the application already runs an OpenMP outer loop, the BLAS thread count should be set to one to avoid oversubscription. This is an inference, and the sources support it only indirectly ([OpenBLAS issue #2052](https://github.com/xianyi/OpenBLAS/issues/2052)).

Scaling is sublinear mainly because the clock drops as more cores are busy. A Cascade Lake study (AVX-512, not AVX2) found DGEMM scales practically perfectly at a fixed 1.6 GHz, and that the slope change under turbo came from the all-core clock falling to **2.09 GHz** ([Understanding HPC Benchmark Performance, arXiv 2002.03344](https://arxiv.org/pdf/2002.03344)). A single-socket AVX2 study reports 59.2 GFLOPS per core at 3.7 GHz turbo and 33.6 GFLOPS at the 2.1 GHz base frequency ([H-LU nested tasks, arXiv 1906.00874](https://arxiv.org/pdf/1906.00874)). A NASA evaluation reports Haswell DGEMM efficiency of 71–76%, against 85–98% for Ivy Bridge, but the Haswell figure is computed against the non-AVX base frequency. With the AVX frequency, the same report gives 86–92% for LINPACK ([NASA evaluation](https://ntrs.nasa.gov/api/citations/20170000291/downloads/20170000291.pdf)). Memory bandwidth limits streaming kernels ([ECM model, arXiv 1509.03118](https://arxiv.org/pdf/1509.03118)), but blocked DGEMM is described as compute-bound. The sources disagree on uncore and L3 frequency effects, and no recent AVX2 scaling study with published per-core numbers was found.

## Correctness and timing need reference checks and controlled clocks

Correctness is checked by comparing the result with a reference BLAS. The HPC Challenge GEMM benchmark uses a normalised residual, **||C − C′|| / (ε × n × ||C||_F)**, where C′ is the reference result and ε is the machine epsilon ([HPCChallenge OpenCL GEMM, arXiv 2004.11059](https://arxiv.org/pdf/2004.11059)). Values near the level of ε are expected for a correct double-precision result. The BLIS test harness classifies residuals against per-datatype warn and fail thresholds, and it treats any NaN or Inf residual as a failure ([BLIS test_libblis.c](https://github.com/flame/blis/blob/master/testsuite/src/test_libblis.c)). The threshold values were not confirmed in the sources opened, so they are unknown here. One BLIS micro-kernel run reported residuals around 1e-17 for k from 100 to 500, with PASS results ([FZJ ukrgen testsuite](https://github.com/FZJ-JSC/jukefa-ukrgen)).

A tighter, componentwise check uses the classical bound for inner products. The error in each entry is bounded by γ_n times the sum of |a||b| for that entry, where γ_n = nu/(1 − nu) and u is the unit roundoff, which is about half of machine epsilon ([arXiv 2610.38983](https://arxiv.org/pdf/2610.38983); [Higham, arXiv 2412.19958](https://arxiv.org/pdf/2412.19958)). This bound grows with the inner dimension k, not with the size of C. A variant with γ_{n+1} for nonzero α comes from a 2026 preprint, not a standard test suite, so it should be treated as a caveat ([arXiv 2610.35420](https://arxiv.org/pdf/2610.35420)). A probabilistic model that gives √n·u growth rather than n·u is also recent and not yet established practice ([arXiv 2610.38983](https://arxiv.org/pdf/2610.38983)). Use one threshold style per test, not both.

Speed is reported as:

**GFLOP/s = 2mnk / (time in seconds × 10⁹)**

Timing practice differs between sources. BLIS repeats the call and takes the minimum time over repeats ([BLIS test_gemmtrsm_ukr.c](https://github.com/flame/blis/blob/master/testsuite/src/test_gemmtrsm_ukr.c)), which that file pairs with an extra m²n term for its triangular test. Intel's benchmark runs one initialisation call and then times consecutive calls, with four repetitions by default ([Intel benchmarking article](https://www.intel.com/content/www/us/en/developer/articles/technical/benchmarking-gemm-with-intel-mkl-and-blis-on-intel-processors.html)). FT-GEMM averages 20 repeats ([FT-GEMM, arXiv 2305.02444](https://arxiv.org/pdf/2305.02444)). Whichever is used, the warm-up call should be discarded, and the report should state the statistic.

Clock frequency is the largest pitfall. In one dgemm turbo experiment, the processor started at 3.4 GHz with each multiply taking about 60 ms. After about 12 s the temperature limit was reached and the clock fell to roughly 3.0–3.2 GHz ([Performance Modeling for Dense Linear Algebra, arXiv 1706.01341](https://arxiv.org/pdf/1706.01341)). Cooling changes how long turbo lasts ([arXiv 1706.01341](https://arxiv.org/pdf/1706.01341)). A thermal-adaptive benchmarking talk warns against extrapolating steady-state performance from short runs and recommends disabling turbo and starting from a clean power state ([Pitfalls of Benchmarking Thermally Adaptive Systems](https://acg.cis.upenn.edu/talks/wddd14_pitfalls_thermadaptive_talk.pdf)). The same talk reports measurement error up to 9% with turbo enabled and up to 8% with it disabled, but these come from different setups and should not be compared directly. Hyper-threading interleaves threads on one physical core and makes timings less predictable ([Virtual Machine Warmup, arXiv 1602.00602](https://arxiv.org/pdf/1602.00602)). The assumption that a benchmark has a warm-up phase is often false ([arXiv 1608.04295](https://arxiv.org/pdf/1608.04295)), so warm-up should be checked rather than assumed.

Percentage of peak must use the clock the cores actually sustain under AVX load, not the base clock. A cascading-GEMM paper gives single-core double-precision peak of 72 GFLOPS from a 4.5 GHz turbo clock, which is 4.5 × 16, so it is not a base-clock figure ([Cascading GEMM, arXiv 2303.04353](https://arxiv.org/pdf/2303.04353)).

A reference yardstick for one core is available from the i7-8700K study. Its naive Clang loop reached 0.47 GFLOPS, which the paper reports as 0.6% of peak. That implies a single-core peak of about **78 GFLOP/s** (author's arithmetic from those two figures). Against that peak, the same study reports OpenBLAS at **68.84 GFLOPS**, MKL at **68.76**, and BLIS at **63.12**, or roughly 80–90% of peak ([arXiv 2003.00532](https://arxiv.org/pdf/2003.00532)). This is a Skylake-class core, not Haswell, and no absolute OpenBLAS or MKL figure for a Haswell AVX2 core was retrieved. A realistic target for a hand-written kernel is therefore a large fraction of the same-clock single-core peak, verified on the target machine.

Two implementation pitfalls are documented. First, BLIS once read C even when β = 0, so NaN or Inf in uninitialised C propagated into results. BLAS semantics allow C to be uninitialised in that case ([BLIS PR #61](https://github.com/ishandutta2007/blis/pull/61)). Second, a single run may pass the BLAS tests while the library's own tests fail. BLIS reported such a case, where the BLAS tests passed but some gemmt tests failed ([BLIS issue #980](https://github.com/flame/blis/issues/980)). A complete test should therefore include both a reference comparison and special values.

## Conclusion

The main lesson is that a fast AVX2 GEMM is built from layers, and each layer has a formula. The count is 2mnk flops, the ceiling is clock × cores × 16 flops per cycle, and the blocking rule sets the block sizes from the L1 and L2 capacities. The register tile must supply enough independent FMA chains, and the outer loop chosen for threading must match the cache topology so that no two threads write the same part of C. A reader who wants to apply this to a new CPU should first read its clock, core count and cache sizes from the vendor specification, then compute the peak and the kc bound, and then measure. The sources give no verified AVX2 parameter set for a current Zen or recent Intel part, so the Haswell numbers here are the best-documented case, not a general answer.

Several questions remain open, and the report should not present them as settled. The packing decision for small or skinny shapes is disputed between FlashGEMM and Intel, and no AVX2 measurement settles it. The analytic and empirical approaches to block sizes both have evidence, and the analytic case rests on older machines. The thread-split choice differs between BLIS guidance and some measured studies, so a short topology check and a sweep are needed. Frequency is the largest source of error in both scaling and timing, so every reported GFLOP/s figure should state the clock, the number of active cores, and the timing statistic. With those controls in place, a blocked, packed, register-tiled kernel using AVX2 FMA intrinsics and a single well-chosen parallel loop should get close to the reference libraries on the same hardware, and the correctness checks above will show whether it does.
