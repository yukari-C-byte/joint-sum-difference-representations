# Reproducing the manuscript and finite checks

Run the commands below from the directory containing [VERSION.json](VERSION.json). The scripts work offline with Python 3.10 or later and use only the standard library. The reference run used CPython 3.12.7 on Windows. The PDF build additionally needs TeX and a writable temporary directory.

## 1. Check the files

For a published release, compare the archive digest with a separately obtained copy of `SHA256SUMS-release.txt` before extracting the ZIP. The local manifest checks consistency and cannot authenticate its own origin.

~~~sh
python -I -B -X utf8 check_files.py --strict
~~~

This verifies [SHA256SUMS](SHA256SUMS) and the digests in the version record. The manifest excludes itself. Strict mode rejects extra files outside Git metadata. Keep local build products outside this directory.

## 2. Replay the finite examples

~~~sh
python -I -B -X utf8 verify.py
~~~

Expected terminal output

~~~text
PASS buffer.py (4 lines matched)
PASS degrees.py (11 lines matched)
All finite checks passed. The asymptotic results rely on the proofs.
~~~

The [two programs](checks/README.md) use fixed inputs and compare complete outputs with the supplied records, allowing for line endings. They test four sets of buffer parameters and ten small graphs. Do not disable assertions. A mismatch or a failed test gives a nonzero exit status. The PDF build is independent of these tests.

## 3. Typeset the paper

Install pdfLaTeX and BibTeX on the search path. The reference toolchain used TeX Live 2024, pdfTeX 1.40.26, LaTeX2e 2023-11-01 patch 1, amsart 2.20.6, BibTeX 0.99d and amsplain. Required packages include fontenc, Latin Modern, amssymb, booktabs and hyperref.

~~~sh
python -I -B -X utf8 paper/build.py --check
~~~

[The builder](paper/build.py) works in a temporary directory with shell escape disabled. It sets `SOURCE_DATE_EPOCH=1797120000`, `FORCE_SOURCE_DATE=1`, `TZ=UTC` and `LC_ALL=C`. It runs pdfLaTeX once, BibTeX once, expands repeated author bylines, then runs pdfLaTeX three times. Running BibTeX alone omits the byline expansion. The final logs must pass the warning checks. The last two passes must agree on the auxiliary file, bookmarks and PDF. The check compares the result byte for byte with the [distributed copy](paper/joint-sum-difference-representations.pdf).

Different TeX releases, fonts or formats may change the bytes. To inspect a build separately, choose fresh paths outside the repository, for example

~~~sh
python -I -B -X utf8 paper/build.py --output ../rebuilt.pdf --logs ../typesetting-logs
python -I -B -X utf8 check_files.py --strict
~~~

A matching PDF establishes reproducibility on that toolchain. The mathematical proofs and the [supplement](supplement/weak-seeds.md) are for readers to assess.

The build retains the fixed timestamp of the first edition for reproducibility. The revision date appears on the first page.
