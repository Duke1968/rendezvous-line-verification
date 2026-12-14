"""Run the public line rendezvous comparisons. Use --help for modes and input files."""
import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import urllib.request
import zipfile
from fractions import Fraction
from pathlib import Path

BASE = "https://github.com/Duke1968/rendezvous-line-verification/releases/download"
FILES = {
    "reference": ("v2.0.0", "line-v2-verification.zip", 711500888,
                  "8579d785d9bd090c3d5b65985edc9718a8a2460cce078445ddcb08ace50d0e88"),
    "checks": ("v3.0.0", "line-v3-checks.zip", 3272130,
               "8d2cbece45b6852ac00ff41bcf0edac5acb3779cf2890784fc2ed22a9afb339c"),
    "replay": ("v3.0.0", "line-v3-replay.zip", 1903295866,
               "8f0337459ff6ee8c98866b29ac30224be44ed0855221f8a0f2561623bab79ebe"),
}


def validate(path, size, digest):
    if path.stat().st_size != size:
        raise ValueError(f"Incorrect size for {path}")
    with path.open("rb") as f:
        if hashlib.file_digest(f, "sha256").hexdigest() != digest:
            raise ValueError(f"Incorrect SHA-256 for {path}")


def prepare(key, folder, download, work):
    tag, name, size, digest = FILES[key]
    src = folder / name
    if not src.exists():
        url = f"{BASE}/{tag}/{name}"
        if not download:
            raise SystemExit(f"Missing {src}. Download {url} or specify --download.")
        print(f"Downloading {url}", flush=True)
        with tempfile.TemporaryDirectory(dir=folder) as cache:
            tmp = Path(cache) / name
            with urllib.request.urlopen(url, timeout=180) as resp, tmp.open("xb") as out:
                shutil.copyfileobj(resp, out, 1024 * 1024)
            validate(tmp, size, digest)
            os.link(tmp, src)  # Never overwrite an existing file.
    validate(src, size, digest)
    dest = work / key
    with zipfile.ZipFile(src) as z:
        z.extractall(dest)
    print(f"SHA-256 and extraction passed for {name}", flush=True)
    return dest


def run(root, script, *args):
    print(f"Running {script}", *args, flush=True)
    subprocess.run([sys.executable, "-B", script, *args], cwd=root, check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", default="all",
                        choices=["compact", "strict", "reference", "directed",
                                 "prices", "cover", "upper", "all"])
    parser.add_argument("--directory", type=Path, default=Path.cwd(),
                        help="directory containing the downloaded ZIP files (default: working directory)")
    parser.add_argument("--download", action="store_true",
                        help="fetch missing archives from the versioned GitHub releases")
    args = parser.parse_args()
    if not __debug__ or os.environ.get("PYTHONOPTIMIZE"):
        raise SystemExit("Enable assertions and unset PYTHONOPTIMIZE.")
    if sys.version_info < (3, 11):
        raise SystemExit("Use Python 3.12 as in the reference environment.")
    os.environ.pop("PYTHONPATH", None)
    os.environ.update(OPENBLAS_NUM_THREADS="1", VECLIB_MAXIMUM_THREADS="1",
                      OMP_NUM_THREADS="1", PYTHONDONTWRITEBYTECODE="1")
    folder = args.directory.resolve(strict=True)
    mode = args.mode
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp).resolve()

        def get(key):
            return prepare(key, folder, args.download, root)

        if mode == "compact":
            anc = get("checks") / "anc"
            run(anc, "check_lower.py")
            run(anc, "check_upper.py")
            print("PASS compact comparisons conditional on supplied prices and totals")
            return
        v2 = get("reference")
        if mode in ("strict", "reference", "all"):
            run(v2, "numerical/strict.py")
            if mode == "strict":
                print("PASS independent proof that V exceeds 17/4")
                return
            run(v2, "numerical/verify.py", "--receipt", "fresh.json")
            run(v2, "actions.py")
            if mode == "reference":
                print("PASS reference checks")
                return
        anc = get("checks") / "anc"
        data = get("replay")
        run(data, "replay.py", v2, anc, mode)
        if mode == "all":
            ledger = json.loads((data / "common_law_dec12/enclosure.json").read_text())
            prices = json.loads((anc / "prices.json").read_text())
            for field in ("lower", "upper", "width"):
                assert prices[field] == ledger[field]
            lo, hi, width = (Fraction(prices[k]) for k in ("lower", "upper", "width"))
            assert Fraction("4.250419600003733045") < lo < hi < Fraction("4.250674441443631378")
            assert hi-lo == width < Fraction("0.000254841439898332")
            print("PASS v3 from the documented comparison inputs")
            print("4.250419600003733045 < V < 4.250674441443631378")


if __name__ == "__main__":
    main()
