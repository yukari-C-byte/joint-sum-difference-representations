# Reading the results

[Manuscript](paper/joint-sum-difference-representations.pdf) · [Bibliography](paper/references.bib) · [Attribution](CREDITS.md)

## Which distributions can occur?

**Theorem 1.1, p. 1.** Take $\lfloor\sqrt n\rfloor$ points of $\{0,\ldots,n\}$ and sample distinct points uniformly without replacement. On every sampled pair record its two multiplicities among distinct pairs. The possible joint limits on fixed samples are exactly the exchangeable dissociated arrays of multiplicity pairs, with each coordinate a positive integer or infinity. Uniform limiting positions independent of the array can be arranged.

**Theorem 2.1, pp. 3–4.** Fold addresses modulo $n+1$ up to sign. At each folded address observe four sum lists and two positive-difference lists. Subject to the marginal and address rules, each operation has its own bound on the measure of visible pairs. At positive source mass, a prescribed sampled array must also satisfy the stated consistency and independence conditions and two counting identities for finite roots. These conditions suffice.

Without pointwise demands, any cardinalities with the specified scaling are allowed. The interval option imposes fixed lower demands at individual addresses, capped by capacity, and gives asymptotic size. It does not prescribe exact cardinality. The joint coverage in Section 2.4 comes from coupling the six lengths. A limiting proportion of one still permits holes.

## Which images must be large?

**Theorem 9.1, pp. 22–25.** For fixed feasible data and an integer $r\times 2r$ matrix, consider the image of all ordered inputs with repetitions. A positive lower limit after division by $n^r$ is forced exactly for matrices reducible by invertible rational row operations and a column permutation to the stated triangular form. Each diagonal pair represents a sum or difference with positive limiting image density. One realizing sequence makes every other fixed matrix have image $o(n^r)$ in its own dimension.

**Corollary 9.2 and Proposition 9.3, pp. 25–26.** For a nonzero source one can arrange divergent energy after division by $n$ even on subsets of any fixed positive relative size. Two sequences with identical limiting observations can differ in their joint image sizes and in the existence of large Sidon subsets. The first sequence in Proposition 9.3 is Sidon.

## From a near covering to a graph

**Theorem 10.1, pp. 26–29.** For undirected simple graphs, write $CC(d,2)$ and $AC(d,2)$ for maximum order at exact degree $d$ and exact diameter two in the cyclic and abelian Cayley classes respectively. Then

$$
\lim_{d\to\infty}\frac{CC(d,2)}{d^2}
=\lim_{d\to\infty}\frac{AC(d,2)}{d^2}=\frac12.
$$

The proof takes seeds of both parities from Section 2.4. It enlarges each fixed seed, repairs every missing fibre and completes the degree respecting inverse pairs and the possible involution. The lower limit runs over all degrees before the seed size tends to infinity. The construction chooses the group order. It gives no minimum degree for every prescribed order. The separate argument using binary codes concerns only the abelian limit.

The [supplement](supplement/weak-seeds.md) proves a sufficient seed assertion along two subsequences without using Theorem 2.1. It shares the four graphs, quadratic decoding, private planes and some carry tools with the paper. This overlap limits its use as an independent check. Neither the main theorem nor its proof depends on the supplement.

## Evidence

**Verification status.** The mathematical proofs have undergone multiple rounds of internal AI-assisted review. Finite computational checks have been performed and reproduced within the project, but the proofs do not depend on these checks. The results have not yet been formally verified in Lean. Given the scope and technical complexity of the proofs, a complete formalization would require substantial additional work. We leave this as a possible direction for future work. The manuscript has not yet undergone human peer review.

The [finite checks](checks/README.md) cover selected buffer identities and small graph constructions. They give no computational proof of seed existence, recovery or an asymptotic bound.
