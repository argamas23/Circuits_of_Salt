# Implementation decisions and research constraints

Last verified: 2026-11-29. Status: observed implementation and explicit existing
documentation; motivations beyond those sources are not established.

Category decision verified: 2026-12-18 by explicit user instruction and rebuilt
viewer data; this does not reverify historical sources or older metric snapshots.

Merge-source review: 2026-12-18, available local passages inspected and three
PDF page images checked. The approved alias and Thakali groupings below were subsequently applied; other recommendations remain unapplied.

Abstract metrics verified: 2026-12-02 by CSV inspection and read-only graph
recomputation; see the dated section below.

Browser readability update verified: 2026-12-01 by automated sizing checks and
Chrome zoom/export execution; other decisions retain their existing status.

This records the current design, not new architecture proposals or reconstructed
author intent. See [architecture](architecture.md) and [data models](data-models.md).

| Observed choice | Source and consequence |
| --- | --- |
| Use one salt view and share its presentation design | `SALT_COMMODITY` combines the restored ranked Salt layer with Salt + neighbours, using a union of node/link IDs. The previous implementation accidentally replaced the layer; this is corrected. Duplicate salt controls remain removed. `showPresentation` uses the same zoom-aware labels, node sizing, faded context and collision spacing for Rupshu-Tso Kar and Governance, preserving their `buildPaperView` selections. All use the shared overlaid PNG legend and retain presentation positions during export. Actual embedded-data Node assertions verify membership, theme switching, restoration and data preservation. Verified 2026-12-18; see [workflows](workflows.md). |
| Embed the legend in the graph PNG | `drawExportLegend`/`exportPng` in the [Cytoscape viewer](../pipeline/network_cytoscape.html) overlay a shorter legend at the lower right of one PNG, preserving the graph’s exact width and height without new dependencies. This supersedes the companion-file implementation at the user’s request. The key fits within 32% of image width and 28% of height and can cover graph content underneath. The compact boxed legend follows the supplied paper figure: node types and sorted relations only, without the node-border key or explanatory notes. Entity colours reuse the visible key; relation entries use filtered graph data. Both HTML copies retain existing filenames and layout restoration. See [workflows](workflows.md) and U12 in [health](documentation-health.md). Verified 2026-12-18 by Node tests and native canvas composition; native bitmap decoding and real OS downloads remain untested. |
| User-reviewed salt-neighbour categories | `ENTITY_TYPE_OVERRIDES` in [graph_rules.py](../pipeline/graph_rules.py) and the government alias in [normalization rules](../pipeline/entity_normalization_rules.csv) preserve the requested node type corrections on rebuild, including Chinese authorities/government as `CONCEPT` and the desert as `LOCATION`. Government of Nepal is explicitly `CONCEPT` by user request; the requested People category uses the existing `PERSON` type. See [data models](data-models.md). Further requested corrections: Shamma `GROUP`; all monastery-labelled nodes `GROUP` (2026-12-19 supersedes Korzok/Thugje `CONCEPT`); Azem, Suraj Sen and Tsering Samphel `PERSON`. Matching normalization keep rules persist these decisions. Monastery groups no longer require the former Concept leaf retention exemption. Matching keep rules and singular/plural group keywords persist monastery classification. Salt layer selection roles are preserved separately from display types so this category correction cannot drop merged content. Subsequent Rupshu-Tso Kar corrections make assistant commissioner of Nyoma `PERSON`, pastoral/forest products and wool of the pastoralists `COMMODITY`, Tibetan government `CONCEPT`. Matching canonical/override decisions precede group-word heuristics in `classify_entity`. Concept-excluding analysis views change when nodes cross the `CONCEPT` boundary. |
| Files and subprocess stages | [pipeline.py](../pipeline/pipeline.py), [Makefile](../Makefile): independently inspectable stage outputs, resumable one-book runs, aggregation across all retained result CSVs. No transaction spans the whole run, no content-addressed cache. |
| Keep evidence alongside extraction | [extract_relations.main](../pipeline/extract_relations.py): snippets/confidence in CSV and detailed JSONL sidecar. Rebuild consumes the CSV, so not every sidecar evidence item enters the graph. |
| Focus selection on topics plus salt recall lane | `build_relevant_chunks` in [extract_relations](../pipeline/extract_relations.py): select anchor-pair or salt-term sentences. Research framing can bias which relations are examined; output is not an exhaustive corpus graph. |
| Stage-specific relation handling | [extract_relations](../pipeline/extract_relations.py), [graph_rules](../pipeline/graph_rules.py), [rebuild_graph.mapped_relation](../pipeline/rebuild_graph.py): extraction labels, cleaned palette and legacy patterns differ. Never infer cleaned schema from only one constant. |
| Domain-specific cleaning precedes new normalization | [rebuild_graph.main](../pipeline/rebuild_graph.py): legacy aliases/expansions, noise filtering, explicit Salt Industry India place-and-salt scope, and low-degree disconnected concept pruning shape the baseline. New normalization cannot recover already discarded distinctions. |
| Reviewed identity rules, fuzzy candidates for review only | [normalize_entities](../pipeline/normalize_entities.py), [rule table](../pipeline/entity_normalization_rules.csv): candidate similarity does not merge. Known commodity AND lists split, OR/unknown lists remain for review at this stage. Earlier explicit legacy expansions include exceptions. |
| Separate generic, Tibetan and Indian salt | [rule table](../pipeline/entity_normalization_rules.csv), [sensitivity report](../pipeline/outputs/NORMALIZATION_SENSITIVITY.md): Tibetan/rock/Himalayan salt group under Tibetan salt; Indian/refined salt under Indian salt. These are requested analytical groupings, not proven historical equivalence. `pooled_salt` is an alternative scenario. |
| Preserve old input types before pruning | [rebuild_graph.load_entity_types/preserve_input_types](../pipeline/rebuild_graph.py): append-only type reference prevents output-renamed labels from silently changing later input pruning. Old reference values can remain authoritative. |
| Preserve original assertions through normalization | [normalize_entities.normalize_edges](../pipeline/normalize_entities.py): `OriginalEdges` keeps pre-stage identities, evidence, weight and books. Splitting copies assertion weight; weight is not conserved economic volume. |
| Freeze acceptance for unchanged assertions in sensitivity | [normalize_entities.normalize_edges](../pipeline/normalize_entities.py), [analyze_normalization](../pipeline/analyze_normalization.py): exact-match references isolate identity effects from corpus-validation drift. Current-corpus rechecks are separate; controlled sensitivity is not fresh validation of all evidence. |
| Evidence retrieval is separated from interpretation | [validate_evidence](../pipeline/validate_evidence.py), [README](../README.md#validation-and-analysis): text or phrase-pair hits can label an edge Validated without checking its predicate. Human source review remains necessary. |
| Analyze an undirected projection | [analyze_salt.graph_from/node_metrics](../pipeline/analyze_salt.py): relation direction and multiplicity collapse into simple links; accepted weights sum. Degree counts neighbors; betweenness uses unweighted LCC paths, not measured route lengths. |
| Compare multiple acceptance/type/relation views | [analyze_network.main](../pipeline/analyze_network.py), [analyze_salt.main](../pipeline/analyze_salt.py): six graph views, Louvain seeds and null/source-drop checks expose some construction sensitivity. They do not measure omitted historical relationships or eliminate source bias. |
| Visual support uses a heuristic score | [rebuild_graph.edge_score/support](../pipeline/rebuild_graph.py): confidence, log weight, book count, endpoint degree and salt-focus bonus; strong/weak thresholds depend on group mean ±0.6 standard deviations. It is not a probability or validation status. |
| Keep presentation highlights readable as zoom changes | `showPresentation` and `updatePresentationScale` in the [Cytoscape viewer](../pipeline/network_cytoscape.html) compensate for zoom: labels at least 13 screen pixels, neighbouring nodes at least 14, salt at least 22. White label backgrounds and bold text distinguish the focus. Graph data stay unchanged; presentation PNG export retains current positions and styling. Sizes are visual emphasis, not centrality encodings. `spreadPresentationNodes` measures each node and its attached label as one block, and `findPresentationOffset` moves overlapping blocks into free space. Salt and high-degree nodes receive placement priority. Original highlighted positions are saved before presentation and restored on clear; zoom recalculation starts from that snapshot to prevent drift. Dragging during presentation moves only the dragged node, updates its saved position, then repacks; normal component dragging remains available outside presentation. Blocks may extend beyond the viewport at extreme zoom. See [health](documentation-health.md). |
| Preserve only marked interpretation notes | `preserve_editable_notes` in [network](../pipeline/analyze_network.py) and [salt](../pipeline/analyze_salt.py) modules: text between editable markers survives regenerated interpretation reports; other hand-edited report text can be overwritten. |
| Keep a Markdown-only project wiki | [llm-wiki.md](../llm-wiki.md), [AGENTS.md](../AGENTS.md): compile cross-linked knowledge in place, update index/log with changes. No raw-source copy, vector index, dependency, hook or runtime integration was needed. |

## Salt-neighbour merge review, 2026-12-18

Status: local source passages and current graph assertions inspected; selected
PDF images checked. The review itself made no graph changes. The user subsequently
approved q e tibetans -> tibetans, champas -> chang-pa, and the Thakali community,
trader and family labels -> thakali traders and family. These are now applied in
the [rule table](../pipeline/entity_normalization_rules.csv), including the existing
thakali merchants alias. The displayed label is **Thakali Traders and Family**.
The user subsequently also approved tibetan populations -> tibetans and category
changes placing Chinese authorities/government in `CONCEPT` and the desert in
`LOCATION`. This population grouping does not resolve the source-attribution
errors below. Other recommendations remain unapplied. Original assertions
retain their prior labels, roles and evidence; extraction records are unchanged. Evidence is bounded to the available sources, not external
historical corroboration. See [data models](data-models.md) and
[documentation health](documentation-health.md).

| Labels | Recommendation and source basis |
| --- | --- |
| q e tibetans / tibetans | Merge into tibetans. [Hedin volume II OCR](../corpus/CentralAsia_Tibet_Vol2.txt) contains an OCR-corrupted article before Tibetans; [PDF](../Books/CentralAsia_Tibet_Vol2.pdf), PDF page 588 / printed page 560, visually confirms the phrase. Both pre-merge q e tibetans assertions use this passage. This alias is now applied. |
| champas / chang-pa | Merge into chang-pa. [Ahmed](../corpus/salttrade_rupshutrek_ahmed.txt) quotes Drew's historical Champas spelling for salt collectors at Tso Kar, within an account identifying the Rupshu Changpas. [Rizvi](../corpus/Janet%20Rizvi%20-%20Ladakh.txt) identifies Rupshu's inhabitants as Chang-pa. The user approved this alias; the former review-only row in the current [rule table](../pipeline/entity_normalization_rules.csv) now applies the merge. |
| thakali traders / thakali families / thakalis | User-approved aggregation into thakali traders and family for this graph; displayed as Thakali Traders and Family. [Haimendorf](../corpus/Himalayan-Traders-Life-In-Highland-Nepal.txt), printed pages 183, 189-192 and 292-293, discusses merchants and households within the Thakali community. PDF page 217 / printed page 189 was visually checked for the household passage. Preserve merchant/household scope and the 1928 monopoly change in original assertions. These labels are not strict synonyms. |
| tibetan partners / tibetans | Optional community-level aggregation only. [Lecoq](../corpus/Salt_routes_and_barter_caravans_in_the_H.txt), printed page 43, describes Dolpo caravans bartering with Tibetan partners. The partner label denotes a role; the passage does not establish that these partners are Changpas or Purangbas. |
| tibetan changpas / chang-pa | Keep geographically distinguishable. [Ahmed](../corpus/salttrade_rupshutrek_ahmed.txt), printed page 33, explicitly distinguishes Tibetan suppliers from Changpas within Ladakh. A broad Changpa roll-up would be an analytical grouping that loses cross-border roles. |
| bhotias of panchsati and barthapale / bhotias | Keep the locality-specific subgroup. [Haimendorf](../corpus/Himalayan-Traders-Life-In-Highland-Nepal.txt), printed page 262, identifies their villages and caravan movement; the generic bhotias node pools several regions and sources. |
| chinese authorities / chinese government | Do not merge globally. The authorities node includes [Hedin volume I](../corpus/CentralAsia_Tibet_Vol1.txt) toll collection in East Turkestan as well as modern Nepal-Tibet regulation in [Haimendorf](../corpus/Himalayan-Traders-Life-In-Highland-Nepal.txt) and [Lecoq](../corpus/Salt_routes_and_barter_caravans_in_the_H.txt). [Ahmed](../corpus/salttrade_rupshutrek_ahmed.txt), printed page 46, describes modern government trucking in western Tibet. Separate historical regimes before any institutional grouping. |
| nomads / nomads of the lake area / traders / men | Resolve individual mentions, not whole-node aliases. [Lazcano](../corpus/Santiago_Lazcano.txt), printed page 78, distinguishes lake-area nomads from traders visiting from agricultural areas. Ahmed's salt-removing men are local Rupshu participants, whereas the current men node also pools unrelated people from other books. |
| the lake / salt lakes | Do not merge. Current [cleaned edges](../pipeline/outputs/cleaned_aggregated_edges.csv) pool singular and plural lake mentions from both Hedin volumes and Rizvi, including Tarim-linked lakes and Tibetan salt lakes. Identify locations separately before assigning canonical names. |
| consumers | Rename the source-specific role to middle-hill salt consumers rather than merging with humlis. [Humla study](../corpus/HUMLA_NEPAL.txt), printed page 44, distinguishes southern household buyers from travelling Humla traders. |
| newars / thakalis; humlis / purangbas / bhotias | Keep distinct. Haimendorf's printed pages 292-293 compare Newars and Thakalis as separate communities. The Humla study distinguishes Humla's mixed Hindu/Buddhist populations from Purang suppliers and southern customers. Broad ethnonyms, regional residents and trading roles should not become interchangeable aliases. |
| tarangpurians / tichurong people | Unresolved at source level. Their current assertions cite TransHimalayan_Traders_Fisher, whose original PDF/TXT is absent from the inspected local Books/corpus collections. Haimendorf describes Tichurong but does not establish equivalence of these two labels. Obtain Fisher's relevant passages before considering a village/region aggregation. |

Several apparent duplicates require assertion repair instead. The two original assertions labeled
tibetan populations, now projected onto tibetans by user request, cite Haimendorf's printed page 153 (PDF page 177,
visually checked), which attributes the salt monopoly to Thakalis of Tukche.
Reassign the salt-monopoly subject to that community after reviewing identity
granularity; do not preserve the separate assertion claiming a monopoly over
Tibet. The [volume I](../corpus/CentralAsia_Tibet_Vol1.txt) evidence attached to
shepherds trading salt describes predator-deterrent fires. Its water, desert and
lake salt passages describe salinity, not evidence of the current trade-like
or administrative predicates. Review/remove unsupported edges independently of
node deduplication; see H10 in [health](documentation-health.md).

