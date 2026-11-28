"""Copy the entry line to the grader output directory.

Reads entry.txt from beside this file and writes it, byte for byte, to
$MAKEFUN_OUTPUT_DIR/entry.txt. Standard library only.
"""

import hashlib
import os
import sys
from pathlib import Path


def _read_entry():
    here = Path(__file__).resolve().parent
    data = (here / "entry.txt").read_bytes()
    return data.decode("utf-8")


def _validate(text):
    if not 1 <= len(text) <= 200:
        raise SystemExit(f"entry must be 1-200 characters, got {len(text)}")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    return text


def _write_output(text):
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_bytes(text.encode("utf-8"))
    return out_path


def _verify(out_path, text):
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    written = out_path.read_bytes()
    if hashlib.sha256(written).hexdigest() != digest:
        raise SystemExit("output does not match entry.txt")
    return digest


def main():
    text = _validate(_read_entry())
    out_path = _write_output(text)
    digest = _verify(out_path, text)
    print(f"wrote {out_path} ({len(text)} characters, sha256 {digest})")


if __name__ == "__main__":
    main()
