# Verification — Digi-PPPiP

Run from a clean checkout:

```bash
uv sync --locked
uv run pytest -q
```

The repository's own `docs/TESTING.md` records the standalone check matrix; the `tests/` suite covers metrics, active inference, hyperscanning, narrative/event modeling, figures/artifacts, claim ledger, provenance, and manuscript variables. The docxology public-repository standard checks that the docs tree, manuscript config/bibliography/record sections, API docs, metadata/versioning, and CI declarations exist and are consistent. Publication rendering uses the pinned `docxology/template` sidecar workflow described in `docs/RENDERING.md`.
