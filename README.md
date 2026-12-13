# Joint Limits of Sum and Difference Representations of Integer Sets

**Discovery Lab · Research manuscript · v1.0.0 · December 13, 2026**

[Read the paper (PDF, 30 pages)](paper/joint-sum-difference-representations.pdf) · [Source](paper/README.md) · [Results and scope](STATUS.md) · [How to cite](CITATION.md)

Each pair of distinct integers contributes to two lists, one for its sum and one for its positive difference. What can we prescribe when both lists must come from the same set?

* **Joint limits.** Theorems 1.1 and 2.1 describe what one sees by sampling points or addresses. The two observations are linked by counting the same pairs. Each admissible law can be realized at every sufficiently large scale.
* **Linear images.** Theorem 9.1 classifies the integer maps from $2r$ inputs to $r$ outputs for which the data force an image of order $n^r$. One realization makes all the other fixed maps simultaneously sparse.
* **Circulants.** For undirected simple circulants of degree exactly $d$ and diameter exactly two, the maximum order is $(1/2+o(1))d^2$ as $d$ runs through all large integers (Theorem 10.1). The same leading term holds for abelian Cayley graphs. Section 10 also derives the abelian case from a theorem of Kohlmeyer and Kruer on binary covering codes and earlier line constructions. Our contribution here concerns cyclic groups.

The [supplement on weak seeds](supplement/weak-seeds.md) gives a direct argument for the input to the circulant construction. It shares arithmetic ingredients with the main proof. See [contributions and related work](CREDITS.md) for the overlap with earlier papers.

## Check a copy

With Python 3.10 or later, run these commands in the unpacked directory.

~~~sh
python -I -B -X utf8 check_files.py --strict
python -I -B -X utf8 verify.py
~~~

The first checks file integrity. The second replays [finite examples](checks/README.md). To rebuild the PDF with pdfLaTeX and BibTeX, see [Reproduction](REPRODUCE.md). The [edition notes](RELEASE.md) identify the files and their checksums.

**Verification status.** The mathematical proofs have undergone multiple rounds of internal AI-assisted review. Finite computational checks have been performed and reproduced within the project, but the proofs do not depend on these checks. The results have not yet been formally verified in Lean. Given the scope and technical complexity of the proofs, a complete formalization would require substantial additional work. We leave this as a possible direction for future work. The manuscript has not yet undergone human peer review.

Discovery Lab is an independent project for AI-driven research under human supervision. It is unaffiliated with OpenAI. This work is not an official OpenAI publication.

The manuscript, supplement, documentation and data are licensed under CC BY 4.0. Code and configuration are licensed under Apache-2.0. See [license terms and font notices](LICENSE.md).
