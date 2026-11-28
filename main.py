#!/usr/bin/env python3
"""news-image-20261128 entry point.

Copies the pre-rendered 28 Nov 2026 news image bundled in this
repository (entry.png) to /output/entry.png. The copy is checked
against the hash recorded at build time, so a tampered bundle is
refused instead of submitted. Standard library only: no network,
no randomness, no clock reads, same bytes on every run.
"""
import hashlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BUNDLED = HERE / "entry.png"
DEST = Path("/output/entry.png")
# Hash of the baked-in entry.png, verified at build time (28 Nov 2026).
EXPECTED_SHA256 = "47d30ea1f4a0a02fe0f01c83f5154c687db35efbdbbb89b5ec7c95fdd168d204"


def sha256_of(path):
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    if not BUNDLED.is_file():
        print(f"error: bundled image not found at {BUNDLED}", file=sys.stderr)
        return 1
    data = BUNDLED.read_bytes()
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        print("error: bundled image hash mismatch", file=sys.stderr)
        return 1
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_bytes(data)
    if DEST.stat().st_size != len(data):
        print("error: written copy size mismatch", file=sys.stderr)
        return 1
    if sha256_of(DEST) != EXPECTED_SHA256:
        print("error: written copy hash mismatch", file=sys.stderr)
        return 1
    print(f"entry.png -> {DEST} ({DEST.stat().st_size} bytes)")
    print(f"sha256: {EXPECTED_SHA256}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
