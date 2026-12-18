# Wiki activity log

Append new entries at the end. Never edit or remove historical entries; append a
correction instead. Conventions: [maintenance](maintenance.md). Navigation:
[index](index.md).

## [2026-11-29] ingest | Initial project knowledge compilation

- Read [llm-wiki.md](../llm-wiki.md) completely and inspected README, Makefile,
  all 23 first-party Python modules, graph/normalization configuration, static
  viewer code/CSS, stored schemas and existing Markdown research documentation.
- Proposed a flat source-linked wiki before implementing it. Sources remain in
  place; [architecture](architecture.md), [modules](modules.md),
  [data models](data-models.md), [dependencies](dependencies.md),
  [workflows](workflows.md) and [decisions](decisions.md) compile the findings.
- Added [index](index.md), [maintenance](maintenance.md), this append-only log,
  [documentation health](documentation-health.md) and root [AGENTS.md](../AGENTS.md).
  No existing AGENTS.md was found in project/ancestor instruction paths; no
  instructions were replaced. Added a README navigation link without rewriting
  pre-existing edits.
- Flagged H01–H07 and U01–U09, including deletion semantics, relation vocabulary
  differences, stale reports/legacy paths, resume limits and unverified research
  assumptions. Sources take precedence over wiki prose.
- No application code, runtime configuration, data or generated research outputs
  were intentionally changed. No new dependency, hook, service or automated job
  was added. Credential files and private configuration stores were not read.
- Runtime pipeline, service, browser and figure checks were not run; documentation
  validation results are recorded in a subsequent lint entry.

## [2026-11-29] correction | Initial module inventory count

The initial ingest entry's module count should read **22**: 18 pipeline modules
and four figure modules. All are linked in [modules](modules.md). The earlier
count of 23 was a counting error, not a missing module.

## [2026-11-29] lint | Initial wiki validation

- Standard-library checks passed for all 10 wiki pages: 259 local links at the
  time of lint, heading fragments, index completeness, inbound links, knowledge
  page metadata, Markdown table columns and all 22 first-party Python module
  links. Reviewed claims against the source inspections and stored schemas.
- Whitespace checks passed for new documentation and the README change. The
  repository-wide diff check reports existing whitespace issues in generated
  research files; those files were preserved unchanged.
- Compared SHA-256 hashes of tracked files against the task-start snapshot:
  only README changed, and removing the exact navigation insertion reproduces
  its original bytes. Application code, configuration, existing research outputs
  and pre-existing edits were preserved.
- Sensitive-value pattern checks on new instructions/wiki passed; reviewed text
  uses configuration names rather than credential values. This is a scoped
  documentation check, not a repository-wide secret scan.
- Runtime, browser, paid/external services, figure generation and historical
  source verification remain unchecked. See the unresolved health register;
  maintenance depends on future agents following the project instructions.

## [2026-12-01] query | Conference pipeline architecture comparison