Two compound nodes also need separate treatment: Rizvi's semi-luxuries like tea
and rice denotes two goods, while Lecoq's Jumla and Botechaur denotes two places.
Consider splitting these mentions with preserved provenance rather than treating
them as aliases. The grain-salt-rice circuit node is a thematic label; its current
evidence is an index-style cross-reference in the unavailable Fisher source,
so its salt trades_with edge remains unverified.

## Abstract number check, 2026-12-02

Status: read-only CSV inspection and in-memory graph recomputation; historical
source support was not independently revalidated. This is a dated snapshot.
The approved 2026-12-18 actor merges supersede these production counts and
centrality values; use the regenerated reports linked above for current metrics.

- [edge_validation.csv](../pipeline/outputs/edge_validation.csv) contains 1,511
  cleaned relation records: 1,256 Validated, 140 Probable and 115 Missing, with
  19 distinct nonempty `Books` identifiers. This verifies sources represented
  in the graph, not a separate claim that every work consulted entered it.
- `graph_from`/`lcc` in [analyze_salt.py](../pipeline/analyze_salt.py), using the
  existing category/relation/type filters, reproduce the stored
  [graph diagnostics](../pipeline/outputs/network_analysis/graph_diagnostics.csv):
  the validated projection has 1,117 nodes, 1,206 simple undirected links and
  115 components. Removing salt gives 131 components, an increase of 16.
