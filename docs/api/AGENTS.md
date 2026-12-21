# Maintaining the figure and manuscript interface guide

Follow the [documentation instructions](../AGENTS.md). Check script
entry points against the tracked [figure wrapper](../../scripts/digippppip_figures.py)
and [manuscript wrapper](../../scripts/z_generate_manuscript_variables.py).
Check registry fields and output paths in the owning modules linked from
[README.md](README.md).

Keep script, internal Python and Template artifact interfaces distinct.
Preserve the published edition and validate changes in a separate
checkout through the [pinned rendering workflow](../RENDERING.md) and
[standalone checks](../TESTING.md).
