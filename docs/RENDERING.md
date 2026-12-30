# Render the Digi-PPPiP manuscript

The regenerated title page identifies the development draft. The canonical source is under [docs/manuscript](manuscript/README.md). The deposited PDF and tracked `output/` are retained records. Use a fresh sparse checkout that omits `output/` before regenerating the synthetic figures, metrics, and hydrated sections. The four tracked interface screenshots are used as figure inputs.

```sh
git clone --depth 1 --filter=blob:none --sparse https://github.com/docxology/Digi-PPPiP.git
cd Digi-PPPiP
git sparse-checkout set --no-cone '/*' '!/output/'
uv sync --locked --python 3.11
uv run --locked --no-sync python scripts/digippppip_figures.py
uv run --locked --no-sync python scripts/z_generate_manuscript_variables.py
```

The figure script uses deterministic conceptual cases and the supplied demo images. The hydrator reads the generated metrics and writes resolved sources in `output/manuscript/`. Missing metrics fail the hydration. The scripts use local files and do not recruit study participants or obtain measurement data.

The [authored sections](manuscript/) and [bibliography](manuscript/references.bib)
provide local links for reading the paper alongside the retained edition.
Freshly hydrated sections use `../figures/` and `../manuscript/references.bib`.
The same paths resolve from the combined Markdown in `output/web/`. Copy
`figures/`, `manuscript/` and `web/` together to keep local links intact.

The fresh `output/figures/figure_registry.json` includes a `filename` relative
to `output/figures/` and alternative text for each figure. For example,
`fig:evolution_timeline` uses `evolution_timeline.png`. The retained registry
uses a legacy `png` field. Reusing it can cause Stage 03 to reject a registry
entry even when the PNG is present. Generate the figures and hydrate the
manuscript in the sparse checkout before starting Template.

Use a separate [Template checkout](https://github.com/docxology/template/tree/87704feae0a4490ef7dad9c931d268e8c30273c2) at `87704feae0a4490ef7dad9c931d268e8c30273c2`, with Pandoc, pandoc-crossref, and LaTeX from the [Template run guide](https://github.com/docxology/template/blob/87704feae0a4490ef7dad9c931d268e8c30273c2/docs/RUN_GUIDE.md). Set `digi_checkout` to the absolute Digi-PPPiP checkout path. Run from Template with a fresh project slot.

```sh
uv sync --locked --no-dev
mkdir -p projects/working
ln -s "$digi_checkout" projects/working/Digi-PPPiP
uv run --no-sync python scripts/pipeline/stage_03_render.py --project working/Digi-PPPiP --skip-manuscript-hydration
uv run --no-sync python scripts/pipeline/stage_04_validate.py --project working/Digi-PPPiP
```

Inspect the combined PDF under `output/pdf/`, HTML at `output/web/index.html`, and validation and provenance reports under `output/reports/` in the Digi-PPPiP checkout. Keep these outputs in the verification checkout. The [release PDF](../Digi-PPPiP_combined.pdf) continues to identify the deposited edition. See [standalone checks](TESTING.md) for the Python suite.
