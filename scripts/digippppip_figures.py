"""Thin orchestrator for DigiPPPiP figure generation."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))


def main() -> int:
    """Generate figures for the given project root (defaults to this checkout)."""
    from figures import main as render_figures

    project_root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT
    render_figures(project_root)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
