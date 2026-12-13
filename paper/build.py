"""Build the manuscript using pdfLaTeX and BibTeX. Requires no network or shell escape."""
from __future__ import annotations
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import argparse
import os
import re
import shutil
import subprocess

SOURCES = ("main.tex", "pdftext.tex", "statement.tex", "coupling.tex",
           "comparison.tex", "phase.tex", "sampling.tex", "labels.tex",
           "buffers.tex", "integers.tex", "extra.tex", "systems.tex",
           "circulants.tex", "references.bib")
HERE = Path(__file__).resolve().parent
ENV = dict(os.environ, SOURCE_DATE_EPOCH="1797120000", FORCE_SOURCE_DATE="1",
           TZ="UTC", LC_ALL="C")
TEX = ("pdflatex", "-no-shell-escape", "-halt-on-error", "-file-line-error",
       "-interaction=nonstopmode", "main.tex")
BIB = ("bibtex", "main")
BAD = re.compile(r"Warning:|Warning--|Overfull|Underfull|Missing character:|"
                 r"undefined (?:references|citations)|multiply defined|"
                 r"Rerun to get|^! |^.*?:\d+: .*Error:|^pdfTeX warning", re.M)

def run(argv, cwd):
    p = subprocess.run(argv, cwd=cwd, env=ENV, stdin=subprocess.DEVNULL,
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if p.returncode:
        raise RuntimeError(p.stdout.decode("utf-8", errors="replace")[-4000:])
    return p.stdout

# Preserve AMS sorting and typography while printing every byline.
# Refuse unexpected abbreviations after a change of bibliography.
def full_names(path):
    s = path.read_text("ascii")
    names = {
        "RulerTransfer": "{Anonymous}", "Ruler": "{Anonymous}",
        **dict.fromkeys(("Lab", "LabTwo", "Ordinary", "Deficits"), "{Discovery Lab}"),
        **dict.fromkeys(("DavisBlocks", "DavisSharp", "DavisHigh", "DavisRoles"),
                        "{Cinna Davis project}"),
        "Kravitz": "Noah~Kravitz", "Generalized": "Noah~Kravitz",
        "Nathanson": "Melvyn~B. Nathanson", "Haight": "Melvyn~B. Nathanson",
    }
    def expand(m):
        return m[1] + names[m[2]]
    s = re.sub(r"(\\bibitem\{([^}]+)\}\s*)\\bysame", expand, s)
    if r"\bysame" in s.split(r"\begin{thebibliography}")[1]:
        raise ValueError("Unexpected author abbreviation")
    path.write_text(s, "ascii", newline="\n")

def build(output: Path, logs: Path | None = None):
    output = output.resolve()
    if output.suffix.lower() != ".pdf":
        raise ValueError("--output must be a PDF")
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix="typeset-", dir=output.parent) as name:
        tmp = Path(name)
        for f in SOURCES:
            shutil.copyfile(HERE / f, tmp / f)
        record = []
        for i, cmd in enumerate((TEX, BIB, TEX, TEX, TEX), 1):
            run(cmd, tmp)
            if cmd == BIB:
                full_names(tmp / "main.bbl")
            record.append(f"{i}  OK  " + " ".join(cmd))
            if i == 4:
                previous = [(tmp / f).read_bytes() for f in ("main.aux", "main.out", "main.pdf")]
        if previous != [(tmp / f).read_bytes() for f in ("main.aux", "main.out", "main.pdf")]:
            raise RuntimeError("The last two passes disagree. Check references and pagination.")
        texlog, biblog = [(tmp / f).read_text("utf8", errors="replace")
                          for f in ("main.log", "main.blg")]
        issues = [s for s in (texlog + "\n" + biblog).splitlines() if BAD.search(s)]
        if issues:
            print("\n".join(issues))
            if logs:
                logs.mkdir(parents=True, exist_ok=True)
                for ext in ("log", "blg", "bbl", "aux", "out", "pdf"):
                    shutil.copyfile(tmp / ("main." + ext), logs / ("diagnostic." + ext))
            raise RuntimeError("Check final TeX and BibTeX logs.")
        record.extend(("Final .aux, .out and PDF stable across last two passes.",
                       "No warnings, missing glyphs, box errors or unresolved references.",
                       next(s for s in texlog.splitlines() if s.startswith("Output written")),
                       "PDF SHA-256 " + sha256((tmp / "main.pdf").read_bytes()).hexdigest()))
        if logs:
            logs.mkdir(parents=True, exist_ok=True)
            for ext in ("log", "blg", "bbl", "aux", "out"):
                shutil.copyfile(tmp / ("main." + ext), logs / ("main." + ext))
            (logs / "build.txt").write_text("\n".join(record) + "\n", "utf8", newline="\n")
        (tmp / "main.pdf").replace(output)
        print("\n".join(record))

if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    group = cli.add_mutually_exclusive_group(required=True)
    group.add_argument("--output", type=Path, help="Write a PDF to a separate path.")
    group.add_argument("--check", action="store_true", help="Rebuild in a temporary folder and compare the PDF bytes.")
    cli.add_argument("--logs", type=Path, help="Preserve final TeX, BibTeX and cross-reference files.")
    args = cli.parse_args()
    reference = HERE / "joint-sum-difference-representations.pdf"
    if args.check:
        with TemporaryDirectory(prefix="paper-") as name:
            result = Path(name) / "copy.pdf"
            build(result, args.logs)
            if reference.read_bytes() != result.read_bytes():
                raise SystemExit("PDF bytes differ. Compare the TeX installation with REPRODUCE.md.")
            print("The rebuilt PDF matches the distributed PDF byte for byte.")
    else:
        if args.output.resolve() == reference.resolve():
            cli.error("Use a separate output path, or use --check.")
        build(args.output, args.logs)
