# Documentation health and open questions

Last verified: 2026-11-29. Status: specific discrepancies verified statically;
runtime, publication and historical conclusions remain unverified.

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
| H01 — outdated deletion description | [README](../README.md#common-commands) says remove a source and rebuild; [pipeline.main](../pipeline/pipeline.py) also prints rebuild wording. [delete_book/filter_graph_outputs](../pipeline/delete_source.py) instead deletes result directories and filters existing outputs. PDFs/TXT remain; validation/analysis stay stale, merged weights/evidence can survive, aggregate schema loses provenance fields. | Review a synthetic isolated removal before separately authorized code fixes. Do not rely on delete output as a complete research rebuild. |
| H02 — relation vocabularies disagree | README's 12-label active set matches [graph_rules.ALLOWED_RELATIONS](../pipeline/graph_rules.py), but [mapped_relation](../pipeline/rebuild_graph.py) uses a 13-label palette including `connects_to`; [extract_relations](../pipeline/extract_relations.py) accepts 17. Both viewers hardcode relation menus without `connects_to`. | Trace representative labels through extraction → rebuild → viewer before changing schema or documentation. [Data models](data-models.md) records the actual stage contracts. |
| H03 — stale conference metrics and legacy paths | [CONFERENCE_TABLES.md](../pipeline/outputs/research_writeup/CONFERENCE_TABLES.md) reports 999 validated nodes / 958 links; current [graph_diagnostics.csv](../pipeline/outputs/network_analysis/graph_diagnostics.csv) and [NETWORK_ANALYSIS.md](../pipeline/outputs/network_analysis/NETWORK_ANALYSIS.md) report 1,117 / 1,206. Conference tables and [claim ledger](../pipeline/outputs/research_writeup/CTR_CLAIM_GRAPH_LEDGER.md) still cite `Mine/outputs`; ledger checked 2026-08-21 and cites an absent `References/CTR Report.pdf`. | Reconcile tables/LaTeX and claim examples with current assertion keys/source evidence before publication. Preserve the old snapshot until explicitly refreshed; row numbers are not stable IDs. |
| H04 — stale corpus/citation reports | [CORPUS_STATISTICS.md](../pipeline/outputs/corpus/CORPUS_STATISTICS.md) and [citation table](../pipeline/outputs/citations/citation_verification.csv) cover 1,475 edge rows; current [cleaned edges](../pipeline/outputs/cleaned_aggregated_edges.csv) and [validation](../pipeline/outputs/edge_validation.csv) have 1,511 (recounted 2026-12-02), with 1,256 classified Validated and 19 represented source IDs. `make graph` does not regenerate these reports. | After an authorized graph refresh, run/review separate corpus/citation workflows; do not align by old row IDs. Exact-stem corpus audit does not reuse validator aliases. |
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
