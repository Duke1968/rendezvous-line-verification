# Near-Tight Bounds for Symmetric Rendezvous on the Line Refute the 4.25 Conjecture

Steve Alpern, Donglei Du, Qiaoming Han and Pierre Leone

**Numerical companion v3.0.0** · [Release assets](https://github.com/Duke1968/rendezvous-line-verification/releases/tag/v3.0.0) · [Exact rational bounds](endpoints.json) · [Checksums](SHA256SUMS.txt)

For two players at distance two, speed at most one, independent copies of one private law and no common orientation, the new comparison gives

$$4.250419600003733045 < V < 4.250674441443631378.$$

The width before outward decimal rounding is below 0.000254841439898332. The certified strategy has relative excess below 0.006%. For every integer horizon of at least 985 the mean truncated time exceeds 4.25 for every admissible law. This is a sufficient horizon.

## Run the checks

Download [verify_v3.py](https://github.com/Duke1968/rendezvous-line-verification/releases/download/v3.0.0/verify_v3.py) into a clean directory. The driver checks the size and SHA-256 digest of each input before extracting it to a new temporary directory. Use one of these commands with assertions enabled.

| Command | Scope |
| --- | --- |
| `python3 -B verify_v3.py --download --mode compact` | Checks the final arithmetic, support cover and changes of private programs from the supplied prices and totals. Only the 3.27 MB archive and the Python standard library are needed. |
| `python3 -B verify_v3.py --download --mode strict` | Reproduces the independent Appendix B proof of the strict inequality using only the v2 data. |
| `python3 -B verify_v3.py --download` | Runs the reference checks and all four additional comparisons from the supplied inputs. |

Omit `--download` when the named ZIPs are already in the working directory. The program leaves existing files in place and stops on a mismatch. GitHub's automatic source snapshots omit the numerical inputs.

### Downloads

- [line-v3-checks.zip](https://github.com/Duke1968/rendezvous-line-verification/releases/download/v3.0.0/line-v3-checks.zip) contains the complete ancillary directory, including directed factors, the two compact checkers, and data definitions.
- [line-v3-replay.zip](https://github.com/Duke1968/rendezvous-line-verification/releases/download/v3.0.0/line-v3-replay.zip) contains the comparison programs and larger inputs.
- [line-v2-verification.zip](https://github.com/Duke1968/rendezvous-line-verification/releases/download/v2.0.0/line-v2-verification.zip) provides the original checks and common reference inputs. Use this exact version.

The combined download is about 2.62 GB. The reference and extended replays require several additional GiB of temporary storage and memory, an executable temporary directory, symlink support and a little-endian 64-bit Unix environment. The tested configuration uses Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, threadpoolctl 3.6.0, ordinary binary64 BLAS, C11 and C++17 with GCC or Clang extensions for 128-bit integers and population counts. The compiler commands are cc and c++. On macOS install the developer command-line tools. Keep Python and compiler assertions enabled.

## What the checks establish

The **strict** check gives a lower bound above 4.25000411723508. It uses the full cover of canonical 21-move words and requires neither the later support exclusions nor the upper strategy.

The additional modes are **directed**, **prices**, **cover** and **upper**. The first checks the stronger directed price. The next two replay five sets of refinements and apply the individual inequalities to all 31 terminal regions. The limiting row is 4831, at history 2164 and depth nine. The upper check reconstructs marked opponent data and the changes to 87,347 selected private prefixes. The README in the replay ZIP gives the detailed correspondence.

The compact checks assume individual prices and stopped-opponent totals. The extended replay starts with prepared matrices, earlier price inequalities and program inputs. It does not independently derive every inherited inequality from the rules of the game. Matching file digests verifies integrity. The conclusions concern bounds on the value. They do not identify a closed form or unique optimal strategy.

Use the [versioned numerical release](https://github.com/Duke1968/rendezvous-line-verification/releases/tag/v3.0.0) when identifying these files. This release describes the verification data for the proposed third manuscript version and makes no claim about arXiv submission status.
