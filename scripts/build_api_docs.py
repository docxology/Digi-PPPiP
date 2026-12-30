#!/usr/bin/env python3
"""Regenerate or check the public module index in docs/api/."""

import argparse
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from _api_docs import render_api_index  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true", help="Report missing or stale documentation.")
    mode.add_argument("--write", action="store_true", help="Regenerate the module index.")
    args = parser.parse_args()
    index = args.root / "docs/api/index.md"
    try:
        expected = render_api_index(args.root).encode("utf-8")
        if args.check:
            if not index.is_file() or index.read_bytes() != expected:
                print("Missing or stale docs/api/index.md. Run scripts/build_api_docs.py --write.", file=sys.stderr)
                return 1
        else:
            index.parent.mkdir(parents=True, exist_ok=True)
            index.write_bytes(expected)
    except (OSError, ValueError) as error:
        print(f"API index failed: {error}", file=sys.stderr)
        return 1
    print("docs/api/index.md is current")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
