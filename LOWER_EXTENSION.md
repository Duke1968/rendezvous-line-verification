# Lower certificate extension and continuation-consistency ceiling

This supplement accompanies **Structural Certificates and Bounds for Symmetric Rendezvous on the Line**, by Steve Alpern, Donglei Du, and Pierre Leone. It uses the unchanged numerical inputs from the public **v1.0.0** certificate archive:

https://github.com/Duke1968/rendezvous-line-verification/releases/tag/v1.0.0

Two separate statements are certified:

1. A globally valid lower-bound increment of **0.0000032086**, obtained by retaining a scaled part of the original nonnegative residual and recentering the resulting positive-definite comparison.
2. A fully consistent 21-step private-word distribution with comparison value **4.2499566265330152922… < 4.25**, when the archived hybrid weights and continuation prices are fixed. This is a ceiling on that lower-comparison program, not an upper bound on the rendezvous value.

The improved enclosure is

\[
4.24942708054008<R<4.25068382821627.
\]

The exact new lower endpoint is

\[
\frac{912557516882821721979207}{214748364800000000000000}
=4.249427080540087642051312141120433807373046875.
\]

The increment closes approximately **0.25466%** of the preceding interval. It does not settle whether the rendezvous value equals 17/4. The separate joint-star increment developed during the investigation is not added to this increment: those two certificates use the same Gram energy.

## Replay

Extract the original `Rendezvous_Exact_Certificates.zip` and this supplement. From the supplement directory run:

```sh
python3 VERIFY_EXTENSION.py \
  --certificate-root /absolute/path/to/Rendezvous_Exact_Certificates \
  --work-directory /absolute/path/to/rendezvous-extension-replay
```

The complete entry point performs the original four-stage replay itself. It does not trust supplied historical PASS records. It then reconstructs all **173,594,344** child-pair residuals, checks the new dense matrix, verifies the small exact moment witness, evaluates the coherent-comparison witness, and connects these outputs to the revised endpoint. All 40 original immutable input hashes and all supplement input hashes are checked before and after the run.

Requirements are Python 3.11 or later, NumPy, SciPy, threadpoolctl, and a C compiler named `cc` supporting `__int128`. Assertions must be enabled. Use ordinary IEEE binary64 products and sums, as required by the original archive. Allocate about **6 GiB working memory** and **2 GiB temporary disk space** for the sequential replay; actual use and runtime depend on the numerical libraries and machine. No optimizer is required.

SciPy Cholesky proposes a factor only. The factor is quantized to a dyadic matrix, and its residual against the rational target is checked exactly for diagonal dominance. A different floating-point proposal is accepted only if it passes the same exact tests. No numerical eigensolver tolerance is used as a proof. The large proposed factor and reconstructed cost matrix are generated during replay and are not additional data that must be downloaded.

The final result is `EXTENSION_REPLAY.json` in the specified work directory. Detailed logs and exact stage reports are written beside it. The original immutable numerical inputs remain unchanged; its original entry point regenerates its own output reports.

## Files

| Location | Purpose |
| --- | --- |
| `VERIFY_EXTENSION.py` | Complete connected replay, including the original certificate foundation |
| `scripts/build_parent_residual.py` | Exact downward-rounded parent residual construction |
| `scripts/certify_clipped_residual_psd.py` | Exact dense positive-definiteness and ridge verification |
| `scripts/verify_scaled_residual_moments.py` | Exact completed-square improvement from fixed small witnesses |
| `scripts/exact_metric_utils.py` | Bounded integer matrix products and rational residual identities |
| `scripts/verify_retained_self_coherent_ceiling.py` | Exact fully consistent prefix witness and fixed-comparison ceiling |
| `witnesses/` | Two dyadic lower-bound witnesses and one rational coherent prefix law |
| `proofs/` | Mathematical derivations, hypotheses, and limitations |
| `reports/` | Recorded audit outputs; these are evidence, not premises of the replay |
| `original_inputs_sha256.json` | The unchanged original 40-input manifest |
| `INPUT_SHA256.json` | Supplement input manifest |

## Scope of the consistency result

The witness uses one common law on full canonical 21-step words. Its conditional continuation inside a fine cell is therefore identical against every opponent cell. It preserves the archived fine and coarse self-cell lower prices through the archived convex combination. At this witness the exact coherent value is

\[
\frac{37910735314717799402951217622783589941948520661727140132821}
{8920264051175557162767940971598601425571020800000000000000}.
\]

This proves that restoring cross-cell continuation consistency alone cannot make this **fixed** comparison certify 17/4. It does not obstruct reoptimizing the hybrid weights: at the same witness, their per-law maximum is **4.25036179323803445…**, above 17/4. Stronger continuation prices, changed mixing, or additional information can therefore evade the established ceiling. Neither the lower-comparison global minimum nor the unrestricted rendezvous optimum is claimed to be determined.