- Exact unweighted LCC betweenness recomputation places salt first among
  commodities in all six analysis views. In the main validated view its value
  is 0.1879755694505842 and it ranks fourth among all nodes, not first overall.
  These values match [salt centrality](../pipeline/outputs/salt_analysis/salt_centrality.csv)
  and [removal](../pipeline/outputs/salt_analysis/salt_removal.csv).
- Abstracts should describe cleaned relation records separately from projected
  graph links. `Validated` is the pipeline category: `validation_category` in
  [validate_evidence.py](../pipeline/validate_evidence.py) accepts text/phrase
  matching or retained reference decisions, not independent predicate review.
  [deduplicate_topics.extract_topics_from_ner_file](../pipeline/deduplicate_topics.py)
  deduplicates NER categories; describing that stage as entity-category selection
  avoids implying a separate topic model. See H04/U05 in
  [documentation health](documentation-health.md).

Generated interpretation sentences such as salt's superlative centrality claim
are template text in code, not assertions that automatically prove themselves on
every new dataset. Verify the underlying tables before saving a research synthesis;
see [documentation health](documentation-health.md).

Related: [workflows](workflows.md), [maintenance](maintenance.md), [index](index.md).


## Abstract verification after full refresh, 2026-12-20

Status: runtime-verified full `make graph` run; raw extraction and independent
historical predicate verification were not rerun. This supersedes the older
abstract-number snapshot above for current graph metrics.

