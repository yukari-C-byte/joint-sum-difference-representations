# Reading the results

[Manuscript](paper/joint-sum-difference-representations.pdf) · [Bibliography](paper/references.bib) · [Attribution](CREDITS.md)

## Which distributions can occur?

**Theorem 1.1.** Take $\lfloor\sqrt n\rfloor$ points of $\{0,\ldots,n\}$ and sample distinct points uniformly without replacement. On every sampled pair record its two multiplicities among pairs of distinct points. The possible joint limits on fixed samples are exactly the exchangeable dissociated arrays of multiplicity pairs, with each coordinate a positive integer or infinity. Uniform limiting positions independent of the array can be arranged.

**Theorem 2.1.** Fold addresses modulo $n+1$ up to sign. At each folded address observe four sum lists and two positive-difference lists. Subject to the marginal and address rules, each operation has its own bound on the measure of visible pairs. At positive source mass, a prescribed sampled array must also satisfy the stated consistency and independence conditions and two counting identities for finite roots. These conditions suffice.

Without pointwise demands, any cardinalities with the specified scaling are allowed. The interval option imposes fixed lower demands at individual addresses, capped by capacity, and gives asymptotic size. It does not prescribe exact cardinality. The joint coverage in Section 2.4 comes from coupling the six lengths. A limiting proportion of one still permits holes.

## Which images must be large?

**Theorem 9.1.** For fixed feasible data and an integer $r\times 2r$ matrix, consider the image of all ordered inputs with repetitions. A positive lower limit after division by $n^r$ is forced exactly for matrices reducible by invertible rational row operations and a column permutation to the stated triangular form. Each diagonal pair represents a sum or difference with positive limiting image density. One realizing sequence makes every other fixed matrix have image $o(n^r)$ in its own dimension.

**Corollary 9.2 and Proposition 9.3.** For a nonzero source one can arrange divergent energy after division by $n$ even on subsets of any fixed positive relative size. Two sequences with identical limiting observations can differ in their joint image sizes and in the existence of large Sidon subsets. The first sequence in Proposition 9.3 is Sidon.

## From a near covering to a graph

**Theorem 10.1.** For undirected simple graphs, write $CC(d,2)$ and $AC(d,2)$ for maximum order at exact degree $d$ and exact diameter two in the cyclic and abelian Cayley classes respectively. Then

$$
\lim_{d\to\infty}\frac{CC(d,2)}{d^2}
=\lim_{d\to\infty}\frac{AC(d,2)}{d^2}=\frac12.
$$

The proof takes seeds of both parities from Section 2.4. It enlarges each fixed seed, repairs every missing fibre and completes the degree respecting inverse pairs and the possible involution. The lower limit runs over all degrees before the seed size tends to infinity. The construction chooses the group order. It gives no minimum degree for every prescribed order. The separate argument using binary codes concerns only the abelian limit.

The [supplement](supplement/weak-seeds.md) proves a sufficient seed assertion along two subsequences without using Theorem 2.1. It shares the four graphs, quadratic decoding, private planes and some carry tools with the paper. This overlap limits its use as an independent check. Neither the main theorem nor its proof depends on the supplement.

## Evidence

The proofs underwent internal AI-assisted review. The results have not been formally verified in Lean, and the manuscript has not undergone formal human peer review.

The project reproduced [finite checks](checks/README.md) for four sets of buffer parameters in Lemma 7.1 and ten small graph constructions in Section 10. The proofs do not rely on these computations. The checks do not establish the asymptotic seed assertion, the joint realization theorem, the coding theorem or either graph limit.
