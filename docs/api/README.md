# Digi-PPPiP figure and manuscript interfaces

Use the [figure guide](../FIGURES.md) for the figure lifecycle and the
[pinned rendering guide](../RENDERING.md) for the locked checkout, build
order and deposited-edition boundary. This page locates the supported
checkout scripts, the files consumed by the reader and the corresponding
repository-internal Python functions.

## Module index

The [module index](index.md) lists the package entry and public Python
modules directly under `src/`. The generator reads filenames without
importing the modules. After adding, moving or removing a module, run
`python scripts/build_api_docs.py --write` from the checkout root.
Use `python scripts/build_api_docs.py --check` to check freshness
without writing files. Both commands use the Python standard library.

## Checkout entry points

| Script | Inputs and outputs |
| --- | --- |
| [`scripts/digippppip_figures.py`](../../scripts/digippppip_figures.py) | Runs `figures.main(project_root)` using the checkout containing the script. Produces PNGs, long descriptions, `output/figures/figure_registry.json`, `output/figures/figure_artifact_audit.json` and `output/data/digippppip_metrics.json`. |
| [`scripts/z_generate_manuscript_variables.py`](../../scripts/z_generate_manuscript_variables.py) | Requires the metrics JSON from the figure pass. Writes `output/data/manuscript_variables.json` and resolved manuscript sources under `output/manuscript/`, along with the records listed in `ManuscriptOutputPaths`. Prints the variables file path. |

A fresh registry row gives the Template reader the figure `label`, a
`filename` relative to `output/figures/` and `alt_text`. The row also
carries `long_description` and a checkout-relative
`long_description_path` for the companion Markdown file. For example,
`fig:evolution_timeline` uses `evolution_timeline.png`. Keep the retained
edition intact and use the sparse verification checkout in the rendering
guide for new outputs. [Registry writer](../../src/figures.py)

## Repository-internal Python contracts

- [`figure_catalog`](../../src/figure_catalog.py) defines the immutable
  `FigureSpec` and returns the ordered tuple from `figure_specs()`.
  `figure_spec_by_generator(generator)` and `figure_spec_by_filename(filename)`
  perform exact string lookups and raise `KeyError` on a miss.
- [`figure_artifact_audit`](../../src/figure_artifact_audit.py) exposes
  `audit_figure_artifacts(registry, figure_dir, manuscript_text)`. It
  returns a `FigureArtifactAudit`. The caller can serialize the figure
  count, score and named checks with `audit_to_dict`.
- [`manuscript_outputs`](../../src/manuscript_outputs.py) exposes
  `generate_manuscript_outputs(project_root)`. It returns paths in
  `ManuscriptOutputPaths` after generating manuscript variables, resolved
  sources and audit and provenance records. Its resolved-source writer
  replaces generated files in its destination. Keep authored inputs in
  `docs/manuscript/`.