Twenty source-level `weighted_knowledge_graph.csv` extraction files were read;
19 distinct source IDs remain in the cleaned graph. `No_Greenery_Rupshu` has
an extraction file but contributes no retained cleaned relation record. The
current [validation table](../pipeline/outputs/edge_validation.csv) contains
1,508 cleaned directed relation records: 1,254 Validated, 139 Probable and
115 Missing. These records differ from simple undirected graph links.

The rebuilt [main validated projection](../pipeline/outputs/network_analysis/graph_diagnostics.csv)
contains 1,113 nodes, 1,201 links and 115 components. Refreshed
[salt removal](../pipeline/outputs/salt_analysis/salt_removal.csv) gives
130 components after removing salt, an increase of 15. Independent in-memory
recomputation agrees across all six views. Salt remains first among commodities
in exact unweighted largest-component betweenness in all six views, but ranks
fourth among all nodes in the main validated view (0.1720899506336589).
The current no-CONCEPT view gives betweenness 0.30451076060853827 and removal
83 to 95 components, superseding its previously stale salt-specific outputs.

The abstract should qualify the commodity ranking, use current relation counts
and 115 to 130 removal wording, and distinguish 20 processed datasets from 19
retained graph sources. `Validated` remains an automatic or retained-reference
pipeline category, not a new independent historical relation audit. Validator
source alias checks find 17 of 19 current corpus texts; `Gutenberg_EBook` and
`TransHimalayan_Traders_Fisher` remain unavailable under those mappings.
H13 is resolved by the full salt refresh. Static figures and the separate
corpus/citation reports were not regenerated; H09/H04 and source-attribution
concerns remain open. No conference LaTeX, PDF or static figure was changed.


