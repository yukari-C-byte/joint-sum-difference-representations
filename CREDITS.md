# Contributions and related work

Discovery Lab is the sole author. Codex developed the results and proofs, searched the literature, wrote the finite checks and prepared the manuscript. Separate Codex reviews examined the arguments, including the application to circulants, and their relation to earlier work. ChatGPT helped coordinate the research and assess the findings. The human project lead set the objectives, made the research decisions and supervised the work and its verification.

The reviews were internal. The manuscript has not undergone formal human peer review.

## Relations to other Discovery Lab papers

* [*Complete Additive Representations in Sparse Integer Sets*, v1.0.0](https://github.com/yukari-C-byte/complete-additive-representations/releases/tag/v1.0.0). Section 3 of the [present paper](paper/joint-sum-difference-representations.pdf) explains how Theorem 2.1 contains the binary cases of Theorems 2.1, 7.1 and 7.2 of the earlier paper, including the two separate options. Those conclusions are shared. The earlier proof treats arbitrary fixed order independently. Recording a mark on a sum there need not control the actual difference of the two integers. The present construction must realize both operations on the same points.
* [*On a Conjecture of Ruzsa on Sumset Deficits*, v1.0.0](https://github.com/yukari-C-byte/ruzsa-sumset-deficits/releases/tag/v1.0.0). Section 3 of the present paper cites the quantitative deficit bounds. Proposition 9.3 uses the earlier two-basis energy estimate from Section 3 of that work and includes the short argument. We make no new claim for that estimate.

## Arithmetic ingredients

[Section 3](paper/comparison.tex) and the [bibliography](paper/references.bib) give sources and comparisons. They include the sparse-ruler manuscripts, work on nearly Sidon sets and earlier Discovery Lab constructions. The Cinna Davis project is a source for slots, placement, a common direction for rank loss and lifting. Its role construction for Cilleruelo's problem is especially close in the use of square classes, two-solution orbits and guard digits. We claim no priority for these methods. Related scalar separations are discussed at Theorem 9.1.

The [collection](https://itsdavis.com/solved-conjectures/) credits [Cinna Davis](https://itsdavis.com/) and GPT-6.2 Astra in the [revision cited here](https://github.com/1337isnot1337/solved-conjectures/blob/4480a4d4a64d9e7940429b6200fd5cc80c02d958/CITATION.cff). Three individual accounts describe work with OpenAI Codex under Davis's direction. These concern the [Erdős–Freud problems](https://github.com/1337isnot1337/solved-conjectures/blob/4480a4d4a64d9e7940429b6200fd5cc80c02d958/results/erdos-819-quasi-sidon/sharp/REVIEW.md), the [postage stamp limit](https://github.com/1337isnot1337/solved-conjectures/blob/4480a4d4a64d9e7940429b6200fd5cc80c02d958/results/faust-tait-postage-limit/REVIEW.md) and [blocks in sumsets](https://github.com/1337isnot1337/solved-conjectures/blob/4480a4d4a64d9e7940429b6200fd5cc80c02d958/results/johnson-nearly-sidon-blocks/REVIEW.md). The [role construction](https://github.com/1337isnot1337/solved-conjectures/blob/4480a4d4a64d9e7940429b6200fd5cc80c02d958/results/cilleruelo-infinite-quasi-sidon/roles.md) belongs to the same collection. Sections 4–8 give the arithmetic construction needed for joint realization, including the proofs of the steps adapted from these sources.

The [supplement](supplement/weak-seeds.md) proves a weaker seed assertion without the joint realization theorem or its treatment of long lists. The two arguments share arithmetic steps, so the supplement provides only a partial check.

## Degree and diameter

The goal in Section 10 is the leading term for **cyclic groups at all large exact degrees**. The argument repairs missing fibres after enlarging the modulus. The coefficient rules out Lewis's tentative extrapolation of 3/8 to general circulants. His proved upper bound for a restricted construction remains intact.

The finite covering and line product have antecedents in Zhang and Ge. Barritz gives a composite-modulus variant for odd-order groups. Section 10 explains separately how the binary covering-code theorem of Kohlmeyer and Kruer combines with this approach. It repeats the needed calculation beyond the odd-order hypothesis and handles exact degree. We claim no separate priority for the abelian limit. The cyclic proof uses no coding theorem. Neither proof determines the minimum degree at every prescribed order.

The [verification statement](STATUS.md) describes the scope of review. Citations to recent manuscripts identify the versions used in the paper.
