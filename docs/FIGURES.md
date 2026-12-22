# Digi-PPPiP Figures

This document describes the figure system end to end: how a figure is declared
in the typed catalog, how it is rendered, what the method and caption contracts
require, and how `figure_artifact_audit.py` verifies the produced artifacts.

## The figure lifecycle

1. **Declared** — a `FigureSpec` in `src/figure_catalog.py` (label, filename,
   generator, manuscript section, claim status, method-source family,
   accessibility description, placement).
2. **Warranted** — `src/figure_methods.py` defines shared generation stages,
   audit criteria, and method-source families. Each `FigureSpec` names
   its family in `method_source_family`.
3. **Rendered** — the figure runner calls the generators in catalog order
   and writes their registry in `output/figures/figure_registry.json`. The
   [interface guide](api/README.md#checkout-entry-points) gives the reader
   fields for each registry row.
4. **Described** — a long-description sidecar is written under
   `output/figures/long_descriptions/`. The registry records its location in
   `long_description_path` for the artifact audit and supplies its plain-text
   body in `long_description` for the HTML figure disclosure.
5. **Audited** — `figure_artifact_audit.py` verifies artifact integrity.
6. **Referenced** — the manuscript cites the figure by Pandoc label.

The [catalog](../src/figure_catalog.py) defines 39 entries. The figure
command produces the PNGs and registry for the PDF and HTML reader. Use
the [pinned Template workflow](RENDERING.md) for the sparse checkout,
locked Python environment, and four tracked screenshot inputs.

## Claim statuses

Valid statuses (enforced by `FIGURE_CLAIM_STATUSES`):

- `conceptual` — a framework illustration, not a measurement.
- `protocol` — encodes study/protocol structure, not results.
- `audit` — encodes the project's own governance machinery.
- `analytic_simulation` — a deterministic toy/synthetic diagnostic.
- `empirical_placeholder` — reserves a slot for future participant data.

The registry records the status for every figure. The plot writer stamps
that status onto the saved image. The screenshot writer copies the tracked
PNG bytes unchanged and records the status in the registry.

## Method contract (`src/figure_methods.py`)

Figures are treated as reproducible *claim objects* rather than decoration.
Each generation stage states an artifact and a quality gate (claim scope →
method lineage → tested primitive → visual encoding → deterministic render →
registry → caption reference → accessibility description → render validation).
The shared method criteria specify deterministic inputs, a registry entry,
a caption contract, a claim boundary, source alignment, method lineage,
accessibility text, legend and axis integrity, aesthetic accessibility,
text-fit readability, render resolution, numbered refs, and visible claim
status. The artifact audit below checks generated files and metadata.

## Caption contract

Every manuscript figure caption should name, per `CAPTION_CONTRACT_ITEMS`:

1. What the figure encodes.
2. Which code module or data source generated it.
3. Which method lineage warrants the figure form.
4. Which manuscript argument it supports.
5. How to read the main marks, axes, or panels.
6. Whether it is conceptual, protocol, audit, analytic simulation, or empirical
   placeholder.
7. Which caveat limits interpretation.
8. What future evidence would upgrade the claim.

The artifact audit's `caption_prose_parity` check searches the supplied
manuscript text for the generator names. Its separate `caption_contracts`
check verifies that each row has populated caption-contract text. Use the
list above when reviewing the substance of a caption.

## Artifact audit (`src/figure_artifact_audit.py`)

After rendering, the audit verifies: registry uniqueness, PNG files present,
no orphan PNGs, label↔reference match, caption contracts populated, claim-status
and placement validity, long descriptions present and non-empty, readability
metadata populated, and long-description reading guidance markers present.

After the figure step in the [pinned build](RENDERING.md),
inspect `output/figures/figure_artifact_audit.json` for the score and named
checks.

## Viewing / extension

To add a figure, add a `FigureSpec` in `src/figure_catalog.py` and the matching
`generate_<name>()` in `src/figures.py`. Add the function to `GENERATORS`
in the same order as its catalog entry. `_validate_generator_catalog()`
compares the names in order before generation starts. Add the caption to
the appropriate `docs/manuscript/NN_*.md` file and update the methods
contract or claim ledger when needed. The [integration test](../tests/test_integration_consistency.py)
`test_rendered_figures_registry_and_references_are_consistent` compares
the registered PNGs and labels with the generated files and manuscript
references.
