# Understand How PAC Learning Guarantees Generalization

Probably Approximately Correct (PAC) learning describes when examples can support a reliable rule for predicting labels on future cases. “Probably” refers to how often the guarantee succeeds across possible training samples; “approximately correct” means that, when it succeeds, the rule’s error on new examples is no greater than a chosen tolerance. In the standard binary setting, an example is an input paired with one of two labels, and a learner chooses a prediction rule from a set of candidates called a hypothesis class ([Cornell, “The PAC Model”](https://www.cs.cornell.edu/courses/cs6781/2020sp/lectures/03-pac1.pdf#page=2)). The central guarantee is that the learned rule has error at most \(\epsilon\) with probability at least \(1-\delta\), where \(\epsilon\) sets the allowed error and \(\delta\) sets the allowed chance of failure ([MIT 6.790, “Learnability and VC Dimension”](https://gradml.mit.edu/supervised/learnability_and_vc/)). For a finite class whose candidates include the true labeling rule, a standard sufficient sample size is \(\left\lceil(\ln|\mathcal H|+\ln(1/\delta))/\epsilon\right\rceil\) independent examples ([Cornell, “The PAC Model”](https://www.cs.cornell.edu/courses/cs6781/2020sp/lectures/03-pac1.pdf#page=2)). This is a statistical guarantee about new examples drawn from the same distribution as the training data—not a promise that every prediction is right, every training run succeeds, or the rule is quick to compute ([Berkeley CS 272 notes, “The PAC Model”](https://people.eecs.berkeley.edu/~nika/courses/cs272/f25/02-consistency-pac.pdf#page=5)).

## A learner chooses among rules using labeled examples

Let \(\mathcal X\) be the set of possible inputs, such as days described by their weather, and let each input receive a label \(y\in\{0,1\}\), meaning “no” or “yes.” A labeled example is a pair \((x,y)\); a training sample of size \(m\) is a collection of such pairs. The unknown target rule \(c\) supplies the correct label, while a hypothesis \(h\) is a candidate rule and the hypothesis class \(\mathcal H\) is the set of candidates the learner may choose from ([Cornell, “The PAC Model”](https://www.cs.cornell.edu/courses/cs6781/2020sp/lectures/03-pac1.pdf#page=2)).

For example, suppose the inputs are the numbers \(1\) through \(5\), and the target says “yes” for numbers at least \(3\), and “no” otherwise. Then \((2,0)\) and \((4,1)\) are labeled examples. A candidate might say “yes” for numbers at least \(4\); a class of candidates could contain one rule for each possible cutoff. These are illustrative rules, not results from an empirical study ([Cornell, “The PAC Model”](https://www.cs.cornell.edu/courses/cs6781/2020sp/lectures/03-pac1.pdf#page=2)).

A rule’s **true error** is the chance it disagrees with the target on a fresh input drawn from the underlying distribution:
\[
\operatorname{err}_{\mathcal D}(h)
=\Pr_{x\sim\mathcal D}[h(x)\ne c(x)].
\]
Here, \(\mathcal D\) describes how likely different inputs are, and \(\Pr\) means “probability,” or chance. The formula counts disagreement in the long-run distribution of possible inputs rather than only on the examples already observed ([Cornell, “The PAC Model”](https://www.cs.cornell.edu/courses/cs6781/2020sp/lectures/03-pac1.pdf#page=2)).

**Empirical error** is the fraction of training examples the rule gets wrong. For a sample \(S=((x_1,y_1),\ldots,(x_m,y_m))\), it is
\[
\operatorname{err}_{S}(h)
=\frac{1}{m}\sum_{i=1}^{m}\mathbf 1\{h(x_i)\ne y_i\}.
\]
The indicator \(\mathbf 1\{\cdot\}\) contributes \(1\) when the statement inside the braces is true and \(0\) otherwise; adding these contributions counts the mistakes, and dividing by \(m\) gives their share of the sample ([Cornell, “The PAC Model”](https://www.cs.cornell.edu/courses/cs6781/2020sp/lectures/03-pac1.pdf#page=2)). In the number example, if a candidate misses one of four labeled examples, its empirical error is \(1/4\). That observed fraction need not equal its true error: the sample may miss some kinds of inputs or represent their frequencies poorly ([Cornell, “The PAC Model”](https://www.cs.cornell.edu/courses/cs6781/2020sp/lectures/03-pac1.pdf#page=2)).

## The PAC guarantee separates error from confidence

A PAC guarantee says that the output rule’s true error is at most \(\epsilon\), except with probability at most \(\delta\):
\[
\Pr_{S}\!\left[\operatorname{err}_{\mathcal D}(h_S)\leq\epsilon\right]\geq 1-\delta.
\]
The subscript \(S\) means that the probability is over which training sample is drawn; \(h_S\) is the rule the learner produces from that sample. Thus, \(\epsilon\) controls the permitted error on future examples, while \(\delta\) controls the chance that the training sample leads to a rule outside that error limit ([MIT 6.790, “Learnability and VC Dimension”](https://gradml.mit.edu/supervised/learnability_and_vc/)).

The standard finite-class result uses three key assumptions: examples are independent draws from the same fixed distribution; the target rule is represented in the class, so a zero-error candidate exists; and the learner returns a candidate that matches every training label, called a **consistent** hypothesis. Under these assumptions, a sufficient sample size is
\[
m\geq\left\lceil
\frac{\ln|\mathcal H|+\ln(1/\delta)}{\epsilon}
\right\rceil.
\]
Here \(m\) is the number of examples, \(|\mathcal H|\) is the number of candidate rules, and \(\ln\) is the natural logarithm. The ceiling means round up to a whole example. This is a sufficient upper bound, not necessarily the smallest sample size the particular problem needs ([Berkeley CS 272 notes, “PAC Learnability of Finite Concept Classes”](https://people.eecs.berkeley.edu/~nika/courses/cs272/f25/02-consistency-pac.pdf#page=5); [University of Delaware lecture notes, “Finite Hypothesis Class: Realizable Case”](https://www.eecis.udel.edu/~xwu/class/ELEG602/Lecture2.pdf#page=14)).

## A short probability argument derives the sample bound

Call a rule “bad” if its true error is greater than \(\epsilon\). Suppose one fixed rule has true error \(q\). It is correct on one random example with probability \(1-q\); because the examples are independent, the chance it gets all \(m\) examples right is the product of those per-example chances:
\[
(1-q)^m.
\]
If the rule is bad, then \(q>\epsilon\), so this chance is less than \((1-\epsilon)^m\). The inequality \(1-u\leq e^{-u}\) gives \((1-\epsilon)^m\leq e^{-m\epsilon}\); intuitively, the exponential curve \(e^{-u}\) lies above the straight line \(1-u\) for nonnegative \(u\) ([Berkeley CS 272 notes, “PAC Learnability of Finite Concept Classes”](https://people.eecs.berkeley.edu/~nika/courses/cs272/f25/02-consistency-pac.pdf#page=5); [Princeton COS 324 homework solutions, “Fundamental theorem for PAC learnability”](https://www.cs.princeton.edu/courses/archive/fall17/cos324/homework/hw3_solution.pdf#page=1)).

That calculation concerns one candidate. To account for all candidates, use the **union bound**: the chance that at least one of several events happens is no greater than the sum of their individual chances. With at most \(|\mathcal H|\) candidates, the probability that any bad rule nevertheless matches every training example is therefore at most
\[
|\mathcal H|e^{-m\epsilon}.
\]
The union bound does not require the candidates’ events to be independent, and it may overcount when events overlap ([Berkeley CS 272 notes, “PAC Learnability of Finite Concept Classes”](https://people.eecs.berkeley.edu/~nika/courses/cs272/f25/02-consistency-pac.pdf#page=5)).

A consistent learner can fail the desired error guarantee only if some bad rule remains consistent with the sample. To make that failure chance no more than \(\delta\), require
\[
|\mathcal H|e^{-m\epsilon}\leq\delta.
\]
Taking natural logarithms and rearranging yields
\[
-m\epsilon\leq \ln\delta-\ln|\mathcal H|
\quad\Longrightarrow\quad
m\geq\frac{\ln|\mathcal H|+\ln(1/\delta)}{\epsilon}.
\]
Rounding up gives the integer sample bound above. The reasoning explains why smaller tolerated error requires more examples, while a larger candidate class or a smaller allowed failure probability also raises the bound ([Berkeley CS 272 notes, “PAC Learnability of Finite Concept Classes”](https://people.eecs.berkeley.edu/~nika/courses/cs272/f25/02-consistency-pac.pdf#page=5)).

## A four-rule example makes the guarantee concrete

Imagine that each example is either a rainy day or a sunny day. Suppose rainy days make up \(20\%\) of the distribution and sunny days \(80\%\); the correct rule says “yes” for rainy and “no” for sunny. Consider four candidates: always yes, always no, the correct rule, and its reverse. These are constructed illustrative values, not measurements from a dataset ([UC Berkeley, “Consistency versus PAC”](https://people.eecs.berkeley.edu/~nika/courses/cs272/f25/02-consistency-pac.pdf#page=5)).

If a training sample contains only rainy days, both “always yes” and the correct rule match every observed label. Yet “always yes” has true error \(80\%\), because it is wrong on every sunny day. This shows why zero training mistakes alone do not establish good performance on new examples: an important kind of input may be absent from the sample ([UC Berkeley, “Consistency versus PAC”](https://people.eecs.berkeley.edu/~nika/courses/cs272/f25/02-consistency-pac.pdf#page=5)).

For this class, \(|\mathcal H|=4\). Choose an allowed true error of \(\epsilon=0.2\) and a failure probability of \(\delta=0.05\), so the requested confidence is \(95\%\). Substituting into the finite-class bound gives
\[
m\geq\frac{\ln 4+\ln 20}{0.2}
=\frac{\ln 80}{0.2}
\approx21.91,
\]
so round up to \(22\) examples. Under the theorem’s assumptions, this is enough to guarantee at least a \(95\%\) chance that every rule consistent with the sample has true error at most \(20\%\) ([UC Berkeley, “Consistency versus PAC”](https://people.eecs.berkeley.edu/~nika/courses/cs272/f25/02-consistency-pac.pdf#page=5)). The bound is deliberately cautious: it is sufficient, but it does not claim that this particular problem truly needs \(22\) examples. Nor does a \(95\%\) guarantee mean that each prediction is correct with \(95\%\) probability; it concerns the learned rule’s overall error on new inputs from the stated distribution ([MIT 6.790, “Learnability and VC Dimension”](https://gradml.mit.edu/supervised/learnability_and_vc/); [UC Berkeley, “Consistency versus PAC”](https://people.eecs.berkeley.edu/~nika/courses/cs272/f25/02-consistency-pac.pdf#page=5)).

## Variants change the success target and the complexity measure

**Realizability** means the candidate class contains a rule with zero true error. If that is not true—or if labels are noisy—the learner cannot generally promise to find a nearly error-free rule. In the **agnostic** setting, the target instead becomes “perform nearly as well as the best candidate in the class”:
\[
\operatorname{err}_{\mathcal D}(h)
\leq \inf_{h'\in\mathcal H}\operatorname{err}_{\mathcal D}(h')+\epsilon.
\]
The infimum denotes the best error achievable within the class, or its limiting best value if no candidate attains it. Unlike the realizable guarantee, this allows unavoidable error and bounds only the learner’s extra error above the best available rule ([Cornell, “The PAC Model”](https://www.cs.cornell.edu/courses/cs6781/2020sp/lectures/03-pac1.pdf#page=2); [MIT 6.790, “Learnability and VC Dimension”](https://gradml.mit.edu/supervised/learnability_and_vc/)).

For a finite class and bounded losses, a standard empirical-risk-minimization analysis gives sample complexity of order
\[
m=O\!\left(\frac{(b-a)^2}{\epsilon^2}
\log\frac{|\mathcal H|+1}{\delta}\right),
\]
where losses lie between \(a\) and \(b\), and \(O(\cdot)\) means the bound holds up to constant factors. For binary classification with the usual zero-one loss, \(a=0\) and \(b=1\). The reason for the different dependence on \(\epsilon\) is that this argument estimates possibly nonzero errors: concentration bounds deviations on the scale of \(1/\sqrt m\), so reducing the deviation to \(\epsilon\) requires a sample size proportional to \(1/\epsilon^2\). More explicitly, if every candidate’s sample error is within \(\epsilon/2\) of its true error, choosing the candidate with the lowest sample error costs at most \(\epsilon/2\) in estimation and another \(\epsilon/2\) in comparison with the best candidate, for at most \(\epsilon\) excess error overall ([UBC, “PAC learning; no free lunch”](https://www.cs.ubc.ca/~dsuth/532D/26w1/notes/html/chap_pac-nfl.html); [MIT 6.790, “Learnability and VC Dimension”](https://gradml.mit.edu/supervised/learnability_and_vc/)).

A class need not be finite to be learnable. For binary classification, the **VC dimension** \(d\) measures how many points a class can label in every possible way: a set is shattered when every assignment of labels to its points can be produced by some rule in the class, and \(d\) is the largest size of such a set. The related growth function counts how many distinct labelings the class can produce on a finite sample; Sauer’s lemma bounds that count by \(\sum_{i=0}^{d}\binom Ni\) on \(N\) points, making it polynomial in \(N\) when \(d\) is finite. Thus, for an infinite class, the relevant control can be the number of behaviors it exhibits on the observed data, rather than the total number of rules ([MIT 6.790, “Learnability and VC Dimension”](https://gradml.mit.edu/supervised/learnability_and_vc/)).

For finite-VC binary classes, a standard realizable upper bound is of order \((d\log(1/\epsilon)+\log(1/\delta))/\epsilon\), while the optimal distribution-free rate for total concept classes is \(\Theta((d+\log(1/\delta))/\epsilon)\), where \(\Theta\) indicates matching upper and lower bounds up to constant factors. The difference matters: the logarithmic factor appears in a classic consistent-learner bound but is not necessary for the optimal learner in the cited total-class result. In the agnostic VC setting, the standard order is \((d+\log(1/\delta))/\epsilon^2\); some elementary analyses produce an extra logarithmic factor, so a bound’s proof method and whether it is optimal should be checked before comparing formulas ([MIT 6.790, “Learnability and VC Dimension”](https://gradml.mit.edu/supervised/learnability_and_vc/); [Steve Hanneke, “The Optimal Sample Complexity of PAC Learning”](https://jmlr.csail.mit.edu/papers/volume17/15-389/15-389.pdf); [UBC, “PAC learning; no free lunch”](https://www.cs.ubc.ca/~dsuth/532D/26w1/notes/html/chap_pac-nfl.html)).

Finally, PAC sample complexity is not the same as computational efficiency. The finite-class theorem counts examples and guarantees that a consistent rule, if found, generalizes; it does not prove that finding that rule is quick. Efficient PAC learning separately requires suitable bounds on both sample use and running time, and restrictions such as requiring the output to belong to the original class can affect computational difficulty ([Linial, Mansour, and Rivest, “Results on Learnability and the Vapnik–Chervonenkis Dimension”](https://people.csail.mit.edu/rivest/pubs/LMR91.pdf#page=2); [Oxford, “Computational Learning Theory”](https://www.cs.ox.ac.uk/people/varun.kanade/teaching/CLT-MT2024/lectures/CLT%20%28updated%29.pdf#page=61)). The guarantees discussed here also rely on independent examples from the same distribution; they do not, by themselves, cover dependent data, a changing future distribution, or every technical issue that can arise for partial hypotheses or measurability ([Berkeley CS 272 notes, “The PAC Model”](https://people.eecs.berkeley.edu/~nika/courses/cs272/f25/02-consistency-pac.pdf#page=5); [Steve Hanneke, “The Optimal Sample Complexity of PAC Learning”](https://jmlr.csail.mit.edu/papers/volume17/15-389/15-389.pdf); [“PAC Learnability: Proofs and Sample Complexity Bounds,” Theorem 41](https://web.math.princeton.edu/~nalon/PDFS/PCC.pdf#page=38)).

## Conclusion

PAC learning turns a vague claim—“this rule seems to work”—into a precise statement about error on future examples and the probability that training produces a rule meeting that error target. The finite-class proof is especially useful for beginners because it builds the guarantee from counting mistakes, multiplying probabilities across independent examples, and accounting for all candidate rules.

Its practical meaning depends on the assumptions: realizability supports the simpler \(1/\epsilon\) bound, agnostic learning compares against the best available candidate and commonly incurs \(1/\epsilon^2\) dependence, and capacity measures such as VC dimension handle classes too large to count directly. In every case, a statistical guarantee is only as relevant as its data assumptions—and it does not, by itself, promise a fast algorithm.
