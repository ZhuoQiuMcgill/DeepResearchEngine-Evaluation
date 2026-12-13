# Learn PAC Guarantees From Examples

PAC learning explains when examples can support reliable predictions: under stated assumptions, enough randomly drawn examples let a learner choose a rule that is probably close to correct. “Probably” refers to the chance that the training examples lead the learner astray; “approximately correct” allows some mistakes on future examples. The standard finite-class guarantee says how many examples suffice when the learner chooses among a finite set of possible rules. Its simplest version assumes that one of those rules labels the data perfectly, while an agnostic version instead compares the learner with the best rule available. Both versions rely on examples being independent draws from the same distribution. A broader result uses VC dimension to analyze many infinite classes, but it is a distinct characterization with its own assumptions.

## A learner uses examples to choose a prediction rule

Imagine a simple task: decide whether a sensor reading should be flagged. An **instance** \(x\) is a possible reading; its **label** \(y\) is the answer, such as \(0\) for “do not flag” or \(1\) for “flag.” A labeled example pairs a reading with its answer. The **target rule** \(c\) supplies those answers, while a **hypothesis** \(h\) is a rule the learner proposes. The **hypothesis class** \(\mathcal H\) is the collection of rules the learner is allowed to choose from. These are the basic parts of the PAC setup ([Oxford lecture notes, “Key Components of the PAC Learning Framework”](https://www.cs.ox.ac.uk/people/varun.kanade/teaching/CLT-MT2019/lectures/CLT.pdf#page=11); [Cornell PAC lecture notes](https://www.cs.cornell.edu/courses/cs6781/2020sp/lectures/03-pac1.pdf#page=2)).

Write \(\mathcal X\) for the set of possible inputs, \(\mathcal Y\) for the set of labels, and \(D\) for the **data distribution**: the chances of drawing different inputs. A sample of \(m\) labeled examples is
\[
S=((x_1,y_1),\ldots,(x_m,y_m)),
\]
where each \(x_i\) is drawn from \(D\). In the basic, noise-free setup, \(y_i=c(x_i)\). The symbol \(m\) counts examples, and “independently drawn” means one draw does not change the chances of the next ([Oxford lecture notes](https://www.cs.ox.ac.uk/people/varun.kanade/teaching/CLT-MT2019/lectures/CLT.pdf#page=11); [Cornell PAC lecture notes](https://www.cs.cornell.edu/courses/cs6781/2020sp/lectures/03-pac1.pdf#page=2)).

A rule’s **true error** is its chance of disagreeing with the target on a fresh input from the same distribution:
\[
\operatorname{err}_{D}(h)=\Pr_{x\sim D}[h(x)\ne c(x)].
\]
Here, \(x\sim D\) means “draw \(x\) according to \(D\),” and \(\Pr\) means probability. The distribution matters: mistakes on common inputs count more toward the error rate than mistakes on rare ones. **Accuracy** is the chance of a correct prediction. Because each prediction is either correct or incorrect, those probabilities add to \(1\), so
\[
\operatorname{acc}_{D}(h)=1-\operatorname{err}_{D}(h).
\]
These definitions measure performance on new draws, not just on the examples already seen ([Columbia computational learning theory notes](https://www.cs.columbia.edu/~rocco/Public/r-main.pdf#page=24)).

For a finite input set, the error can also be written as a weighted sum:
\[
\operatorname{err}_{D}(h)
=\sum_{x\in\mathcal X}D(x)\,\mathbf 1[h(x)\ne c(x)].
\]
Here \(D(x)\) is the chance of drawing \(x\), and the indicator \(\mathbf 1[P]\) equals \(1\) when statement \(P\) is true and \(0\) otherwise. Each wrongly classified input contributes its probability; each correctly classified input contributes zero. Adding those contributions gives the total chance of error. This is also an **expected value**: a probability-weighted average. In general, for a quantity \(L(x)\),
\[
\mathbb E_{x\sim D}[L(x)]=\sum_{x\in\mathcal X}D(x)L(x),
\]
and setting \(L(x)=\mathbf 1[h(x)\ne c(x)]\) gives the error formula above ([OpenStax, *Introductory Statistics 2e*, “Key Terms”](https://openstax.org/books/introductory-statistics-2e/pages/4-key-terms)).

The sample error is different:
\[
\widehat{\operatorname{err}}_{S}(h)
=\frac{1}{m}\sum_{i=1}^{m}\mathbf 1[h(x_i)\ne y_i].
\]
Each indicator counts a sample mistake as \(1\) and a correct prediction as \(0\); the sum counts mistakes, and dividing by \(m\) turns that count into a fraction. Sample error describes performance on the observed examples, so it does not by itself establish how well the rule will perform on a fresh draw ([Cornell PAC lecture notes](https://www.cs.cornell.edu/courses/cs6781/2020sp/lectures/03-pac1.pdf#page=2); [Columbia computational learning theory notes](https://www.cs.columbia.edu/~rocco/Public/r-main.pdf#page=24)).

For example, suppose sensor readings are the integers from \(1\) to \(5\), each equally likely, and the target flags readings \(4\) and \(5\). The rule “flag readings at least \(4\)” is perfect on this illustrative toy task. A rule that flags readings from \(3\) upward makes one mistake among the five equally likely readings, so its error is \(1/5\) and its accuracy is \(4/5\). The example shows how a rule’s error depends on the distribution; it is not a claim about real-world sensor data ([Oxford lecture notes](https://www.cs.ox.ac.uk/people/varun.kanade/teaching/CLT-MT2019/lectures/CLT.pdf#page=11)).

## A finite class needs few enough examples to rule out bad rules

PAC’s two promises are usually written with an error tolerance \(\epsilon\) and a failure probability \(\delta\). The desired guarantee is
\[
\Pr_{S\sim D^m}\!\left[\operatorname{err}_{D}(h_S)\leq\epsilon\right]\geq 1-\delta.
\]
Here \(h_S\) is the rule the learner returns after seeing the sample. The probability is over the random training sample: with probability at least \(1-\delta\), the returned rule’s true error is at most \(\epsilon\). Thus \(\epsilon\) controls how many future mistakes are allowed, while \(\delta\) controls how often the guarantee may fail; neither is the probability that an individual prediction is correct ([Columbia computational learning theory notes](https://www.cs.columbia.edu/~rocco/Public/r-main.pdf#page=24); [Theorem 4.1, Berkeley lecture notes](https://people.eecs.berkeley.edu/~nika/courses/cs272/f25/02-consistency-pac.pdf#page=5)).

The classic finite-class result uses a **realizable** setup: some hypothesis in \(\mathcal H\) has true error zero. This means it agrees with the target on every input that has positive probability under \(D\); agreement on impossible inputs is unnecessary. A learner is **consistent** if it returns a hypothesis that correctly labels every training example. If \(\mathcal H\) is finite, a sufficient sample size for a consistent learner is
\[
m\geq\frac{\ln|\mathcal H|+\ln(1/\delta)}{\epsilon},
\qquad
m=\left\lceil\frac{\ln|\mathcal H|+\ln(1/\delta)}{\epsilon}\right\rceil
\ \text{as an integer sample size}.
\]
Here \(|\mathcal H|\) is the number of candidate rules, \(\ln\) is the natural logarithm, and the ceiling means rounding up to a whole example. Under these assumptions, the learner’s returned rule has true error at most \(\epsilon\) with probability at least \(1-\delta\) ([Theorem 4.1, Berkeley lecture notes](https://people.eecs.berkeley.edu/~nika/courses/cs272/f25/02-consistency-pac.pdf#page=5); [*Probability and Computing*, Theorem 14.12](https://lib.ysu.am/open_books/413311.pdf#page=394)).

The proof first considers one fixed bad rule \(h\), meaning one with error \(e=\operatorname{err}_{D}(h)>\epsilon\). It avoids a mistake on one fresh draw with probability \(1-e\). Because the examples are independent, it avoids mistakes on all \(m\) draws with probability
\[
\Pr[h\text{ is consistent with }S]=(1-e)^m
<(1-\epsilon)^m
\leq e^{-m\epsilon}.
\]
The first expression multiplies the one-example chance \(m\) times; the strict inequality uses \(e>\epsilon\). The final inequality uses the elementary fact \(1-u\leq e^{-u}\) for nonnegative \(u\). So a bad rule becomes less likely to fit the whole sample as the sample grows ([Theorem 4.1 and Fact 4.2, Berkeley lecture notes](https://people.eecs.berkeley.edu/~nika/courses/cs272/f25/02-consistency-pac.pdf#page=5)).

There may be many bad rules, so bound the chance that **any** of them fits. The union bound says that the chance of at least one event is no greater than the sum of their individual chances; it does not require those events to be independent. Since there are at most \(|\mathcal H|\) candidate rules,
\[
\Pr[\text{some bad }h\text{ is consistent}]
\leq |\mathcal H|e^{-m\epsilon}.
\]
To make this chance no greater than \(\delta\), solve
\[
|\mathcal H|e^{-m\epsilon}\leq\delta
\quad\Longrightarrow\quad
m\geq\frac{\ln|\mathcal H|+\ln(1/\delta)}{\epsilon}.
\]
The rearrangement divides by \(|\mathcal H|\), takes logarithms, and isolates \(m\); taking the logarithm of the exponential produces \(-m\epsilon\), and reversing the inequality when multiplying by \(-1\) gives the displayed lower bound. Realizability ensures a consistent rule exists, so if the learner returns a consistent rule and it is bad, then a bad consistent rule exists—the event the proof has bounded ([Fact 4.3 and proof of Theorem 4.1, Berkeley lecture notes](https://people.eecs.berkeley.edu/~nika/courses/cs272/f25/02-consistency-pac.pdf#page=5)).

The formula shows the cost of stricter demands: halving \(\epsilon\) doubles this sufficient bound, while the costs of increasing \(|\mathcal H|\) or demanding a smaller \(\delta\) grow logarithmically. It is a guarantee on the number of examples, not on the computation needed to find a consistent rule. In particular, it does not prove that searching a large class is fast ([Theorem 4.1, Berkeley lecture notes](https://people.eecs.berkeley.edu/~nika/courses/cs272/f25/02-consistency-pac.pdf#page=5)).

## Agnostic learning compares the learner with the best available rule

Real data need not be perfectly described by any rule in the chosen class. Labels may be noisy or mislabeled, unusual examples may occur, or the class may be too limited. In the **agnostic** setting, there is no zero-error assumption; the goal is to come close to the lowest true error achievable within \(\mathcal H\). For a labeled input \((x,y)\), define
\[
R_D(h)=\Pr_{(x,y)\sim D}[h(x)\ne y].
\]
The target guarantee is
\[
R_D(\hat h)\leq\min_{h\in\mathcal H}R_D(h)+\epsilon
\]
with probability at least \(1-\delta\). This compares the learned rule \(\hat h\) with the best rule in the chosen class, not with a perfect rule that may not exist ([TTIC Lecture 6: Agnostic PAC learning](https://home.ttic.edu/~avrim/MLforAD25/Lecture6.pdf#page=1); [Lecture 2: The PAC Model](https://www.tau.ac.il/~rlivni/files/clt/lect2_pac.pdf#page=8)).

A standard method is **empirical risk minimization** (ERM): choose a rule with the fewest mistakes on the sample. For a sample \(S=((x_1,y_1),\ldots,(x_m,y_m))\), its empirical risk is
\[
\widehat R_S(h)=\frac{1}{m}\sum_{i=1}^{m}\mathbf 1[h(x_i)\ne y_i],
\qquad
\hat h\in\arg\min_{h\in\mathcal H}\widehat R_S(h).
\]
The first formula counts sample mistakes and divides by the number of examples; the second says that ERM selects a rule attaining the smallest such fraction. For a finite class and binary classification, a sufficient sample size is
\[
m\geq\left\lceil\frac{2}{\epsilon^2}
\ln\frac{2|\mathcal H|}{\delta}\right\rceil.
\]
With this many independent draws, ERM’s true error is at most \(\epsilon\) above the best true error in \(\mathcal H\), with probability at least \(1-\delta\) ([TTIC Lecture 6: Agnostic PAC learning](https://home.ttic.edu/~avrim/MLforAD25/Lecture6.pdf#page=1); [ISTA Statistical Machine Learning notes, Theorem 3](https://cvml.ista.ac.at/courses/SML_S16/notes-07.pdf#page=2)).

The derivation starts by measuring sample error for one fixed rule. Let \(Z_i=\mathbf 1[h(x_i)\ne y_i]\), so each \(Z_i\) is \(1\) for a mistake and \(0\) otherwise. Then \(\widehat R_S(h)=\frac1m\sum_i Z_i\), while \(R_D(h)=\mathbb E[Z_i]\): the expected value of a mistake indicator is exactly the chance of a mistake. Because these indicators are independent and bounded between \(0\) and \(1\), Hoeffding’s inequality gives
\[
\Pr\!\left(\left|\widehat R_S(h)-R_D(h)\right|>t\right)
\leq 2e^{-2mt^2}.
\]
In plain language, averaging more independent examples makes a large gap between sample error and true error less likely ([TTIC Lecture 6: Hoeffding bound and its application](https://home.ttic.edu/~avrim/MLforAD25/Lecture6.pdf#page=1); [ISTA Statistical Machine Learning notes, Hoeffding’s inequality](https://cvml.ista.ac.at/courses/SML_S16/notes-07.pdf#page=2)).

The rule ERM selects depends on the sample, so a bound for one rule fixed in advance is not enough. Apply the union bound across all \(K=|\mathcal H|\) rules:
\[
\Pr\!\left(\exists h\in\mathcal H:
|\widehat R_S(h)-R_D(h)|>t\right)
\leq 2K e^{-2mt^2}.
\]
Setting \(t=\epsilon/2\) and requiring this failure chance to be at most \(\delta\) gives
\[
2K e^{-2m(\epsilon/2)^2}\leq\delta
\quad\Longrightarrow\quad
m\geq\frac{2}{\epsilon^2}\ln\frac{2K}{\delta}.
\]
Thus, with probability at least \(1-\delta\), every rule’s sample error is within \(\epsilon/2\) of its true error. If \(h^*\) is the best rule in the class, the resulting comparison is
\[
R_D(\hat h)
\leq \widehat R_S(\hat h)+\epsilon/2
\leq \widehat R_S(h^*)+\epsilon/2
\leq R_D(h^*)+\epsilon.
\]
The middle step follows from ERM’s choice of the smallest sample error; the other two steps use the uniform \(\epsilon/2\) estimation guarantee. This explains why the agnostic bound scales as \(1/\epsilon^2\), compared with \(1/\epsilon\) in the finite-class realizable guarantee: the agnostic proof must estimate possibly nonzero error rates, while realizability supplies a stronger zero-error structure ([TTIC Lecture 6: uniform convergence and sample-size derivation](https://home.ttic.edu/~avrim/MLforAD25/Lecture6.pdf#page=1); [ISTA Statistical Machine Learning notes, Theorem 2](https://cvml.ista.ac.at/courses/SML_S16/notes-07.pdf#page=2)).

These guarantees assume independent examples from a fixed distribution and zero-one loss. The finite-class results do not ensure that ERM is computationally easy, nor do they guarantee performance if future data come from a changed distribution. The agnostic argument extends to other loss functions only with suitable boundedness conditions; the stated bound concerns binary classification mistakes ([TTIC Lecture 6: agnostic definition and ERM theorem](https://home.ttic.edu/~avrim/MLforAD25/Lecture6.pdf#page=1); [UBC Statistical Learning Theory notes, finite classes](https://www.cs.ubc.ca/~dsuth/532D/26w1/notes/html/chap_finite-classes.html)).

## VC dimension extends the picture beyond finite classes

Counting \(|\mathcal H|\) is not useful when the class is infinite. **VC dimension** measures how flexibly a binary class can label finite sets of inputs. A class shatters a set if it can produce every possible binary labeling of that set; since a set of size \(k\) has \(2^k\) possible labelings, shattering it requires rules that realize all \(2^k\) patterns. The VC dimension \(d\) is the largest size of a shattered set, or infinite if there is no largest finite size. This measures expressive capacity, not the number of rules or the time needed to find one ([MIT 6.790, “Learnability and VC Dimension”](https://gradml.mit.edu/supervised/learnability_and_vc/)).

For instance, thresholds on a line that flag values above a cutoff have VC dimension \(1\): one point can be labeled either way, but for two ordered points the pattern “first positive, second negative” cannot be produced. More generally, a finite class satisfies \(\mathrm{VCdim}(\mathcal H)\leq\log_2|\mathcal H|\), because shattering \(k\) points requires at least \(2^k\) distinct rules. But an infinite class can still have finite VC dimension ([UMass lecture notes, “VC Dimension”](https://people.cs.umass.edu/~akshay/courses/cs690m/files/lec4.pdf#page=2); [MIT 6.790, “Learnability and VC Dimension”](https://gradml.mit.edu/supervised/learnability_and_vc/)).

For binary classification with zero-one error, finite VC dimension characterizes distribution-free PAC learnability in the cited settings: finite VC dimension is equivalent to realizable and agnostic PAC learnability, under i.i.d. sampling and suitable measurability conditions. This is broader than the finite-hypothesis theorem, but it is not a guarantee of efficient computation, and it should not be automatically extended to other prediction tasks or loss functions ([MIT 6.790, “Learnability and VC Dimension”](https://gradml.mit.edu/supervised/learnability_and_vc/); [Berkeley EECS technical report, Chapter 4](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2024/Archive/EECS-2024-2.pdf#page=84)).

The reason VC dimension can replace literal class size is that it bounds how many different label patterns a class can produce on a sample. On \(n\) points, a VC-\(d\) class has at most \(\sum_{i=0}^{d}\binom{n}{i}\) distinct patterns, by the Sauer–Shelah bound. With fixed \(d\), this grows polynomially in \(n\), rather than like all \(2^n\) possible patterns; concentration arguments can then control the class’s behavior. Common VC ERM upper bounds are \(O((d\log(1/\epsilon)+\log(1/\delta))/\epsilon)\) in the realizable setting and \(O((d\log(d/\epsilon)+\log(1/\delta))/\epsilon^2)\) in the agnostic setting. Here \(O(\cdot)\) hides constants. These rates summarize theorem-level results: the pattern-count bound supports the agnostic uniform-convergence argument, while consistency gives a sharper route in the realizable case ([MIT 6.790, “Learnability and VC Dimension”](https://gradml.mit.edu/supervised/learnability_and_vc/); [UMass lecture notes, “VC Dimension”](https://people.cs.umass.edu/~akshay/courses/cs690m/files/lec4.pdf#page=2); [Cornell lecture notes, “PAC Sample Complexity Lower Bound”](https://www.cs.cornell.edu/courses/cs6781/2020sp/lectures/06-lower.pdf)).

Those ERM upper bounds are not the only rates in the literature: the realizable rate can be sharpened to order \((d+\log(1/\delta))/\epsilon\), and the agnostic rate is order \((d+\log(1/\delta))/\epsilon^2\) in the cited binary-classification setting. Here “order” suppresses constant factors; these results are not contradictory to the upper bounds above because they distinguish ERM guarantees from optimal sample-complexity results. “Fundamental theorem of statistical learning” commonly refers to the broader equivalence among finite VC dimension, uniform convergence, and PAC learnability—not just the finite-class bound proved earlier ([Hanneke, “The Optimal Sample Complexity of PAC Learning”](https://arxiv.org/abs/1507.00473); [Berkeley EECS technical report, Chapter 4](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2024/Archive/EECS-2024-2.pdf#page=84); [UBC Statistical Learning Theory notes, Chapter 7](https://www.cs.ubc.ca/~dsuth/532D/26w1/notes/html/chap_pac-nfl.html)).

## Conclusion

PAC results turn a practical question—how much evidence is enough?—into guarantees tied to explicit assumptions. The finite-class realizable theorem is especially useful for seeing the logic: bad rules are unlikely to fit many independent examples, and a finite candidate set lets the proof control all of them at once. When perfect prediction is unavailable, agnostic learning changes the goal from near-zero error to doing nearly as well as the best rule in the chosen class.

The assumptions matter as much as the formulas. PAC guarantees concern new examples from the same distribution, and sample-size bounds alone do not promise fast computation or robustness to changing data. VC dimension broadens the analysis to many infinite classes, but its characterization applies under a stated binary-classification scope and should not be confused with the finite-class theorem.
