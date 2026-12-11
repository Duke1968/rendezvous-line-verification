# The exact value of the symmetric rendezvous on the line

Steve Alpern, Donglei Du, Qiaoming Han and Pierre Leone · 11 December 2026

This directory contains the manuscript prepared to replace [arXiv:2612.11977v1](https://arxiv.org/abs/2612.11977v1). The tag v2.0.0 identifies this repository release.

| File | Bytes | Purpose |
| --- | ---: | --- |
| [Manuscript](line-v2.pdf) | 636,137 | 38-page paper with proofs and the verification procedure |
| [arXiv source](arxiv-v2-source.zip) | 63,425 | TeX, bibliography and a pointer to the numerical proofs |
| [Complete verification archive](https://github.com/Duke1968/rendezvous-line-verification/releases/download/v2.0.0/line-v2-verification.zip) | 711,500,888 | All finite proof inputs, programs, reference results and checksums |
| [SHA-256 checksums](SHA256SUMS.txt) | 255 | Digests of the three files above |

The analytic results give the exact value as an absolutely convergent series, a computable error bound, attainment, and restrictions on optimal strategies. The numerical proof establishes

\[
4.25036732365233017 < V < 4.25067450950054270.
\]

In particular the value exceeds 17/4. Appendix B gives a second computer-assisted proof of this strict inequality.

## Reproduction

Extract the arXiv source into its own directory. Compile `main.tex` with pdfLaTeX until references stabilize. The processed bibliography is included. No external data are required to compile the paper.

Download the named verification ZIP from [the release](https://github.com/Duke1968/rendezvous-line-verification/releases/tag/v2.0.0). GitHub's automatic source snapshots omit large release assets. Check the archive digest against the paper or the checksum file. Extract it separately and follow its README. With the required environment and assertions enabled, run

~~~sh
python3 -B numerical/strict.py
python3 -B numerical/verify.py --receipt fresh.json
python3 -B actions.py
~~~

The three checks cover the independent strict inequality, the sharper enclosure and finite cutoff, and the opening decisions. Each must report `PASS`. The [original verification release](https://github.com/Duke1968/rendezvous-line-verification/releases/tag/v1.0.0) remains available.
