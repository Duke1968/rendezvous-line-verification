# Symmetric rendezvous on the line

[Zenodo v4.0.1](https://doi.org/10.5281/zenodo.25870944) · [Tagged source](https://github.com/Duke1968/rendezvous-line-verification/tree/v4.0.1) · [Citation metadata](CITATION.cff)

## Archival edition v4.0.1

The [v4 guide](v4/README.md), driver, exact endpoints and checksums support the [four-author manuscript](https://arxiv.org/abs/2612.11977v4). Download the four numerical archives separately from the original [v4.0.0 release](https://github.com/Duke1968/rendezvous-line-verification/releases/tag/v4.0.0). All verification files retain their original contents.

## Version 3 numerical verification

**Near-Tight Bounds for Symmetric Rendezvous on the Line Refute the 4.25 Conjecture**

Steve Alpern, Donglei Du, Qiaoming Han and Pierre Leone

The new comparison gives **4.250419600003733045 < V < 4.250674441443631378**. The [verification guide](v3/README.md) explains what can be checked directly and which comparisons require prepared inputs. The [v3.0.0 release](https://github.com/Duke1968/rendezvous-line-verification/releases/tag/v3.0.0) includes the verification script, compact data, extended replay archive and exact rational endpoints.

## Earlier versions

The [v2.0.0 release](https://github.com/Duke1968/rendezvous-line-verification/releases/tag/v2.0.0) contains the [reference comparisons](v2/README.md) and a separate full-cover proof that V exceeds 4.25. The description below concerns the original release and its December 7 extension.

## Version 1 and the December 7 extension

Verification data and code accompanying **Structural Certificates and Bounds for Symmetric Rendezvous on the Line**, by **Steve Alpern, Donglei Du, and Pierre Leone**.

Two players start two units apart on a line, move at speed at most one, and use independent copies of the same randomized strategy without a shared orientation. The manuscript treats arbitrary private memory, waiting, and changes of direction. For the infimum expected meeting time, the certificates establish the numerical hypotheses giving

$$
4.24942708054008<R<4.25068382821627.
$$

The exact rational enclosure is L ≤ R ≤ U, where

```text
L = 912557516882821721979207 / 214748364800000000000000

U = 3446952965585928713032902685485222132331530382923662848 /
    810917279404520640591324440232748291968270126960304339
```

The gap is below 0.001257, and the exhibited strategy is within 0.0296% of optimal. These statements do not determine whether the optimum is 17/4.

## Residual extension and consistency result — 7 December 2026

The improved lower endpoint uses the unchanged v1.0.0 base data together with the [compact lower supplement](LOWER_EXTENSION.md). Its [ZIP](Rendezvous_Lower_Extension.zip), [checksum](LOWER_EXTENSION_SHA256SUMS), [connected exact replay](EXTENSION_REPLAY.json), and [mathematical report](CONSISTENCY_CONCLUSION.md) are available here.

Retaining and recentering a scaled nonnegative residual adds exactly 0.0000032086 to the safely rounded original lower bound, closing approximately 0.25466% of the preceding interval. The same supplement supplies an exact common 21-step private-word law with lower-comparison value 4.2499566265330152922… < 4.25. That establishes a limitation of restoring finite-word consistency with the archived hybrid weights and disclosed continuation prices fixed. It is not an upper bound on the rendezvous value and does not obstruct reoptimized weights or stronger tail comparisons.

The original base lower endpoint is 912556827841218424699207 / 214748364800000000000000. Its v1.0.0 archive and historical audit records remain unchanged. The supplement’s combined entry point replays all original certificates and all new checks; the completed run took 327.87 seconds on the audit machine. The supplement additionally requires SciPy for factor proposals, approximately 6 GiB memory, and 2 GiB temporary disk. All proof acceptance checks remain exact; no optimizer is required.

## Download and integrity

The complete data asset for release **v1.0.0** is **Rendezvous_Exact_Certificates.zip**. Download it from the release's **Assets** section, together with **SHA256SUMS**. The original archive is preserved unchanged:

| Property | Value |
| --- | --- |
| Size | 307,573,643 bytes; 307.574 MB; 293.325 MiB |
| SHA-256 | `24c9a1d7b36acc64a1838e73ee15be9f3f93b964c1c1e6dac489a442e8cad8aa` |
| Files in the archive | 46 |
| Immutable proof inputs checked by the replay | 40 |

In the directory containing the downloaded archive and checksum file:

```bash
sha256sum -c SHA256SUMS
```

On macOS, the equivalent command is `shasum -a 256 -c SHA256SUMS`.

## Reproduce the certificate verification

Requirements:

- Python 3.11 or later, with assertions enabled; omit `-O` and `-OO`.
- NumPy and threadpoolctl.
- A GCC/Clang-compatible C compiler named `cc`, with 128-bit integer support.
- A little-endian machine for the fixed upper-law binary format.
- Ordinary IEEE binary64 products and sums for the bounded integer Gram calculations; reduced-precision or approximate matrix multiplication is not supported.
- Approximately 3 GiB working memory. The four stages run sequentially with two BLAS threads. No optimizer is needed.

Extract the archive and run:

```bash
python3 -m zipfile -e Rendezvous_Exact_Certificates.zip .
cd Rendezvous_Exact_Certificates
python3 -m pip install numpy threadpoolctl
python3 VERIFY_ALL.py
```

The entry point authenticates every immutable input, reconstructs the numerical comparisons from trajectories and Gram factors, and writes `REPLAY_RESULT.json` and stage reports. It checks input hashes again after verification. Supplied historical PASS reports are not premises of the combined replay.

A fresh audit on 7 December 2026 passed all four stages in approximately 98 seconds on its test machine, using Python 3.12.16, NumPy 2.3.5, OpenBLAS 0.3.30, and GCC 14.2.0. Runtime and memory use vary by system.

## Contents and proof scope

| Directory or file | Purpose |
| --- | --- |
| `directed/` | An eighteen-move directed comparison and exact continuation-price certificate, including small suffix certificates |
| `lower/` | A complete partition into 9,317 parents and 18,634 children; exact local checks, all 173,594,344 distinct cross-parent child inequalities, and rational centering |
| `upper/` | A literal law on 4,108,288 positive, distinct, prefix-free words of lengths 17–50; direct trajectory, compatibility, and renewal-value verification |
| `horizon8/` | A standard-library checker for the exact truncated optimum 4419535/1094176 and a matching rational law |
| `exact_bounds.json` | Exact endpoints and numerical comparisons |
| `INPUT_SHA256.json` | Immutable input manifest |
| `VERIFY_ALL.py` | Combined replay entry point |

The code checks the finite numerical hypotheses. The manuscript supplies the mathematical arguments connecting these certificates to unrestricted strategies, renewal, and the infinite-horizon problem. The package verifies fixed certificates independently of the numerical optimization used to discover them.

## Audit records

The [fresh replay summary](verification/complete_replay.json) and the four [stage reports](verification/) record the independent replay. The [certificate audit](verification/CERTIFICATE_AUDIT.md) explains coverage and arithmetic assumptions. Additional direct reference checks are recorded in [independent_checks.json](verification/independent_checks.json); they supplement the full replay.

To repeat those additional checks with the portable checker in this repository:

```bash
python3 verification/independent_checks.py --certificate-root /path/to/Rendezvous_Exact_Certificates
```

The checker needs Python 3 and the same `cc` compiler, and writes its result next to itself. It does not modify the certificate data.

## Citation

Please cite the accompanying manuscript by Steve Alpern, Donglei Du, and Pierre Leone, **Structural Certificates and Bounds for Symmetric Rendezvous on the Line**, and identify both base certificate release **v1.0.0** and the fixed revision of the **7 December 2026 extension** when reproducing the improved bound. [CITATION.cff](CITATION.cff) provides bibliographic metadata for the certificate collection. An arXiv identifier and DOI are intentionally omitted until assigned.