- Compared the rendered [conference architecture PDF](../figures/Pipeline_Architecture_conference.pdf)
  with current extraction, category selection, co-occurrence, relation extraction,
  classification, rebuild/normalization and orchestration sources. Saved the
  source-inspected comparison in [architecture](architecture.md#conference-architecture-diagram-alignment),
  added H08 to [documentation health](documentation-health.md) and updated the
  [index](index.md) catalog/date scope.
- Confirmed broad workflow alignment; recorded topic/category semantics, text
  extraction limits, manual selection/review, the salt sentence path, aggregate
  cleaning and omitted evidence/analysis stages. No PDF, application, configuration,
  data or generated research outputs changed.
- Checks passed: local links across all 10 wiki pages, page metadata, index
  coverage, original log preserved before append, scoped sensitive-value check
  and whitespace check. Source claims were traced to named functions; PDF labels
  and arrows were inspected visually. No pipeline, browser, external extraction
  service or historical accuracy test was run.

## [2026-12-01] update | Minimal architecture figure correction

- At the user's request, corrected only major misleading labels/arrows in the
  [architecture SVG](../figures/Pipeline_Architecture_conference.svg): NER category
  deduplication/selection, NER input arrow, text extraction/OCR fallback, graph
  cleaning/normalization and manual feedback. Preserved the four-stage layout.
- Exported matching PDF and PNG with installed Inkscape. Visually reviewed PNG
  text/arrow layout and checked extracted PDF labels. Updated
  [architecture](architecture.md#conference-architecture-diagram-alignment) and
  H08 in [documentation health](documentation-health.md); the index already
  catalogs this comparison. Earlier log entries remain unchanged.
- Application code, runtime configuration and research data unchanged. This is a
  conceptual overview; detailed extraction/validation/analysis branches remain
  outside the requested figure scope. No pipeline/services were run.

## [2026-12-01] update | Requested architecture terminology

- Restored “Topic Modelling” and changed only the blue connector label to
  “Refined Themes” in the [SVG](../figures/Pipeline_Architecture_conference.svg),
  per the user's wording preference. Re-exported matching PDF and PNG; retained
  other figure corrections and left pipeline code unchanged.
- Reconciled [architecture](architecture.md) and [documentation health](documentation-health.md).
  Checked SVG labels/XML and exported PDF labels. No pipeline execution needed.

## [2026-12-01] update | Readable Cytoscape presentation highlights

- Updated `showPresentation`, `updatePresentationScale` and `clearHighlight` in
  the [viewer](../pipeline/network_cytoscape.html) and its
  [output copy](../pipeline/outputs/network_cytoscape.html). Highlighted labels
  keep at least 13 screen pixels, neighbour nodes 14, salt 22, with white label
  backgrounds. Zoom updates sizing; clearing restores it. Data and positions
  are unchanged; existing presentation PNG export retains these styles.
- Added the isolated [Node regression check](../pipeline/tests/cytoscape_presentation.cjs).
  Both HTML copies passed sizing across four zoom levels, reset and unchanged
  synthetic-data assertions. Headless Chrome passed three zoom levels and
  actual PNG rendering with the active presentation styles; preview inspected.
- Reconciled [modules](modules.md), [decisions](decisions.md),
  [workflows](workflows.md), [health](documentation-health.md) and the
  [index](index.md). U10 records remaining label overlap at small zoom.
- No extraction, corpus analysis or historical verification was run. No dataset,
  static research figure, configuration or dependency was changed.
- Final checks passed: wiki local links, metadata and index coverage; log prefix
  preserved; embedded JSON unchanged in both viewers; diff reviewed for scope,
  sensitive material and whitespace. No sensitive values were added.

## [2026-12-01] update | Separate crowded presentation labels

- Updated the [viewer](../pipeline/network_cytoscape.html) and its
  [output copy](../pipeline/outputs/network_cytoscape.html):
  `placePresentationLabels` measures rendered names;
  `findPresentationLabelOffset` chooses nearby free positions avoiding other
  highlighted labels and nodes. Recalculate on zoom and after dragging. Clear
  removes text offsets; existing sizes, fading, graph positions and data remain.
- Extended [regression checks](../pipeline/tests/cytoscape_presentation.cjs) with
  collision geometry, unchanged positions and restored label offsets. Both HTML
  copies passed. Chrome checked actual salt label boxes at zoom 0.12/0.25/0.5
  and the larger degree-30+ view at 0.12 with no label-to-label overlaps. Actual
  presentation PNG rendering passed and the screenshot was visually inspected.
- Updated [modules](modules.md), [decisions](decisions.md),
  [workflows](workflows.md), [index](index.md) and U10 in
  [health](documentation-health.md). Very low zoom can displace labels beyond
  the viewport or farther from their nodes; no leader lines or graph relayout
  were added. No extraction, analysis or historical verification was run.
- Final checks: local wiki links, metadata, index coverage, append-only log,
  embedded JSON preservation, source/test diff and whitespace. No sensitive
  values, research data or static figures were added or changed.

## [2026-12-01] update | Move highlighted nodes with their labels

- Replaced label-only spacing in the [viewer](../pipeline/network_cytoscape.html)
  and [output copy](../pipeline/outputs/network_cytoscape.html) at the user's
  request. `spreadPresentationNodes`/`findPresentationOffset` pack each rendered
  highlighted node and attached name as one block, avoiding node/node,
  node/label and label/label overlaps among highlighted blocks. Background
  fading and minimum readable sizes are retained.
- `presentationPositions` snapshots highlighted node positions. Zoom recomputes
  from the snapshot; clearing restores it. Run layout clears presentation first.
  During presentation, dragging updates only the dragged node's saved position
  before repacking; ordinary component dragging is unchanged outside this mode.
- Extended [regression checks](../pipeline/tests/cytoscape_presentation.cjs):
  both viewer copies pass block separation, zoom sizing, no cumulative drift,
  reset/restoration and unchanged data. Chrome tested complete rendered blocks
  in salt mode at 0.12/0.25/0.5 and degree mode at 0.12, with no pairwise block
  overlap. Original positions restored on toggle-off; actual PNG rendering
  passed. Screenshot inspected for visible points beside their attached names.
- Reconciled [modules](modules.md), [decisions](decisions.md),
  [workflows](workflows.md), U10 in [health](documentation-health.md) and
  [index](index.md). This supersedes the earlier label-only, fixed-node behavior;
  earlier log entries remain as dated evidence. Whole blocks can still extend
  outside the viewport at extreme zoom; faded background nodes/edge crossings
  are outside foreground collision packing.
- No graph assertions, embedded data, static research figures, dependencies or
  extraction/analysis outputs were changed. No historical verification or paid
  service calls were performed. Wiki links/metadata/catalog, append-only log,
  JSON preservation and diff whitespace/sensitive-material checks passed.

## [2026-12-02] query | Salt viewer degree versus neighbours

- Inspected [graph_stats](../pipeline/rebuild_graph.py) and counted embedded
  Salt edges in both Cytoscape copies and the primary vis viewer: 52 incident
  relation rows, 47 distinct neighbours.
- Updated [data models](data-models.md#viewer-degree); reviewed index coverage
  and existing architecture cross-reference. Added source links resolve.
- Read-only data checks; no browser execution, regeneration or historical
  evidence verification. No application or data files changed.

## [2026-12-02] query | Correct numbers for conference abstract

- Read current [validation records](../pipeline/outputs/edge_validation.csv),
  [graph diagnostics](../pipeline/outputs/network_analysis/graph_diagnostics.csv),
  [salt centrality](../pipeline/outputs/salt_analysis/salt_centrality.csv) and
  [removal](../pipeline/outputs/salt_analysis/salt_removal.csv), checking
  `graph_from`, `lcc` and evidence-classification semantics in current code.
- Read-only in-memory recomputation confirmed 19 represented source IDs,
  1,511 records / 1,256 Validated, validated components 115 -> 131 after salt
  removal, and first commodity betweenness rank in all six views. Salt is fourth
  overall in the main validated view. Reports' corresponding metrics match;
  the stored corpus report retains older relation counts.
- Saved the dated synthesis in [decisions](decisions.md), reconciled H04 in
  [health](documentation-health.md), and updated [index](index.md) verification
  scope. Draft corrected in chat; no abstract file or research output written.
- No extraction, report regeneration or independent historical/source-text
  validation. Wiki link/metadata/catalog, append-only log and scoped diff checks
  passed; no sensitive source material was added.

## [2026-12-02] query | Explain increased relations after normalization

- Traced `normalize_entity`, `normalize_rows` and `normalize_edges` in
  [normalization source](../pipeline/normalize_entities.py). Recomputed baseline,
  alias-only and normalized assertion counts without writing research outputs.
  Normalized directed keys exactly match current production records.
- Confirmed 1,475 baseline records; aliases yield 1,469 unique keys, and explicit
  list splitting yields 1,511. Twenty baseline records expand (+43 assertion
  rows), one self-loop is omitted, and six duplicate keys aggregate. Stored
  validated graph links are 1,184 -> 1,175 -> 1,206 across these scenarios.
- Saved this dated explanation in [data models](data-models.md) and reconciled
  the [index](index.md) verification scope. Counts measure representations;
  splitting reuses original evidence and can imply a cross-product when both
  endpoints are lists. No additional source evidence is established by it.
- Local wiki paths, metadata/catalog and append-only log checked; scoped diff
  whitespace and sensitive-material review passed. No code, configuration,
  research data or generated research output changed; no source-text entailment
  review, extraction or report regeneration was performed.