## Abstract and figure corrections applied, 2026-12-20

Status: runtime-verified figure regeneration and conference LaTeX compilation.
The user requested applying the verified abstract corrections throughout its
current deliverables. Updated the [HNR LaTeX](../../Conferences/HNR_2027/main.tex),
[compiled abstract](../../Conferences/HNR_2027/main.pdf) and the named abstract PDF
in that folder: 20 processed source datasets, 19 retained graph sources,
1,508 cleaned records, 1,254 pipeline-Validated records, salt first among
commodities across six tested views and fourth overall in the main validated
view, and removal 115 to 130 components (+15). Betweenness wording now specifies
unweighted largest-component paths. The previous input PDF is archived locally.

Ran both existing figure builders: [standard panels](../figures/abstract_panels/build_abstract_figures.py)
and [extended removal](../figures/abstract_panels/build_extended_commodity_removal.py).
All five panel sets (PNG/SVG/PDF), supporting CSVs and captions now use the
refreshed graph. Builder assertions check the six standard removals and all
119 commodity removals; the extended display retains 20 selected commodities.
Copied the extended chart and its caption/data into the HNR Images folder;
LaTeX now embeds its vector PDF. The original-position graph is preserved.

Checked extracted PDF text, chart +15 labels, plotted CSV values, three portrait
A4 pages, unchanged one-inch page geometry, no abstract word splitting, vector
graph/removal chart and a clean LaTeX build. H09 is resolved for these abstract
panel exports; older unrelated figures, historical notes, separate corpus/
citation reports and the full-length Research submission were not rewritten.


