# Digi-PPPiP Architecture

This document maps `src/` to the manuscript, explains the data flow that turns
tested primitives into rendered prose, and describes the governance layers.

## Artifact ownership

[The figure runner](api/README.md#checkout-entry-points) calls the ordered
generators, writes the registry, long descriptions and artifact audit, and
serializes the metrics returned by `compute_all_metrics()` into
`output/data/digippppip_metrics.json`. The metric calculation is maintained
in [`src/metrics.py`](../src/metrics.py). The figure workflow packages its
results for later use.

[`generate_variables(project_root, require_metrics=True)`](../src/manuscript_variables.py)
returns a dictionary. With strict metrics enabled, a missing metrics
file raises `FileNotFoundError` and missing required result keys raise
`KeyError`. [`generate_manuscript_outputs(project_root)`](../src/manuscript_outputs.py)
uses that dictionary to write `output/data/manuscript_variables.json`,
hydrate `output/manuscript/`, and write the companion records. The pinned
Template renderer reads the prepared manuscript and generated figure assets.

The [coverage gate](TESTING.md#coverage-gate) omits the rendering workflow
module `src/figures.py`. The covered figure catalog, methods, and artifact
audit modules own the metadata and audit contracts. The integration tests
check the generated registry, PNGs, and manuscript references.

## Module map

| Module | Responsibility | Governed by |
|---|---|---|
| `taxonomy.py` | 3×3 temporal–spatial modality grid + affordance scores | — |
| `active_inference.py` | Gaussian dyadic free-energy + belief updates | — |
| `hyperscanning.py` | inter-brain synchrony phases, Forman–Ricci curvature, entropy | — |
| `narrative.py` | stroke-sequence entropy, surprisal, pivotal moments, arc | — |
| `aesthetics.py` | active-inference epistemic arc ("aha" peak) | — |
| `neuroergonomics.py` | flow state, technoference cost, attention allocation | — |
| `session_events.py` | timestamped event validation + temporal classification | — |
| `outcomes.py` | outcome measures, multilevel model spec, claim strength | — |
| `accessibility.py` | criteria, capabilities, audit scoring | — |
| `source_quality.py` | source-class → claim-strength ceilings + overclaim warnings | `src/source_quality.py` |
| `claim_ledger.py` | source→claim records + upgrade gates | `src/claim_ledger.py` |
| `source_verification.py` | DOI/URL + metadata ledger + recheck triggers | `src/source_verification.py` |
| `study_readiness.py` | dyadic consent, archive-control, AI-branch gates | `src/study_readiness.py` |
| `systems_governance.py` | boundary, feedback, causal, ethics, reversal gates | `src/systems_governance.py` |
| `figure_methods.py` | figure stages, audit criteria, visual grammar, caption contract | `src/figure_methods.py` |
| `figure_catalog.py` | typed figure specs + long-description text | `src/figure_catalog.py` |
| `figure_artifact_audit.py` | artifact-level PNG / registry / reference checks | `src/figure_artifact_audit.py` |
| `evidence.py` | evidence-synthesis graph (domains → dimensions) | — |
| `metrics.py` | computes the result data written to the metrics JSON | `tests/` |
| `figures.py` | rendering workflow (coverage-omitted) | `src/figure_catalog.py` |
| `manuscript_variables.py` | `{{TOKEN}}` hydrator | `tests/` |
| `manuscript_outputs.py` | render-preparation artifacts (ledgers, resolutions) | `tests/` |
| `provenance.py` | output hashes + generated-artifact inventory | `tests/` |

For details on the figure layer see [`FIGURES.md`](FIGURES.md); for the
data-provenance and scholarship layers see [`SCHOLARSHIP.md`](SCHOLARSHIP.md).

## Project output provenance

[`src/provenance.py`](../src/provenance.py) writes
`output/data/provenance_manifest.json` after figure generation and
manuscript preparation. Its dictionary includes `generated_at`,
`config_hash`, `metrics_hash`, `figure_registry_hash`, `manuscript_hash`,
and an `outputs` inventory. Each output group records a file count and a list of checkout-relative
file paths from the time of the manifest pass.
The [reader workflow](RENDERING.md) validates the separate rendered outputs.

## Governance layers

The project separates the **human–human drawing kernel** from optional,
governed branches (instrumentation, modeling, optional AI, physiology, place
context, clinical translation). Each branch carries an explicit feedback
signal, causal assumption, ethics gate, and reversal path before manuscript
language may strengthen. See [historical implementation review](history/ISA.md) and
[`SCHOLARSHIP.md`](SCHOLARSHIP.md).
