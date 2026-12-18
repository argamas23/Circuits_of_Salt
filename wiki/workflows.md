# Workflows

Last verified: 2026-11-29. Status: commands traced through source; no data-changing
commands, service requests or figure generation executed for wiki integration.

Category correction refresh: 2026-12-18. Rebuilt the graph, validated stored
evidence and refreshed normalization, network and salt analyses after the
reviewed overrides in [graph_rules.py](../pipeline/graph_rules.py) and
[normalization rules](../pipeline/entity_normalization_rules.csv). Node IDs,
relation keys, weights, evidence and frozen reference files were checked for
preservation; both viewer pairs carry the corrected types. No extraction or
paid service ran. Static figures were not regenerated; see
[health](documentation-health.md).

Approved actor merge refresh: 2026-12-18, after the category correction. Updated
the [normalization rules](../pipeline/entity_normalization_rules.csv) and ran the
existing `make graph` sequence. All four viewer payloads project exactly onto
the approved identities, retain original assertions and evidence, and display
Thakali Traders and Family. Frozen references are unchanged. See
[data models](data-models.md) for current counts and
[decisions](decisions.md#salt-neighbour-merge-review-2026-12-18) for scope.

The subsequent 2026-12-18 category/merge refresh uses the same sequence: Chinese
authorities/government are `CONCEPT`, the desert is `LOCATION`, and tibetan
populations maps to tibetans. Viewer assertions check the exact endpoint
projection, types, weights/evidence and original assertion content apart from
the requested type corrections. Original references are preserved; static
figures and the source-attribution corrections in [health](documentation-health.md)
remain outstanding.

Browser presentation workflow checked: 2026-12-01 with Node assertions and
headless Chrome, including actual PNG rendering. Other commands were not rerun.

Setup remains in [README Quick Start](../README.md#quick-start). Commands below
describe their actual scope; read [health](documentation-health.md) before using
legacy or destructive paths. Wiki-only maintenance uses [maintenance](maintenance.md).

## Extraction and resume

`make run BOOK=book.pdf WORKERS=4` dispatches to
[pipeline.py](../pipeline/pipeline.py) `main`. It checks for the PDF, selects or
creates the result directory, then runs text extraction → NER → topic union →
co-occurrences → relations → type classification, followed by aggregate refresh
and recall audit. `WORKERS` controls relation concurrency; use 1 for sequential
Ollama calls. Extraction can call the paid external TextRazor service.

Resume requires completion markers and nonempty declared outputs. It does not
invalidate on changed PDFs, text, topics, prompts, rules, model or code; inspect
the source's state and outputs before accepting a resumed result. A failed or
changed extraction may need a deliberately reviewed rerun of affected stages;
there is no force/invalidate flag. Do not delete state or source records just to
make documentation look current. Classification expects an existing
`outputs/cleaned_entities.json`, so fresh-checkout bootstrapping is unverified.

Sources: [pipeline.run_step](../pipeline/pipeline.py),
[classify_entities.main](../pipeline/classify_entities.py),
[extract_relations.main](../pipeline/extract_relations.py).

## Refresh the graph and analyses

`make graph` runs these commands, in order, against all retained extraction CSVs:

```bash
python3 pipeline/rebuild_graph.py
python3 pipeline/validate_evidence.py
python3 pipeline/analyze_normalization.py
python3 pipeline/analyze_network.py
python3 pipeline/analyze_salt.py
python3 pipeline/audit_salt_recall.py
```

This rewrites research artifacts and viewer payloads. It does not rerun
extraction/classification, corpus audit, citation verification or figure builders.
Preserved normalization references affect results; see [data models](data-models.md).
The orchestrator's normal aggregate refresh uses the same six-script sequence.

Standalone wrappers in [Makefile](../Makefile): `validation-auto` refreshes only
validation; `network-analysis` and `salt-analysis` use the existing validation
table. They do not automatically update upstream dependencies. `research-outputs`
runs corpus audit and citation verification only, using existing graph tables.
`corpus-audit` also overwrites its generated related-work note; `citation-verify`
does not do extraction OCR. Run stages in dependency order when regeneration is
authorized; do not mistake a standalone report refresh for a full pipeline run.

## Review normalization and entity types

Inspect generated [entity inventory](../pipeline/outputs/entity_inventory.csv),
[normalization review](../pipeline/outputs/entity_normalization_review.csv),
[type review](../pipeline/outputs/entity_type_review.csv) and
[legacy relation review](../pipeline/outputs/strict_legacy_edge_review.csv).
Review original source evidence before approving identity or predicate changes.
Persist reviewed alias/type decisions in
[entity_normalization_rules.csv](../pipeline/entity_normalization_rules.csv)
or the appropriate existing rule definitions, then refresh downstream outputs
when requested. Review CSVs are not automatic configuration inputs.

`python3 pipeline/classify_entities.py --dry-run` previews type corrections;
without that flag it backs up/replaces entity JSON and rewrites review/log files.
Rebuild applies its own classifier and rewrites entity JSON again.
Do not silently replace [validation reference](../pipeline/outputs/normalization_reference_validation.csv)
or [type reference](../pipeline/outputs/normalization_reference_entity_types.csv).
Sensitivity holds original acceptance fixed; the separate
[current-corpus recheck](../pipeline/outputs/normalization_validation_recheck.csv)
is evidence for reviewing a deliberate baseline change.

## View and prepare figures

Open [vis viewer](../pipeline/outputs/network_visualization.html) or
[Cytoscape viewer](../pipeline/outputs/network_cytoscape.html) with adjacent assets
intact. Search/filter/highlight operations are browser state, not changes to graph
data. Cytoscape paper views are ranked selections, not the strict validated
analysis graph; exported PNGs need provenance and selection caveats.

In Filters, **Salt + neighbours** and **Degree 30+ + neighbours** fade the rest
of the currently visible graph. Highlighted nodes/names grow to minimum screen
sizes as you zoom out. Each highlighted node and its name are spaced together
as one block, keeping the name directly below its visible point. This avoids
node/node, node/label and label/label overlaps among highlighted blocks. Zoom
recalculates from saved positions rather than accumulating movement. Click the
active button again or Reset view to restore the pre-presentation layout and
normal styling. **Export PNG** retains the current presentation layout. Dragging
in presentation moves only that node and updates its saved position before
repacking; outside presentation the existing component drag behavior remains.
At extreme zoom, blocks may extend beyond the viewport; inspect screenshot framing.
Sources: `showPresentation`, `updatePresentationScale`, `spreadPresentationNodes`, `clearHighlight`,
`exportPng` in the [viewer](../pipeline/network_cytoscape.html).

PNG legend export verified: 2026-12-18 with Node export checks and a native
Chrome canvas composition/PNG rendering harness. **Export PNG** saves one
`himalayan-<view>[-core].png`, with a compact bordered legend overlaid on the graph
at the lower right, following the supplied paper-figure reference. Two
columns show **Node types** (including gold **RESEARCH FOCUS**) and **Relations**
with circle/line swatches. Relation names retain their stored underscores and are
sorted alphabetically. The node-border/circuit key, counts and explanatory notes
are omitted. Relations come from the filtered graph, including faded context;
entity colours reuse the on-screen key. The output retains the graph’s exact raster
width and height: no footer or graph scaling. Tighter row spacing shortens the key;
it scales proportionally within 32% of image width and 28% of height, with a 1.5%
short-side inset. The opaque legend covers graph content beneath its box.
No separate legend download or manual fallback link remains. These exports do
not change graph data or graph node borders.

Run `node pipeline/tests/cytoscape_presentation.cjs` and
`node pipeline/tests/cytoscape_export.cjs` for both HTML copies without extraction
or graph rebuilds. The export check covers a single filename, composition geometry,
narrow/wide/tall graphs, a 13-relation key, overlay bounds and unchanged output dimensions, legend contents, overview/paper/presentation variants,
URL/bitmap lifecycle, decode/encoding failure cleanup and unchanged data/positions.
The native Chrome fixture verifies canvas composition and PNG output with deterministic
frame/encoding callbacks and canvas reuse in place of bitmap decoding. Native Blob
decoding and actual operating-system downloads remain untested.

After authorized graph regeneration, existing README commands build abstract panels:

```bash
MPLCONFIGDIR=/tmp/research-matplotlib python3 figures/abstract_panels/build_abstract_figures.py
MPLCONFIGDIR=/tmp/research-matplotlib python3 figures/abstract_panels/build_extended_commodity_removal.py
```

These write figures, captions and supporting CSVs, with embedded consistency/hash
checks. They assume relevant nodes exist. The geography map is independently
curated; it does not consume graph CSVs. Its current output names differ from
the stored no-title assets. The Pillow legend helper rewrites PNGs at import/run;
review its paths and preserve originals before any separate authorized use.
Sources: [figure modules](modules.md#figures-and-browser-source).

## Remove a source

`make delete-preview BOOK=book.pdf` uses the existing dry-run path to list matching
result directories. `make delete BOOK=book.pdf` recursively deletes those
directories, filters viewer edges/books, and rewrites reduced edge/entity tables.
It leaves original PDFs and corpus TXT files in place. Matching allows normalized
stem prefixes, so preview the actual matches before any separately authorized deletion.

Despite README/orchestrator messages about rebuilding, this path never invokes
`rebuild_graph`, validation, sensitivity or analyses. It can retain mixed-source
weights/evidence in visible edges and strips columns from the aggregate CSV.
It does not repair normalization references. A complete post-removal research
refresh needs separate review of retained provenance/references and authorized
regeneration; this wiki does not run or fix deletion behavior.
Source: [delete_source.delete_book/filter_graph_outputs](../pipeline/delete_source.py).

## Existing lightweight checks

Embedded checks are available without regenerating production outputs:

```bash
python3 pipeline/normalize_entities.py
python3 pipeline/validate_evidence.py --self-test
python3 pipeline/analyze_network.py --self-test
python3 pipeline/analyze_salt.py --self-test
python3 pipeline/verify_citations.py --self-test
```

`rebuild_graph.self_check` is callable after import; its temporary type-reference
fixture is isolated, but running `rebuild_graph.py` normally writes outputs.
Normalization sensitivity assertions execute as part of a report-writing run.
These checks cover selected logic only, not services, input completeness, browser
behavior or historical validity. They were not run for this documentation change.

Related: [decisions](decisions.md), [dependencies](dependencies.md), [index](index.md).
