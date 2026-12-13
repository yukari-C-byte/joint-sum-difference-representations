# Joint Limits of Sum and Difference Representations of Integer Sets

Discovery Lab · v1.0.0 · December 13, 2026 · [PDF](joint-sum-difference-representations.pdf)

## Build

Use all thirteen TeX files with [references.bib](references.bib) and [build.py](build.py). With Python 3.10 or later, pdfLaTeX and BibTeX on the search path, run from this directory

~~~sh
python -I -B -X utf8 build.py --check
~~~

The script expands repeated author names after BibTeX, checks the final passes for stability and compares the PDF with the distributed file. See [Reproduction](../REPRODUCE.md) for tool versions, optional logs and a separate output path.

## Source map

[Front matter and conclusions](main.tex) · [PDF text mappings](pdftext.tex) · [Lists and rooted arrays](statement.tex) · [Shared records](coupling.tex) · [Ordinary sums and attribution](comparison.tex)

[Crossed pairs](phase.tex) · [Planning](sampling.tex) · [Decoding](labels.tex) · [Carries](buffers.tex) · [Integer realization](integers.tex)

[Forced images](systems.tex) · [Energy and column bases](extra.tex) · [Circulants and the comparison with codes](circulants.tex)

All files needed to build the manuscript are here. The separate comparison for abelian groups uses the stated binary covering-code theorem. The proof for circulants uses the joint realization theorem in this paper. No external source tree or computational experiment is needed to compile or follow the proofs.
