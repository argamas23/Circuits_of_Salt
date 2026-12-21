# Documentation health and open questions

Last verified: 2026-11-29. Status: specific discrepancies verified statically;
runtime, publication and historical conclusions remain unverified.

Category correction reconciliation: 2026-12-18, rebuilt viewer/data checks and
analysis refresh; the subsequent Shamma/monastery/person corrections refreshed
graph, validation and general analysis, while salt-specific reports remain stale (H13); static figure type encodings remain stale as recorded in H09. Subsequent approved actor merges also changed graph topology; those figures remain stale.

Merge-source review: 2026-12-18, local passages and selected PDF images inspected;
H10 and U11 record source-attribution errors and unresolved identity scope.

Diagram-specific reconciliation: 2026-12-01, source-inspected; prior entries
retain their original verification scope.

Abstract number reconciliation: 2026-12-02, CSV counts and exact in-memory
centrality/removal checks; no source-text revalidation. See
[decisions](decisions.md#abstract-number-check-2026-12-02).

Browser presentation sizing checked: 2026-12-01 with Node regression checks and
Chrome zoom/PNG rendering. This does not verify historical content.

This register flags existing issues without modifying their source documents or
application behavior. Append resolutions with evidence when future authorized
work addresses them; retain uncertainty until checked. Dates/counts below are
inspection snapshots, not permanent project metrics. See [maintenance](maintenance.md).

## Confirmed stale documentation or contradictory contracts

| ID / status | Evidence and implication | Verification / resolution step |
| --- | --- | --- |
| H09 — static figure types stale after category corrections (2026-12-18) | Successive user-reviewed salt-view node types changed through [graph rules](../pipeline/graph_rules.py), followed by the approved actor merges in [normalization rules](../pipeline/entity_normalization_rules.csv); the four HTML viewers and cleaned/validated data were refreshed. Static figure identities, type encodings and topology predate these merges. Stored [salt neighbourhood](../figures/abstract_panels/salt_neighbourhood.svg) and composite exports predate these corrections. `salt_panel` in [build_abstract_figures.py](../figures/abstract_panels/build_abstract_figures.py) uses stored type to choose positions, colours and shapes. | Regenerate and visually inspect abstract exports when requested for publication. Until then use the updated HTML viewers for current categories; older figures and dated reports do not establish current type assignments. |
| H10 — salt-neighbour assertion errors confirmed in local passages (2026-12-18) | [Cleaned edges](../pipeline/outputs/cleaned_aggregated_edges.csv) now assigns to tibetans the two monopoly assertions originally labeled tibetan populations, following the user-approved population merge. [Haimendorf](../corpus/Himalayan-Traders-Life-In-Highland-Nepal.txt), printed page 153 / PDF page 177 (image checked), names Thakalis of Tukche as the salt monopolists; it does not establish a monopoly over Tibet. The shepherds/salt evidence in [Hedin volume I](../corpus/CentralAsia_Tibet_Vol1.txt) concerns predator-deterrent fires. The same volume's lake/water/desert passages describe salinity without establishing the graph's current administrative or trade-like predicates. | In a separately authorized correction, review original assertions, repair the salt-monopoly subject and remove unsupported predicates; the user-approved Tibetan populations alias preserves these unresolved errors under tibetans and does not correct their source attribution. Recheck Newars/salt separately: its attached general barter passage does not identify Newars as that transaction's participants. See the [merge review](decisions.md#salt-neighbour-merge-review-2026-12-18). No graph changes were made during this review. |
| H01 — outdated deletion description | [README](../README.md#common-commands) says remove a source and rebuild; [pipeline.main](../pipeline/pipeline.py) also prints rebuild wording. [delete_book/filter_graph_outputs](../pipeline/delete_source.py) instead deletes result directories and filters existing outputs. PDFs/TXT remain; validation/analysis stay stale, merged weights/evidence can survive, aggregate schema loses provenance fields. | Review a synthetic isolated removal before separately authorized code fixes. Do not rely on delete output as a complete research rebuild. |
| H02 — relation vocabularies disagree | README's 12-label active set matches [graph_rules.ALLOWED_RELATIONS](../pipeline/graph_rules.py), but [mapped_relation](../pipeline/rebuild_graph.py) uses a 13-label palette including `connects_to`; [extract_relations](../pipeline/extract_relations.py) accepts 17. Both viewers hardcode relation menus without `connects_to`. | Trace representative labels through extraction → rebuild → viewer before changing schema or documentation. [Data models](data-models.md) records the actual stage contracts. |
| H03 — stale conference metrics and legacy paths | [CONFERENCE_TABLES.md](../pipeline/outputs/research_writeup/CONFERENCE_TABLES.md) reports 999 validated nodes / 958 links; current [graph_diagnostics.csv](../pipeline/outputs/network_analysis/graph_diagnostics.csv) and [NETWORK_ANALYSIS.md](../pipeline/outputs/network_analysis/NETWORK_ANALYSIS.md) report 1,113 / 1,201 after the latest approved 2026-12-18 population merge. Conference tables and [claim ledger](../pipeline/outputs/research_writeup/CTR_CLAIM_GRAPH_LEDGER.md) still cite `Mine/outputs`; ledger checked 2026-08-21 and cites an absent `References/CTR Report.pdf`. | Reconcile tables/LaTeX and claim examples with current assertion keys/source evidence before publication. Preserve the old snapshot until explicitly refreshed; row numbers are not stable IDs. |
| H04 — stale corpus/citation reports | [CORPUS_STATISTICS.md](../pipeline/outputs/corpus/CORPUS_STATISTICS.md) and [citation table](../pipeline/outputs/citations/citation_verification.csv) cover 1,475 edge rows; current [cleaned edges](../pipeline/outputs/cleaned_aggregated_edges.csv) and [validation](../pipeline/outputs/edge_validation.csv) have 1,508 after the approved 2026-12-18 actor merges, with 1,254 classified Validated and 19 represented source IDs. Original assertion acceptance weights were preserved; merged row counts changed. `make graph` does not regenerate these reports. | After an authorized graph refresh, run/review separate corpus/citation workflows; do not align by old row IDs. Exact-stem corpus audit does not reuse validator aliases. |
| H05 — legacy legend helper root | [add_figure_legends.py](../figures/paper_pngs/add_figure_legends.py) sets `BASE` to `figures/paper_pngs`, then `REPO_ROOT = BASE.parents[2]`, which resolves above this repository, and constructs a legacy `Mine/outputs/paper_pngs` path. It falls back to local PNGs and overwrites them. Comment references missing `Mine/graph_rules.py`. | Inspect computed paths and preserve source images before any authorized use. Do not import as a harmless check: its file loop executes at import. |
| H06 — map source does not reproduce no-title filenames | [map builder](../figures/maps/build_himalayan_salt_trade_map.py) emits titled `himalayan_salt_trade_geography_conference.*`; stored map assets have `_no_title` filenames. Map places/routes are declared in code rather than extracted from graph. | Verify provenance of no-title versions before claiming exact figure reproducibility. Coordinate/route accuracy was not reviewed. |
| H07 — normalization scope needs stage qualification | README/report prose says OR phrases remain unchanged, but earlier [ENTITY_EXPANSIONS](../pipeline/graph_rules.py) explicitly expands `grain or dried apricots`. New [normalize_entity](../pipeline/normalize_entities.py) is more conservative. | Attribute the OR limitation to the new normalization stage, not the entire cleaning pipeline. Compare raw vs pre-stage assertions for publication examples. |
| H08 — partially resolved; conference architecture remains a conceptual overview (2026-12-01) | [Conference PDF](../figures/Pipeline_Architecture_conference.pdf) and matching SVG/PNG now correct the NER input, OCR wording, cleaning/normalization and manual feedback; the user retains “Topic Modelling” and “Refined Themes” as conceptual labels. The original comparison and subsequent correction are recorded in [architecture](architecture.md#conference-architecture-diagram-alignment). | The user's requested scope preserves the four-stage overview; salt sentence selection, detailed config dependencies and validation/analysis remain omitted. Do not present it as an exhaustive execution diagram or proof of edge validation. |

## Unverified assumptions and implementation limits

| ID / status | Evidence / uncertainty | Next useful check |
| --- | --- | --- |
| U01 — environment/reproducibility unverified | Initial inspection found no manifest/lockfile/CI or dedicated test suite. The isolated [presentation check](../pipeline/tests/cytoscape_presentation.cjs) added 2026-12-01 tests viewer styling only. README lists packages not directly imported by current first-party source. Classification needs an existing entity JSON and rebuild needs existing viewer scaffolds. | Test a clean isolated checkout/environment separately; capture real supported versions only after it succeeds. |
| U02 — resume invalidation absent | [step_done](../pipeline/pipeline.py) checks completion/output readiness, not changed source, code or settings. Classification declares no checked outputs. | Review state/provenance after any changed input; design invalidation only in separately authorized application work. |
| U03 — service completion is not evidence completeness | [extract_entities.process_chunk](../pipeline/extract_entities.py) catches service errors and returns; [extract_triples_ollama](../pipeline/extract_relations.py) catches failures and returns no triples. Nonempty CSV/header can still satisfy orchestration readiness. | Review source-specific chunk/error coverage when extraction is actually run. No live service request was made here. |
| U04 — existing TLS override | [extract_entities.py](../pipeline/extract_entities.py) assigns the unverified default HTTPS context. Actual SDK transport behavior was not tested. | Review transport/certificate behavior in a separate security change; wiki integration leaves source untouched. |
| U05 — historical support not established by matching | [validation_category](../pipeline/validate_evidence.py) can accept phrase co-occurrence or old reference categories; [SALT_INTERPRETATION.md](../pipeline/outputs/salt_analysis/SALT_INTERPRETATION.md) includes template claims and flagged edges. | Close-read original passages and predicate direction before citing a claim. Never equate Validated with historically proven. |
| U06 — incomplete current-corpus coverage | Stored [NORMALIZATION_SENSITIVITY.md](../pipeline/outputs/NORMALIZATION_SENSITIVITY.md) reports 17/19 referenced sources available, with two missing; frozen reference acceptance can preserve earlier classifications. Local folders being present does not establish complete source mapping. | Compare required source IDs/aliases with available files, then review current-corpus recheck; do not silently reset the evidence baseline. |
| U07 — bibliography, rights and publication status unverified | [README citation](../README.md#citation) retains a DOI placeholder and notes differing rights. Existing related-work bibliography and manuscript PDF were not independently verified. | Confirm bibliographic records, release DOI, permissions and publication claims when doing release work. Never ingest restricted text into wiki. |
| U08 — provenance resolution has limits | `OriginalEdges` starts after legacy cleaning; `Books`/`Evidence` aggregate strings do not retain exact per-source weight allocation. Multiple result directories can contribute duplicate runs. | Return to per-source extraction and original documents for source-drop or edge-level historical claims. |
| U09 — generated report prose is not a checked conclusion | [analyze_salt.write_interpretation](../pipeline/analyze_salt.py) emits fixed superlative/robustness claims; [analyze_network.write_interpretation](../pipeline/analyze_network.py) asserts stable community structure in template text. | Check actual metrics and robustness outputs for the specific dataset before using generated interpretation. |
| U10 — presentation crowding and viewport limits | Earlier label-only placement detached some names from their points. On 2026-12-01, `spreadPresentationNodes`/`findPresentationOffset` in the [Cytoscape viewer](../pipeline/network_cytoscape.html) replaced that with node-and-label block spacing, maintaining attached labels and saving/restoring original positions. Node regression checks cover block separation and restoration. The layout does not constrain all highlighted blocks to the viewport. | Inspect final screenshot/export framing, especially at extreme zoom or with many highlighted nodes: whole blocks can extend beyond the viewport. Background faded nodes and edge crossings are not avoided by foreground block packing. |
| U11 — alias versus aggregation scope unresolved (2026-12-18) | The [merge review](decisions.md#salt-neighbour-merge-review-2026-12-18) supports q e tibetans and champas as alias corrections, while merchant/household/community labels have different scopes. Generic men, traders, nomads and lake nodes pool unrelated mentions. TransHimalayan_Traders_Fisher is absent locally, limiting the Tarangpurians/Tichurong and circuit review. | The user subsequently approved the q e tibetans and champas aliases, the tibetan populations -> tibetans grouping, and the Thakali aggregation into Thakali Traders and Family; these are applied in the normalization rules, with original labels preserved. Other recommendations remain unapplied. Obtain the missing source, resolve generic mentions by individual source/geography, and distinguish historic from modern Chinese authorities before further merges. |
| U12 — multi-file PNG download restriction superseded (2026-12-18) | **Resolved for current implementation:** [exportPng/drawExportLegend](../pipeline/network_cytoscape.html) now overlay a compact node-type/relation legend on the graph and trigger one PNG download. Node checks verify one click and composition; native Chrome canvas rendering verifies the combined PNG. The earlier companion export and manual link have been removed. | Native Blob bitmap decoding and actual OS downloads remain untested. All three themes share this export path; Node checks cover their presentation exports. Verify the single combined PNG in the user’s browser before publication; no extraction or graph rebuild is needed. |

## Scope of this inspection

Read the complete [LLM Wiki specification](../llm-wiki.md), README, Makefile,
all 22 first-party Python modules, shared rules/configuration, viewer scaffolds
and CSS, and existing Markdown research reports. Inspected stored CSV schemas
and selected report/table consistency. Did not read credential files, private
configuration stores, bulk historical source text, all binary publications/images
or bundled minified third-party implementations. No data-changing pipeline
commands were run. This is architecture documentation, not a full correctness,
security or historical audit.

Related: [dependencies](dependencies.md), [decisions](decisions.md), [workflows](workflows.md), [index](index.md).

H13 — **Outdated salt-specific reports after category corrections (2026-12-18).**
The [viewer](../pipeline/network_cytoscape.html), cleaned/validated graph,
normalization/general-network analyses and recall audit use the subsequent
Rupshu corrections (assistant commissioner of Nyoma PERSON; pastoral/forest
products and wool of the pastoralists COMMODITY; Tibetan government CONCEPT),
as well as Shamma GROUP,
all monastery-labelled nodes GROUP (2026-12-19 supersedes the earlier
Korzok/Thugje Concept categories), and Azem/Suraj Sen/Tsering Samphel PERSON.
The expensive `analyze_salt.main` refresh was interrupted before output writes.
Stored [salt metrics](../pipeline/outputs/salt_analysis/SALT_METRICS.md) and
[salt interpretation](../pipeline/outputs/salt_analysis/SALT_INTERPRETATION.md)
therefore predate these edits, particularly affecting Concept-excluding views.
Verification step: rerun `python3 pipeline/analyze_salt.py` and review its
regenerated reports before citing those metrics for the current taxonomy.

Salt-view merge correction verified 2026-12-18: the earlier UI consolidation
incorrectly replaced the ranked Salt layer with neighbour-only emphasis.
`buildPaperView`/`showPresentation` in the [viewer](../pipeline/network_cytoscape.html)
now preserve both selections by union. The unfiltered focus has 74 nodes/98 links;
the earlier 43-node list describes neighbours only. Node regression checks assert
the original 75 layer relation identities and exact merged membership in both copies.
The later six type corrections retain the same 74-node/98-link selection via
`saltLayerSelectionType`. Since 2026-12-19 all monastery-labelled nodes are
GROUP and the obsolete `RETAINED_CONTEXT_ENTITIES` exemption is removed. Browser
rendering was not repeated for this membership correction; shared presentation
and export behavior retain their earlier verification scope.


## H13 resolution and abstract recheck, 2026-12-20

Status: runtime-verified `make graph` completed, including the full salt analysis
and final salt-recall audit. **H13 is resolved for this snapshot.** Earlier H13
paragraphs describe the prior stale state and are retained as history.
See [current abstract verification](decisions.md#abstract-verification-after-full-refresh-2026-12-20)
for counts and independently recomputed rankings. Current salt-specific reports
now reflect the reviewed category changes. H09 static figures, H04 separate
corpus/citation reports, U06 source coverage and H10 predicate/source-attribution
concerns remain unresolved. No historical assertions were repaired in this run.


## H09 abstract-panel resolution, 2026-12-20

Status: both abstract figure builders executed successfully against the refreshed
validation and salt-analysis data. **H09 is resolved for the abstract_panels
exports**: standard and extended removal charts, salt neighbourhood, composite
and whole-network overview were regenerated in PNG/SVG/PDF, with supporting
data and captions. The HNR abstract embeds the current +15 vector removal chart
and uses the verified counts/ranking qualifiers. See
[applied abstract corrections](decisions.md#abstract-and-figure-corrections-applied-2026-12-20).
Prior H09 descriptions remain as historical snapshots. Unrelated old figures,
H03 older tables/claim ledger, H04 corpus/citation reports, U06 source coverage
and H10 historical predicate concerns are not resolved by these document edits.


## Circuits manuscript audit scope, 2026-12-21

Last verified: 2026-12-21. Status: manuscript numerical corrections runtime-verified;
H03 legacy writeup tables and H04 separate corpus/citation reports remain stale.

The [Circuits numerical audit](../../Conferences/HNR_2027/Circuits_of_Salt_default/RESEARCH_NUMBER_AUDIT.md)
reconciles the manuscript with fresh analyses. It does not refresh the old
[conference tables](../pipeline/outputs/research_writeup/CONFERENCE_TABLES.md),
[claim ledger](../pipeline/outputs/research_writeup/CTR_CLAIM_GRAPH_LEDGER.md),
corpus/citation reports, or Research figure originals. H10 and U05 concerns about
predicate direction and historical attribution remain open; automated evidence
categories are not a full historical verification. U06 remains open for two
unresolved corpus source IDs. Source edition differences are stated explicitly
rather than silently changing the supplied bibliography.

The manuscript now states the empirical null's actual sampling scheme:
100 draws with replacement from non-salt commodities, add-one upper-tail p=1/101
for the five reported comparisons in each of six views. This does not establish
that salt exceeds every commodity on every metric, nor every node type in
brokerage. Salt's independently recomputed betweenness rank is first among
commodities in all six views and fourth overall in the main Validated view.

See [audit decision](decisions.md#circuits-of-salt-manuscript-numerical-audit-2026-12-21)
for source links and the exact snapshot scope.
