# SPDX-License-Identifier: Apache-2.0
# Adapted by Discovery Lab from its complete-additive-representations v1.0.0
# launcher to compare two isolated processes against fixed UTF-8 records.
"""Run the finite checks and compare their output with the included records."""

import sys
from difflib import unified_diff
from pathlib import Path
from subprocess import PIPE, run

if sys.version_info < (3, 10):
    raise SystemExit("Python 3.10 or later is required.")
if not __debug__:
    raise SystemExit("Run without -O or -OO. The checks use assertions.")

HERE = Path(__file__).resolve().parent


def replay(name):
    program = HERE / (name + ".py")
    reference = HERE / "expected" / (name + ".txt")
    expected = reference.read_text(encoding="utf-8")
    result = run(
        [sys.executable, "-I", "-B", "-X", "utf8", str(program)],
        stdout=PIPE,
        encoding="utf-8",
    )
    if result.returncode:
        raise SystemExit(f"{program.name} failed with exit status {result.returncode}.")
    if result.stdout != expected:
        difference = unified_diff(
            expected.splitlines(keepends=True),
            result.stdout.splitlines(keepends=True),
            fromfile="expected/" + reference.name,
            tofile=program.name + " output",
        )
        sys.stderr.writelines(difference)
        raise SystemExit(f"Output mismatch in {program.name}.")
    print(f"PASS {program.name} ({len(expected.splitlines())} lines matched)")


if __name__ == "__main__":
    replay("buffer")
    replay("degrees")
    print("All finite checks passed. The asymptotic results rely on the proofs.")
