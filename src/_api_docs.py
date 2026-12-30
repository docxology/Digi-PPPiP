"""Build the public module inventory without importing project modules."""

from pathlib import Path

_HEADER = """# API index — Digi-PPPiP

| Module | Location |
| --- | --- |
"""
_ENTRY_POINTS = """
## Entry points

| Command | Purpose |
| --- | --- |
| `uv run pytest -q` | Run the test suite in `tests/` |
| `docs/TESTING.md` | Standalone computation and report checks |
| `web-app/` | React/Vite + Socket.IO sharing demo (see `docs/web-app.md`) |
"""


def render_api_index(root: Path) -> str:
    """List the package entry and public top-level modules in filename order."""
    modules = sorted(
        path for path in (root / "src").glob("*.py")
        if path.is_file() and (path.name == "__init__.py" or not path.name.startswith("_"))
    )
    if not modules:
        raise ValueError("No public Python modules found in src/")
    rows = (f"| `{path.stem}` | `src/{path.name}` |\n" for path in modules)
    return _HEADER + "".join(rows) + _ENTRY_POINTS
