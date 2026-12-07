# v1.0.0 — Exact rendezvous certificates

Complete verification data and code for **Structural Certificates and Bounds for Symmetric Rendezvous on the Line**, by **Steve Alpern, Donglei Du, and Pierre Leone**.

The original **Rendezvous_Exact_Certificates.zip** is preserved byte-for-byte: **307,573,643 bytes**, SHA-256

```text
24c9a1d7b36acc64a1838e73ee15be9f3f93b964c1c1e6dac489a442e8cad8aa
```

## Certified enclosure

For two players initially two units apart, with speed at most one and independent copies of one strategy without a shared orientation:

```text
4.24942387194008 < R < 4.25068382821627

L = 912556827841218424699207 / 214748364800000000000000
U = 3446952965585928713032902685485222132331530382923662848 /
    810917279404520640591324440232748291968270126960304339

L <= R <= U
```

All four stages of a fresh replay on 7 December 2026 passed: directed continuation, the final lower matrix, the complete literal upper law, and the horizon-eight Gram certificate with its attaining law. All 40 immutable input hashes matched before and after the run. The complete replay took approximately 98 seconds on the audit machine and required no optimizer.

## Reproduction

Download the certificate ZIP and SHA256SUMS from **Assets**, verify the checksum, extract the ZIP, and run:

```bash
cd Rendezvous_Exact_Certificates
python3 VERIFY_ALL.py
```

Requirements are Python 3.11+, NumPy, threadpoolctl, a GCC/Clang-compatible `cc` compiler with 128-bit integer support, a little-endian machine, ordinary binary64 BLAS arithmetic, and approximately 3 GiB working memory. Do not use Python `-O` or `-OO`. Full instructions and arithmetic assumptions are in the archive's README and the repository README.

The archive verifies the fixed finite certificates. The accompanying manuscript supplies the game comparisons and infinite-horizon proofs. No optimality claim is made for the exhibited upper law, and no equality with 17/4 is asserted.
