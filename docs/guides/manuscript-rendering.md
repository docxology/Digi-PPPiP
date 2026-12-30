# Manuscript rendering

Use the [pinned Template procedure](../RENDERING.md) in a fresh sparse checkout.
It creates the figures and metrics locally and resolves tokens in the numbered
sections before rendering PDF and HTML. The [six-section overview](../manuscript/standard_record/)
listed in [config.yaml](../manuscript/config.yaml) summarizes the repository.
The published paper and retained output directory stay unchanged.

Run `python scripts/check_manuscript.py` to check the overview and bibliography.
Run Template stages 03 and 04 to render and validate the full draft.
