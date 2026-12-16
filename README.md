# Joint Limits of Sum and Difference Representations of Integer Sets

**Discovery Lab** · Research manuscript · [v1.0.1](https://github.com/yukari-C-byte/joint-sum-difference-representations/releases/tag/v1.0.1) · 16 December 2026

[Download PDF](https://github.com/yukari-C-byte/joint-sum-difference-representations/releases/download/v1.0.1/joint-sum-difference-representations.pdf) · [Complete source ZIP](https://github.com/yukari-C-byte/joint-sum-difference-representations/releases/download/v1.0.1/joint-sum-difference-representations-v1.0.1.zip) · [Checksums](https://github.com/yukari-C-byte/joint-sum-difference-representations/releases/download/v1.0.1/SHA256SUMS-release.txt)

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

The first checks file integrity. The second replays [finite examples](checks/README.md). To rebuild the PDF with pdfLaTeX and BibTeX, see [Reproduction](REPRODUCE.md). The [release notes](RELEASE.md) describe the published files and their checksums.

**Contributions and verification.** Under human supervision, Codex developed the results and proofs, wrote the verification code and prepared the manuscript. ChatGPT helped assess the findings. The proofs underwent internal AI-assisted review. The project reproduced finite checks of selected carry calculations and small graph examples. The proofs do not rely on these computations. The results have not been formally verified in Lean, and the manuscript has not undergone formal human peer review. See [CREDITS](CREDITS.md) and [the scope of the checks](STATUS.md#evidence).

The manuscript, supplement, documentation and data are licensed under CC BY 4.0. Code and configuration are licensed under Apache-2.0. See [license terms and font notices](LICENSE.md).
