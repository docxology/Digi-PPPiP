# Digi-PPPiP Testing

This document explains how the test suite is organized, what the coverage gate
guarantees, and how to run the non-render validation (no template checkout
required).

## What is tested

The Python suite includes unit tests for the source primitives and
[cross-artifact checks](../tests/test_integration_consistency.py) for
the figure registry, generated PNGs, manuscript figure references,
hydration tokens, citations, and script structure. Its test-double
guard scans test source for `from unittest.mock`, `import mock`,
`from mock`, and lines beginning with `patch(`. The test guidance calls for explicit seeds
where randomness is involved.

## Coverage gate

[`pyproject.toml`](../pyproject.toml) sets a 90% aggregate branch coverage
floor over `src/`. The file list omits `src/figures.py` from coverage.
Artifact integration checks still exercise the figure workflow. The
coverage report lists per-file results for diagnosis, and the configured
acceptance threshold applies to the aggregate.

The [pinned rendering guide](RENDERING.md) covers the separate Template
reader validation. The [web application guide](web-app.md) owns the
separate application checks.

## Running the gates

Prepare the disposable sparse checkout and locked Python environment
in the [rendering guide](RENDERING.md). Run its figure and hydration
steps before the native integration checks. Then, from that checkout:

```bash
uv run --locked --no-sync pytest tests --cov=src --cov-branch --cov-fail-under=90 --cov-report=term-missing --rootdir .
uv run --locked --no-sync ruff check src tests scripts
uv run --locked --no-sync mypy src tests scripts
```

## Interpreting a failure

- A **figure/registry/label** failure means generated artifacts or manuscript
  references are out of sync — regenerate figures, then check
  `output/figures/figure_artifact_audit.json` and `figure_registry.json`.
- For a **token/variable** failure, check whether
  `output/data/digippppip_metrics.json` exists, includes the required result
  keys, and supplies values for the requested tokens.
- A **citation** failure means a `@citekey` has no matching `references.bib`
  entry, or a source-verification record is incomplete.
- A **source-verification** failure means `source_verification_ledger.json` is
  stale relative to the bibliography — regenerate outputs.

## Guidance for adding tests

- Add one test file mirroring the module under test; keep it deterministic and
  mock-free.
- Cover error paths with `pytest.raises` and edge cases (empty inputs, negative
  values, boundary thresholds).
- If a test relies on randomness, pass an explicit seed.
- Keep the integration-consistency invariants intact — do not weaken the
  registry/label/citation closure checks.
