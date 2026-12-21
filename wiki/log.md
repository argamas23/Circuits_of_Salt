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


## [2026-12-18] update | Reviewed salt-neighbour node categories

- Applied the eight user-requested categories through `ENTITY_TYPE_OVERRIDES`
  in [graph_rules.py](../pipeline/graph_rules.py), including the government alias;
  aligned its canonical type in [normalization rules](../pipeline/entity_normalization_rules.csv).
  Added stale-input and canonical-agreement assertions to
  [rebuild_graph.self_check](../pipeline/rebuild_graph.py).
- Rebuilt all four HTML viewers and cleaned tables, ran stored-evidence validation,
  and refreshed normalization, network and salt analyses. The unfiltered viewer's
  salt neighbourhood remains 48 nodes: 29 GROUP, 6 CONCEPT, 6 LOCATION, 4 PERSON
  and 3 COMMODITY. Node IDs and edges are unchanged; embedded edge differences
  are confined to original endpoint types. Unrelated node payloads, weights,
  evidence, acceptance counts and frozen reference files were preserved.
- Reconciled [data models](data-models.md), [decisions](decisions.md),
  [modules](modules.md), [workflows](workflows.md), [health](documentation-health.md)
  and [index](index.md). H09 records stale type encodings in static abstract figures.
- Checks passed: rebuild and salt self-checks; both Cytoscape presentation checks;
  embedded viewer/CSV/JSON type agreement; salt evidence/community type checks;
  sensitivity-production graph assertions; wiki local links, metadata, catalog
  coverage and cross-references. Diff whitespace checks respect existing CSV CRLF
  endings (`git -c core.whitespace=cr-at-eol diff --check`); reviewed the task diff
  for unintended scope and sensitive additions. This log entry is append-only.
- Skipped extraction, recall audit (node IDs/evidence unchanged), citation/corpus
  audits, static figure generation and a fresh browser rendering. No paid service
  calls or independent historical-source verification were performed.


## [2026-12-18] query | Source-based salt-neighbour merge recommendations

- Traced salt-neighbour assertions and the other incident assertions of overlap
  candidates in [cleaned edges](../pipeline/outputs/cleaned_aggregated_edges.csv).
  Read relevant passages in the available local Ahmed, Rizvi, Haimendorf,
  Hedin, Lazcano, Lecoq and Humla texts. Visually checked Hedin volume II PDF
  page 588 and Haimendorf PDF pages 177 and 217 against their OCR passages.
