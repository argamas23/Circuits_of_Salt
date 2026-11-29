# Branch scope and pipeline synchronization

Last verified: 2026-11-29. Status: source-inspected branch migration; selected
isolated self-checks recorded in [activity log](log.md), no extraction or regeneration.

## Shared implementation

The `Thesis` branch carries the Publish-Ready [pipeline](../pipeline/),
[Makefile](../Makefile), [README](../README.md), [figure assets](../figures/) and
[wiki workflow](maintenance.md). `pipeline.main` uses repository-relative paths,
resumes per-source extraction and always refreshes aggregate outputs.
`normalize_entities.normalize_edges` preserves original assertions and reviewed
identity rules; see [data models](data-models.md) and [workflows](workflows.md).

The former `Mine/` directory moved to `pipeline/`, with `Results/` becoming
`results/` and stage names matching Makefile. Per-source records and resume state
were preserved byte for byte. Existing aggregate files at matching paths were
replaced by the Publish-Ready snapshot together with its normalization references;
these are copied observations, not newly measured results on this branch.
Original extra output files remain. No historical extraction or corpus was rerun.

## Preserved branch material

[Bibliography](../Bibliography/), [References](../References/),
[Pipeline Report](../Pipeline_Report.md), [Pipeline Presentation](../Pipeline_Presentation.md)
and [thesis proposal](../Thesis_Proposal_Himalayan_Salt.md) remain in place.
They are retained research material, not freshly verified implementation claims.
Older reports can still name `Mine/` and former stage filenames.

Two older Python figure helpers remain at
[legacy map builder](../Bibliography/Diagrams/maps/build_himalayan_salt_trade_map.py)
(`xy`, `clipped`, `draw_geojson`, `main`) and
[legacy legend helper](../Bibliography/Diagrams/paper_pngs/add_figure_legends.py)
(`font`, `add_legend`). The map uses its adjacent GeoJSON; the legend helper still
refers to `Mine/outputs/paper_pngs`. Neither was executed or rewritten.

[Thesis chapters](../Thesis_Chapters/) and [thesis context](../THESIS_CONTEXT.md)
remain in place. The additional
[Chapter 2 figure builder](../Thesis_Chapters/Chapter_2/Figures/build_figures.py)
(`sheet`, `save`, `box`, `arrow`) reads the legacy map's `PLACES` through AST parsing
and its GeoJSON under Bibliography. It uses PyMuPDF and Matplotlib and writes figures,
accounts CSV and a combined PDF at module execution. It is outside pipeline orchestration;
its historical data and figure reproduction were not checked.

## Verification limits

The shared knowledge pages describe the pipeline and four shared figure modules.
This page catalogs the additional branch modules; it does not claim a full ingest
of the retained research writing. Local ignored `Books/`, `corpus/` and credentials
are not provisioned into the isolated worktree. A full run still requires those
inputs and service setup. See [documentation health](documentation-health.md).

Related: [index](index.md), [architecture](architecture.md), [modules](modules.md),
[dependencies](dependencies.md), [workflows](workflows.md).
