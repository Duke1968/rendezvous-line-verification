# Near-Tight Bounds for Symmetric Rendezvous on the Line Refute the 4.25 Conjecture

Steve Alpern, Donglei Du, Qiaoming Han and Pierre Leone

**Numerical companion v4.0.0** · [Release assets](https://github.com/Duke1968/rendezvous-line-verification/releases/tag/v4.0.0) · [Exact rational bounds](endpoints.json) · [Checksums](SHA256SUMS.txt)

Two players start two units apart, move at speed at most one and independently use the same private law without a shared orientation. The unrestricted value satisfies

$$4.250666578000050321 \le V \le 4.250668911110043857.$$

The rational width is less than 0.000002333109993536. The lower bound applies to the mean capped at any integer horizon of at least 138. The upper bound comes from a feasible private strategy with relative excess below 0.000055%.

## Verification

Download [verify_v4.py](https://github.com/Duke1968/rendezvous-line-verification/releases/download/v4.0.0/verify_v4.py) into a clean directory. Leave Python and C++ assertions enabled. Use the first command for a full numerical check.

| Command | Scope |
| --- | --- |
| `python3 -B verify_v4.py --download` | Complete verification of both endpoints and the eight-move support using the four archives below. |
| `python3 -B verify_v4.py --download --mode upper` | Only the private strategy, including the live-pair traversal and renewal calculation. |
| `python3 -B verify_v4.py --mode compact` | Arithmetic of the rounded interval, assuming the two rational endpoints. No downloads. |

Without `--download`, place the required archives in the working directory. The driver checks sizes and SHA-256 digests, stops on a mismatch and works in a temporary directory. The full run finishes with `PASS full`. The generated GitHub source snapshots omit the four data archives.

### Files

- [line-v4-aux.zip](https://github.com/Duke1968/rendezvous-line-verification/releases/download/v4.0.0/line-v4-aux.zip) (1,224,690,983 bytes) contains the second family and the factors used to derive nonnegative residual charges.
- [line-v4-checks.zip](https://github.com/Duke1968/rendezvous-line-verification/releases/download/v4.0.0/line-v4-checks.zip) (148,999,319 bytes) contains all Python and C++ source, a file guide, the strategy, stationary and opening comparisons, separating planes and the conditional replacement proof.
- [line-v4-main.zip](https://github.com/Duke1968/rendezvous-line-verification/releases/download/v4.0.0/line-v4-main.zip) (1,136,192,590 bytes) contains the final 529-node comparison and the 96 terminal tests.
- [line-v4-pre.zip](https://github.com/Duke1968/rendezvous-line-verification/releases/download/v4.0.0/line-v4-pre.zip) (1,239,364,170 bytes) contains the first family of auxiliary comparisons on the 747 eligible words.

The combined download is about 3.75 GB. Reserve 5 GB of disk space, an executable temporary directory and a 64-bit little-endian Unix system with hard links and symbolic links. Use Python 3.11 or newer with NumPy and a C++17 compiler supporting signed 128-bit integers. The tested configuration uses Python 3.12.16, NumPy 2.3.5 and Apple Clang. The default compiler command is `c++`. Set `CXX` to the compiler path if needed.

### Scope

The full replay recomputes placement costs, the finite-clock comparison and the exclusions from all 256 canonical nine-bit openings. It verifies all local transfers and checks the upper strategy on 7,922,727 live state pairs. The stored arrays are proposed witnesses. The driver verifies integer inequalities and rational arithmetic without rerunning the optimization. No historical release, private checkout, commercial solver or assumed optimal support is required. The analytic reduction and the mathematical implications of the checks are in the manuscript.