- Added an unapplied [merge review](decisions.md#salt-neighbour-merge-review-2026-12-18)
  distinguishing supported aliases, optional community aggregations, geographic
  subgroups, ambiguous generic nodes and compound mentions. Added H10/U11 to
  [health](documentation-health.md) for confirmed subject/predicate errors and
  unresolved scope; updated the [index](index.md) description.
- Original TransHimalayan_Traders_Fisher PDF/TXT was not available in the local
  Books/corpus collections. Its retained graph excerpts do not complete source
  verification; Tarangpurians/Tichurong equivalence and the circuit assertion
  remain unresolved. This is local source reading, not external corroboration.
- Checked local links, new section cross-references, metadata/index coverage,
  append-only log changes and documentation diff confidentiality/whitespace.
  No graph data, normalization rules, category overrides, analysis outputs or
  static figures were changed; no pipeline rerun or external extraction occurred.


## [2026-12-18] update | Apply approved salt-neighbour actor merges

- Updated [normalization rules](../pipeline/entity_normalization_rules.csv):
  q e tibetans -> tibetans; champas -> chang-pa; thakali traders, thakali
  families and thakalis -> thakali traders and family. The existing thakali
  merchants alias follows its former trader target into the combined group.
  Tibetan Changpas and Tarali traders remain distinct. This implements the
  user's approved community aggregation, not a claim that household and trader
  roles are identical.
- [rebuild_graph.main](../pipeline/rebuild_graph.py) displays the canonical
  lowercase ID as Thakali Traders and Family. Added alias/scenario/type and
  preserved-distinction assertions to
  [normalize_entities.self_check](../pipeline/normalize_entities.py).
- Ran the complete existing `make graph` sequence successfully: rebuild,
  validation, normalization sensitivity, network analysis, salt analysis and
  recall audit. Current viewer data contain 1,363 nodes and 1,508 relation rows;
  the full salt neighbourhood contains 44 nodes and 49 incident relation rows.
  Validation has 1,254 Validated, 139 Probable and 115 Missing merged rows.
- Before/after assertions across all four viewers confirmed exact requested
  endpoint projection, summed weights, maximum confidence, source/evidence
  unions and retention of every original assertion. Acceptance weights by
  category and frozen reference hashes are unchanged. Canonical cleaned rows
  and regenerated salt community memberships omit the retired IDs.
- Reconciled [data models](data-models.md), [decisions](decisions.md),
  [modules](modules.md), [workflows](workflows.md), [health](documentation-health.md)
  and [index](index.md), including current counts, the approved subset of the
  source review and stale static/corpus/citation outputs. Earlier log entries
  are preserved as snapshots.
- Normalization/rebuild self-checks, both Cytoscape presentation regressions,
  sensitivity-production assertions, wiki links/metadata/catalog coverage,
  append-only log preservation and whitespace checks respecting existing CSV
  CRLF endings passed. Reviewed source/doc changes for sensitive additions.
  No extraction, paid service, static figure regeneration, citation/corpus audit
  or fresh browser rendering was performed. Other source-review recommendations
  remain unapplied.


## [2026-12-18] update | Chinese actor categories, desert location and Tibetan population merge

- Updated `ENTITY_TYPE_OVERRIDES` in [graph_rules.py](../pipeline/graph_rules.py):
  chinese authorities and chinese government are CONCEPT; the desert is LOCATION.
  Added stale-type assertions to [rebuild_graph.self_check](../pipeline/rebuild_graph.py).
  Added tibetan populations -> tibetans in
  [normalization rules](../pipeline/entity_normalization_rules.csv) and its
  scenario/type assertion in [normalize_entities.self_check](../pipeline/normalize_entities.py).
- The complete existing `make graph` sequence passed: rebuild, evidence
  validation, normalization sensitivity, network analysis, salt analysis and
  recall audit. All four viewers contain the requested types and population
  projection. There are 1,362 nodes and 1,508 relation rows; salt plus neighbours
  has 43 nodes (6 CONCEPT, 7 LOCATION, 23 GROUP, 3 COMMODITY, 4 PERSON), with
  49 incident relation rows and 42 distinct neighbours.
- Before/after checks confirmed exact endpoint projection, preserved weights,
  confidence, source/evidence unions and original assertion content apart from
  requested type corrections. Acceptance weights and frozen reference hashes
  are unchanged. Canonical CSV types and regenerated salt community types agree
  with viewer data; tibetan populations is retired as a canonical endpoint.
- Updated [data models](data-models.md), [decisions](decisions.md),
  [modules](modules.md), [workflows](workflows.md), [health](documentation-health.md)
  and [index](index.md). The source-attribution errors in H10 remain unresolved:
  the population merge projects those original claims onto tibetans and does
  not repair their subjects or predicates. Earlier review recommendations are
  distinguished from the user's subsequent grouping instruction.
- Rebuild/normalization self-checks, both Cytoscape presentation regressions,
  sensitivity-production assertions, wiki links/metadata/index coverage,
  append-only log preservation and whitespace checks respecting CSV CRLF
  endings passed. Source/doc additions were reviewed for sensitive material.
  Static figures, corpus/citation reports and fresh browser rendering were
  skipped. No extraction or paid service ran.


## [2026-12-18] update | Download a companion legend with each graph PNG

- Added `exportLegendPng` and paired-download handling to `exportPng` in both
  [Cytoscape source](../pipeline/network_cytoscape.html) and
  [output copy](../pipeline/outputs/network_cytoscape.html). Each export prepares
  the existing graph PNG plus a matching `-legend.png`; the visible Download
  legend PNG link retains the latest legend for manual recovery if the browser
  blocks the second automatic download. Previous legend URLs are released on
  replacement; the current manual link remains usable.
- The canvas legend reuses the on-screen entity palette, adds gold salt focus,
  derives border circuits and relation colours from the filtered graph, includes
  connects_to when present, and explains arrowheads, sizing and mode-specific
  emphasis/fading. It records filtered graph counts rather than asserting every
  filtered element falls within the exported viewport. No dependency was added.
- Added [cytoscape_export.cjs](../pipeline/tests/cytoscape_export.cjs). Node
  checks pass for both copies across main, paper, salt and degree presentations,
  including paired names, hidden-element exclusion, legend notes/colours,
  fallback link, URL lifecycle, null-encoding failure cleanup, original data and
  restored positions. Existing presentation regression checks also pass.
- Native Chrome canvas drawing and PNG encoding produced valid graph/legend
  PNG signatures and dimensions; the legend was visually inspected. Headless
  virtual-time checks stalled with native asynchronous frame/encoding callbacks,
  so the rendering harness used deterministic callbacks and native toDataURL
  encoding. Actual OS downloads, native asynchronous timing in an ordinary
  browser, and automatic-download permission prompts were not exercised.
- Updated [architecture](architecture.md), [modules](modules.md),
  [decisions](decisions.md), [workflows](workflows.md),
  [health](documentation-health.md) U12 and [index](index.md). Local links,
  metadata/catalog coverage, append-only log preservation and whitespace checks
  passed; source/doc additions were reviewed for sensitive material. Both HTML
  copies agree and embedded node/edge payload hashes are unchanged. No graph
  rebuild, research analysis, extraction, paid service or static figure
  regeneration was needed for this export-only change.

## [2026-12-18] correction | Embed the legend in the graph PNG

Corrects the earlier companion-PNG implementation at the user’s request.
[Viewer source](../pipeline/network_cytoscape.html) and its
[output copy](../pipeline/outputs/network_cytoscape.html) now use
`drawExportLegend`/`exportPng` to compose one PNG with the legend below the graph;
the separate download/link is removed. Updated architecture, modules, decisions,
workflows, health U12 and index. Graph payload hashes and identical HTML copies
were checked; no extraction or research artifacts were regenerated.

Both Node presentation/export checks passed, including narrow/wide composition,
one download, decode/encoding failures, cleanup and unchanged graph state. A native
Chrome canvas fixture produced and visually verified one 6000×5541 PNG containing
a 6000×3333 graph above its legend. The harness uses deterministic frame/encoding
callbacks and canvas reuse instead of native Blob bitmap decoding; actual OS
downloads and native bitmap decoding remain untested. Wiki link/catalog/metadata
checks passed; previous log content remains unchanged.

## [2026-12-18] update | Compact embedded legend matching the paper reference

Updated `drawExportLegend` and its caller in both [viewer copies](../pipeline/network_cytoscape.html)
to show a boxed lower-right key with node types and sorted relations only. Removed
the circuit/node-border key, graph counts and styling notes. Gold uses RESEARCH FOCUS.
The supplied [paper figure](../figures/paper_pngs/himalayan-salt-harmonized-islands-readable.png)
was the visual reference; graph payloads and graph borders remain unchanged.
Reconciled architecture, modules, decisions, workflows, health and index.

Both Node export and presentation suites passed. Native Chrome fixture composition
produced one 6000×4549 PNG, visually checked for the two-column legend and divider.
The harness still substitutes bitmap decoding and deterministic encoding/frame
callbacks; actual OS downloads/native Blob decoding were not tested. HTML copies
match, embedded graph hashes are unchanged, wiki links/catalog/metadata pass and
prior log history is preserved. No extraction or research artifacts regenerated.

## [2026-12-18] update | Overlay the shorter legend without extending graph height

Changed `drawExportLegend`/`exportPng` in both [viewer copies](../pipeline/network_cytoscape.html):
removed footer space, preserved exact graph PNG width/height, and pasted a shorter
two-column legend over the lower-right corner. The proportional key fits within
32% width and 28% height with a 1.5% short-side margin; row spacing is tighter.
Reconciled architecture, modules, decisions, workflows, health and index.

Both Node suites passed, including tall/narrow/wide images, a 13-relation key,
overlay bounds, unchanged dimensions/state, failure cleanup and one download.
Native Chrome fixture rendering with 13 relations produced one 6000×3333 PNG,
matching its graph raster exactly; visually checked overlay size and placement.
The fixture still substitutes bitmap decoding and deterministic encoding/frame
callbacks; real OS downloads and native Blob decoding remain untested. The legend
can obscure graph content beneath its opaque box, as expected for an overlay.
Payload hashes, HTML parity, wiki links/catalog/metadata, append-only log and
whitespace checks pass. No research artifacts were regenerated.

## [2026-12-18] update | Unified salt view and matching thematic presentation

Updated both [Cytoscape viewers](../pipeline/network_cytoscape.html). The Paper view
selector’s SALT_COMMODITY entry now uses the final Salt + neighbours selection/design;
removed the older ranked salt-layer branch and duplicate salt buttons. Rupshu-Tso
Kar and Governance retain their `buildPaperView` selections and share salt’s
zoom-aware sizing, collision spacing, bold labels and faded visible context.
Filters preserve theme emphasis; fitting restores base styling first to avoid
cumulative zoom shrinkage. Degree presentation returns to Main graph. Export
preserves each presentation and uses the same compact overlaid legend/full dimensions.
Reconciled architecture, modules, decisions, workflows, health and index.

Both Node suites passed, including actual-payload theme membership/switching,
filter refresh, data/position restoration and exports for both new presentation
modes. Headless Chrome on the full viewer passed all three selections and reset:
43 salt nodes/63 links; 48 Rupshu-Tso Kar nodes/49 links; 96 Governance nodes/75 links.
Each theme generated an 800×438 legend canvas before proportional overlay scaling.
Browser inspection confirmed presentation modes and styles without startup errors.
Actual OS downloads and native Blob bitmap decoding were not retested.
Graph payload hashes are unchanged and both HTML copies match. Wiki link/catalog/
metadata, append-only log and whitespace checks passed; no research artifacts or
extraction were regenerated.

## [2026-12-18] correction | Preserve the Salt layer in the unified salt view

Corrects the preceding consolidation and the neighbour-only 43-node listing: the
implementation had replaced the ranked Salt layer rather than merging it.
Restored `buildPaperView`’s original SALT_COMMODITY ranking rules and combined its
node/link sets with the salt-neighbour selection in `showPresentation` in both
[viewer copies](../pipeline/network_cytoscape.html). Existing presentation and
overlaid legend styling are retained. Reconciled architecture, modules, decisions,
workflows, health and index; prior log entries remain unchanged.

Both Node suites passed. The presentation check freezes the restored original
75 layer link IDs and asserts the exact union: Salt layer 63 nodes/75 links,
neighbours 43 nodes/63 links, combined 74 nodes/98 links before user filters.
This restores 31 additional nodes and 35 links over neighbour-only emphasis.
Theme switching, filter refresh, original positions/data and export checks pass.
HTML copies match and graph payload hashes are unchanged. Wiki link/catalog/
metadata and whitespace checks pass. Browser rendering/downloads were not repeated
for this membership fix; no extraction or generated research artifacts changed.

## [2026-12-18] update | Six merged-salt category corrections

Applied the user’s categories in [graph rules](../pipeline/graph_rules.py) and
[normalization keep rules](../pipeline/entity_normalization_rules.csv): Shamma
GROUP; Korzok/Thugje monasteries CONCEPT; Azem, Suraj Sen, Tsering Samphel PERSON.
`rebuild_graph.self_check` covers stale input types. `RETAINED_CONTEXT_ENTITIES`
retains the reviewed monastery nodes through Concept leaf pruning. Both
[Cytoscape copies](../pipeline/network_cytoscape.html) use `saltLayerSelectionType`
to preserve selection roles independently of the corrected display categories.
The presentation regression freezes relation triples rather than generated edge
IDs and confirms the full merged 74-node/98-link selection and all six types.

Rebuilt graph, validated evidence, and refreshed normalization/general-network
analysis and recall audit. Final four viewer payloads preserve exactly the same
1362 node IDs and 1508 relation triples, all original weights/confidence/evidence/
source-label provenance, and all other node types. Frozen normalization type and
validation references are unchanged. Both Node viewer suites pass; source/outputs
Cytoscape copies match. No extraction or paid service ran.

The expensive salt-analysis refresh was interrupted before writing outputs.
Stored salt-specific reports remain stale for these six edits (new health H13);
static figures also remain stale (H09). Browser/download checks were not repeated.
Reconciled architecture, data models, modules, decisions, workflows, health and
index; wiki links, metadata/catalog, whitespace and append-only log checks pass.

## [2026-12-18] update | Four Rupshu-Tso Kar category corrections

Applied assistant commissioner of Nyoma PERSON; pastoral and forest products for
goods required by the pastoralists and peasants COMMODITY; Tibetan government
CONCEPT; wool of the pastoralists COMMODITY, in [graph rules](../pipeline/graph_rules.py)
and [normalization keep rules](../pipeline/entity_normalization_rules.csv).
`rebuild_graph.classify_entity` now applies matching reviewed canonical/explicit
override decisions before group-keyword heuristics, covering the office title
and commodity phrases containing pastoralists/peasants. Self-checks test stale
GROUP inputs; viewer assertions check all four stored types and focused presence.

Rebuild, evidence validation, normalization/general-network analyses and recall
audit passed. Both Node presentation/export suites passed. All four viewer
payloads retain exactly 1362 nodes/1508 relation triples, all other types, and
original weights/confidence/evidence/source-label provenance. Frozen references
are unchanged. All three underlying view selections are identical before/after;
Rupshu remains 48 nodes/49 links and merged salt remains 74 nodes/98 links.

Reconciled data models, modules, decisions, workflows, health H13 and index.
Wiki links/catalog/metadata, matching Cytoscape copies, append-only log and
whitespace checks passed. No extraction/paid services or browser checks ran.
Static figures and salt-specific analysis reports were not regenerated and
remain flagged stale in H09/H13.

## [2026-12-19] update | Classify all monasteries as Groups

The user’s all-monastery instruction supersedes the earlier monastery Concept
corrections. Updated [graph overrides/keywords](../pipeline/graph_rules.py) and
[normalization keep rules](../pipeline/entity_normalization_rules.csv) for all six
current monastery-labelled nodes: Korzok, Thugje, Lhagong, monastery of 'l'ashi
lhunpo, monasteries, and until the re-establishment of the Tibetan monasteries
in India. Four previously Concept nodes change to GROUP; two were already GROUP.
Removed the obsolete Concept leaf retention exemption. Classifier self-check
covers a new monastery label; viewer tests require all six stored groups.
`saltLayerSelectionType` preserves the original layer’s selection roles.

Rebuilt graph and refreshed validation, normalization/general-network analyses
and recall audit. Both Node presentation/export suites pass. Four viewer payloads
preserve all 1362 node IDs/1508 relation triples, all other types, weights,
confidence, evidence and source-label provenance; all monastery fills are purple
GROUP colours. Frozen references are unchanged. Exact before/after checks retain
all three theme selections and the merged salt 74-node/98-link focus.

Reconciled architecture, data models, modules, decisions, workflows, health and
index. Wiki links/catalog/metadata, matching Cytoscape copies, whitespace and
append-only log checks pass. Static figures and salt-specific reports remain
stale (H09/H13); browser rendering was not repeated. No extraction or paid service ran.


## [2026-12-20] query | Refresh graph and verify HNR abstract numbers

At the user's request, ran the full [Makefile graph target](../Makefile): graph
rebuild, evidence validation, normalization analysis, general-network analysis,
full salt analysis and salt recall audit. No extraction/paid service ran.
Read the 20 extraction datasets and counted 19 retained source IDs. Independently
recomputed all six graph views, exact unweighted LCC betweenness rankings and
salt-removal component counts; checked these against the refreshed reports.
Current abstract corrections are recorded in
[decisions](decisions.md#abstract-verification-after-full-refresh-2026-12-20).

Updated decisions, workflows, modules, health and index; resolved H13 for this
snapshot. H04/H09/U06/H10 remain open: separate corpus/citation reports and static
figures were not refreshed, two mapped corpus texts remain unavailable, and
historical relation semantics were not independently revalidated. The conference
LaTeX/PDF was not edited. Checked local wiki links, append-only log history,
current report consistency and whitespace; no new analysis code was introduced.


## [2026-12-20] update | Apply verified abstract counts and regenerate figures

At the user's request, applied the verified counts and qualifiers to the HNR
abstract LaTeX, compiled PDF and named abstract PDF. Archived the previous input
PDF. Clarified 20 processed datasets versus 19 retained sources, 1,508 cleaned
records and 1,254 pipeline-Validated records, commodity-specific centrality
leadership, fourth overall main-view rank, six tested views, unweighted LCC
betweenness and removal 115 to 130 (+15).

Executed both existing abstract figure builders. Input-hash assertions, all six
standard removal comparisons and all 119 commodity-removal checks pass; the
extended figure plots 20 nodes. Regenerated standard/extended charts, salt
neighbourhood, composite and whole-network exports, supporting CSVs and captions.
Updated HNR chart assets in PDF/SVG/PNG and switched LaTeX to vector PDF. Original
node positions in the first graph are preserved.

Verified three identical portrait A4 page sizes, one-inch page geometry, no
abstract word splitting, no LaTeX warnings, corrected PDF text and +15 chart/CSV
values, vector graph and chart, matching active abstract PDFs, local wiki links
and append-only log preservation. Updated decisions, modules, workflows, health
and index. H09 is resolved for abstract panels; unrelated documents/historical
figures, corpus/citation reports and historical relation semantics remain outside
this update. No pipeline implementation, extraction or paid service changed.


## [2026-12-20] update | Remove requested removal-chart annotations

Removed only the displayed selected-node subtitle and two footer notes from
`build_extended_commodity_removal.main`; regenerated the Research/HNR chart
PNG/SVG/PDFs and recompiled both active HNR abstract PDFs. Existing removal
assertions pass; validation input and complete removal CSV hashes are unchanged.
Checked absent annotations in vector exports and compiled page 3, retained +15
and baseline 115, identical portrait page sizes, three pages, and no LaTeX
warnings. Recorded the scope in decisions; calculation/source evidence and
separate caption metadata were not changed. No full analysis or extraction reran.


## [2026-12-21] query | Circuits of Salt full manuscript numerical audit

- Read current graph, validation, normalization, co-occurrence and analysis code;
  compared current source-extraction/configuration timestamps with the last graph build.
- Re-ran `analyze_network.main` and `analyze_salt.main` into temporary directories;
  all 19 CSV outputs match stored analyses after ignoring tied-row ordering.
  Independently checked six commodity betweenness rankings, all selected commodity
  metrics, category percentages, 30 empirical p-values, 973/56 topic counts,
  20/19/17 dataset/source/mapping scopes and manuscript table values.
- Updated external Circuits LaTeX/PDF, numerical audit and graph assets. Preserved
  Figure 3's 74 foreground positions; rebuilt the current 16-node/19-link case
  neighbourhood. Research code, graph data and stored reports/figures were unchanged.
- Updated decisions, health and index with the durable findings. H03/H04 stale
  Research writeups, H10 historical predicate concerns and U06 source mappings
  remain unresolved. No extraction service or paid API was invoked.


## [2026-12-21] correction | Circuits audit output-file count

The preceding Circuits audit entry should read 18 fresh CSV outputs (3 network,
15 salt), not 19. All 18 outputs agree with stored results after row-order
normalization. The 19 contributing source IDs are a separate, correct count.
