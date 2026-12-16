# Finite checks for *Joint Limits of Sum and Difference Representations of Integer Sets*

The two programs check examples retained from version 1.0.0. The proofs in the paper stand independently of the calculations.

## Run both checks

Use Python 3.10 or later with the standard library and assertions enabled. From the repository root, run

```sh
python -I -B -X utf8 checks/run.py
```

From any other directory, give the path to [run.py](run.py). It resolves the programs and reference files relative to itself, works offline and writes no files. It compares the full UTF-8 output of each program with the corresponding record in `expected/`, normalizing line endings only. A successful run reports two passes and a summary. A failed assertion, missing reference or output mismatch gives a nonzero exit status. Run either program directly to see the numerical output.

## Centred buffers

[buffer.py](buffer.py) checks identities in [Lemma 7.1](../paper/buffers.tex). Each row of the [four-line record](expected/buffer.txt) gives the modulus parameter `r`, denominator `L` and slopes `u, v`. The program checks symmetry, enumerates all pairs of unextended digits and solves every request with the extended progressions. Symmetry permits using two plus signs. There are 271,588 targets across the four cases and 814,764 requests including the three incoming carries.

| Field | Meaning for one pair of slopes |
| --- | --- |
| `targets` | Number of residues modulo `r²` |
| `extended OK` | Successful constructions after extension, counting input carries −1, 0 and 1 separately |
| `missing` | Targets with no unextended representation for input carry zero |
| `unique and stable` | Targets with a unique unextended solution for each input carry and the same outgoing carry for all three, required to be zero when `u = 0` |
| `certified subset` | Targets within that count for which the predicted digit shifts also pass the explicit boundary and equality tests |

Only the first two cases use `r ≡ 1 (mod 2L²)`. The last two use smaller moduli satisfying the divisibilities needed by the formulas. These are separate tests of slope pairs. They give no estimate for a common set of good targets as the parameters grow.

## Exact degrees and diameter

[degrees.py](degrees.py) checks six circulants from the construction in [Theorem 10.1](../paper/circulants.tex) and four noncyclic examples from the binary comparison in the same section. In the [eleven-line record](expected/degrees.txt), `CC` and `AC` identify the two families. The rows give orders of constructed graphs without asserting maximality.

- The cyclic rows use a set of `k` residues modulo `m`, with `h` residues missed by signed pairs of distinct indices. Examples include `h = 0`, positive `h` and noncoprime `m, q`. The order is `n = m q²`.
- The binary rows list three-bit columns as integers, with addition by XOR. Each column list includes two zeros and one list repeats a nonzero column. The order is `n = 8u²`. Here `u = 7` makes the slope differences invertible. These cases test only the local construction, outside the progression used to reach all large degrees.

In both families `initial` counts generators before completion. `involution_added` records whether an unused nonzero involution was added. Inverse pairs fill the remaining deficit to degree `d`. The program checks symmetry, exclusion of zero and two-step coverage before and after completion. Since `n > d + 1`, the final diameter is exactly two. These tests do not establish asymptotic seed existence, the coding theorem or either graph limit.

## Sources and licenses

Codex wrote the programs for Discovery Lab under human supervision. The inputs are fixed in the source. The reference data are outputs recorded from the original calculations and reproduced with these programs. The launcher adapts the output comparison used in Discovery Lab’s [earlier collection](https://github.com/yukari-C-byte/complete-additive-representations/releases/tag/v1.0.0) for two isolated subprocesses. No external data or code tables are required. See the [license terms](../LICENSE.md) for Apache-2.0 (Python code) and CC BY 4.0 (documentation and reference data).
