# Independent certificate audit — 7 December 2026

## Result

The complete fixed certificate package was replayed from a clean extracted copy. All four stages passed, all 40 immutable-input SHA-256 hashes matched both before and after the replay, and both exact endpoints agree with the manuscript. No certificate data, proof program, or companion documentation needed to be changed. The originally uploaded archive remains unchanged.

| Stage | Fresh replay time | Result |
| --- | ---: | --- |
| Directed continuation foundation | 20.44 seconds | PASS |
| Final lower matrix | 68.57 seconds | PASS |
| Literal upper law | 7.22 seconds | PASS |
| Horizon-eight Gram certificate and attaining law | 1.02 seconds | PASS |

Total replay time, including integrity checks: 97.78 seconds. These are measured times in the audit environment, not performance guarantees.

The independently recovered exact endpoints are

$$
L=\frac{912556827841218424699207}{214748364800000000000000},\qquad
U=\frac{3446952965585928713032902685485222132331530382923662848}{810917279404520640591324440232748291968270126960304339}.
$$

The replay also directly checked the strict outward-rounded enclosure, the gap below 0.001260, the factor below 1.000297, and the inequality involving the exact horizon-eight optimum that supplies the quantitative truncation constant.

## What was checked

**Directed foundation.** The verifier reconstructs all suffix matrices for depths zero through seven from their trajectories and checks every rational Gram residual. It validates an aligned complete partition of all directed eighteen-move words, using reflection only to organize the certificate. Both same-half and opposite-half Gram residuals are checked. The minimum common margin is exactly 1966664419/2^53. The derived directed price agrees with the price consumed by the lower verifier. The fresh lower report records the hash of this fresh directed report; an old PASS file is not a premise of the combined run.

**Lower matrix.** The verifier validates the complete parent and child prefix partitions, all rational parameter scales, all 9,317 local blocks, and the nonnegative diagonal reserves. Of the local residuals, 8,394 use a positive-semidefinite block and 923 are already entrywise nonnegative. The full scan checks 173,594,344 distinct cross-parent child inequalities, representing 347,188,688 ordered off-diagonal entries. The minimum cross residual and the exact centering credit agree with the paper. The Gram factors, local residuals, cross residuals, and centering are checked from the numerical primitives, without an optimizer or a stored comparison matrix.

**Upper law.** The literal 25-byte records are decompressed and authenticated. Every mass is positive, and all 4,108,288 words are distinct, canonical, and prefix-free. A new trie is constructed with 23,728,930 nodes. At the root, the four oriented states partition every ordered word pair with every sign choice. Child expansion preserves a disjoint partition, because each word has one next prefix. A hit removes the corresponding rectangle before either terminal test. Every surviving terminal rectangle has two terminal words of equal length and physical separation two. The duration is computed by adding the survival mass at each nonterminal step; failure mass is added only at simultaneous failed stops. The traversal processes 139,784,903 surviving rectangles, and the recovered integer totals give the exact renewal quotient above. This establishes admissibility and evaluation, not optimality of the law.

**Horizon eight.** The standard-library checker reconstructs all four orientations for all 128 canonical eight-move paths, verifies all 16,384 Gram residual entries, and checks an attaining rational law and complementarity. The recovered finite optimum is 4419535/1094176.

## Arithmetic audit

The large Gram products are exact integer computations represented in ordinary IEEE binary64 arithmetic. This statement depends on correctly rounded binary64 products and additions; approximate matrix multiplication, reduced-precision accumulation, and arbitrary alternative BLAS arithmetic are outside the stated execution assumptions.

For any two integer rows, the sum of the absolute entrywise products is bounded by the product of their Euclidean norms. Checked integer squared-norm bounds below 2^53 therefore ensure that every integer product and partial sum is exactly representable, irrespective of summation order. The lower stage's maximum checked bound is 2638821235655516, below 2^53. Directed factors are split into base-2^12 limbs before multiplication and have still smaller verified bounds. Recombination is range-checked.

The lower C residuals use signed 128-bit integers with an absolute-term bound checked before the scan. The centering products use signed 20-bit limbs with an explicit signed-64-bit absolute accumulation bound, followed by arbitrary-precision integer reconstruction. The upper C code uses unsigned 128-bit masses and subtree sums with overflow rejection and four 64-bit limbs for exact 256-bit product accumulation, also with overflow rejection. Its carry propagation was independently tested against Python integers.

The combined verifier explicitly refuses Python optimization modes that would disable assertions. Both the directed proof and the lower matrix are checked in the same combined run. The input manifest includes the README, all proof programs, the numerical data, and the exact endpoint summary; generated output reports and compiled shared objects are excluded from mathematical inputs.

## Additional independent implementation checks

The separate `independent_checks.py` compares the actual C source with independently written Python integer or rational reference calculations. It passed:

- 2,288 unsigned-256-bit carry and overflow boundary/random cases.
- 168 small literal word laws, comprising 65 compatible laws accepted with identical exact duration/failure totals and 103 incompatible laws rejected. Accepted laws include masses requiring both 64-bit mass limbs.
- All 9,504 disjoint dyadic canonical-cell pairs at horizons two through seven, with the C lower comparison checked against explicit minimization over every pair of completions.
- 48,806 directed cell comparisons across complete small prefix partitions, including reflected comparisons.

These checks address implementation errors in the kernels; the complete numerical replay remains the certificate verification. They do not replace the manuscript's game comparisons or infinite-horizon proofs.

Run the independent checks after extraction with

```bash
python3 independent_checks.py --certificate-root /path/to/Rendezvous_Exact_Certificates
```

## Provenance and files

`complete_replay.json` and the four stage reports are fresh outputs. `full_replay.log` records the full combined run. `environment.json` records Python, NumPy, compiler, and BLAS information; the actual replay limits BLAS and OpenMP to two threads. `immutable_input_validation.json` records all 40 successful integrity checks. `independent_checks.json` gives the additional test counts. The uploaded certificate archive has SHA-256:

```
24c9a1d7b36acc64a1838e73ee15be9f3f93b964c1c1e6dac489a442e8cad8aa
```

Its size and already-compressed numerical contents make it suitable for a separate public data deposit. A brief XZ sampling check did not reveal a lossless repacking route that would reduce the complete proof to a normal small source upload. The upper literal law alone is 47,847,164 bytes. No public URL was invented and no numerical inputs were discarded to shrink the package.