## Chart annotation cleanup, 2026-12-20

Status: runtime-verified. At the user's request, removed the selected-node/rice/
blankets subtitle and both footer annotations from the extended commodity-removal
figure builder. Regenerated Research and HNR PNG/SVG/PDF chart assets and both
active HNR abstract PDFs. The title, baseline annotation, node labels, +15 salt
bar, calculation, selection, complete CSV and separate explanatory caption remain
unchanged. Existing builder assertions and input/data hashes pass; PDF/SVG text
checks confirm the unwanted annotations are absent. The abstract remains three
portrait A4 pages with unchanged page geometry and no LaTeX warnings.


## Circuits of Salt manuscript numerical audit, 2026-12-21

Last verified: 2026-12-21. Status: runtime-verified graph statistics and manuscript reconciliation; historical predicates are not independently verified.

Fresh `analyze_network.main` and `analyze_salt.main` runs used the current
[validation CSV](../pipeline/outputs/edge_validation.csv) with output directories
under `/tmp`. All 18 CSV outputs agree with the stored analyses after ignoring
row order (the top-degree removal table has tied-degree ordering differences).
No extraction service, graph-data modification or application-code change was made.
See the external manuscript's [numerical audit](../../Conferences/HNR_2027/Circuits_of_Salt_default/RESEARCH_NUMBER_AUDIT.md)
and [measured values](../../Conferences/HNR_2027/Circuits_of_Salt_default/research_numbers.json).

The current [topic inventory](../pipeline/unique_topics.txt) has 973 nonempty
unique categories and [selection](../pipeline/selected_topics.txt) has 56,
superseding the manuscript's 957/57. The 20 stored source-level extraction datasets
supply 19 retained source IDs (No_Greenery_Rupshu supplies no retained records).
Validator `load_corpus` resolves 17 of those IDs; Gutenberg_EBook and
TransHimalayan_Traders_Fisher remain unresolved. A differently named copy of the
former work exists, so mapping failure does not establish physical absence.

The manuscript's three tables and numerical prose now use current values,
including 1,508 relation records (1,254/139/115 evidence categories), 1,113 nodes,
1,201 links, 115 components and an 846-node largest component in the main
Validated projection. All six views, all seven original comparison commodities,
20 community seeds and 100 null draws per view were checked. Table 1 distinguishes
the local Himalayan Gazetteer original volume (1882) and reprint (1980), the
separate 1973 bibliographic reprint, and Mandi's 1920 original/1996 local reprint.

Figure 3 was reconciled in the manuscript only: current background, unchanged
74 foreground positions and 98 selected identities (91 Validated, 3 Probable,
4 Missing), with evidence categories disclosed. Figure 4 was rebuilt as a
Validated induced neighbourhood of Rupshu, Tso Kar, Rupshu nomads and Kharnak:
16 nodes, 19 undirected links from 20 relation records. The Research figure
originals were not overwritten. Figures 1/2/5 match their Research assets;
the timeline was compared with Singh et al. (2013), Figure 2, PDF page 4.

Related: [health](documentation-health.md#circuits-manuscript-audit-scope-2026-12-21),
[workflows](workflows.md), [data models](data-models.md).
