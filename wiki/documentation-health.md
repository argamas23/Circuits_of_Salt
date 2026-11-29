# Documentation health and open questions

Last verified: 2026-11-29. Status: specific discrepancies verified statically;
runtime, publication and historical conclusions remain unverified.

This register flags existing issues without modifying their source documents or
application behavior. Append resolutions with evidence when future authorized
work addresses them; retain uncertainty until checked. Dates/counts below are
inspection snapshots, not permanent project metrics. See [maintenance](maintenance.md).

## Confirmed stale documentation or contradictory contracts

| ID / status | Evidence and implication | Verification / resolution step |
| --- | --- | --- |
| H01 — outdated deletion description | [README](../README.md#common-commands) says remove a source and rebuild; [pipeline.main](../pipeline/pipeline.py) also prints rebuild wording. [delete_book/filter_graph_outputs](../pipeline/delete_source.py) instead deletes result directories and filters existing outputs. PDFs/TXT remain; validation/analysis stay stale, merged weights/evidence can survive, aggregate schema loses provenance fields. | Review a synthetic isolated removal before separately authorized code fixes. Do not rely on delete output as a complete research rebuild. |
| H02 — relation vocabularies disagree | README's 12-label active set matches [graph_rules.ALLOWED_RELATIONS](../pipeline/graph_rules.py), but [mapped_relation](../pipeline/rebuild_graph.py) uses a 13-label palette including `connects_to`; [extract_relations](../pipeline/extract_relations.py) accepts 17. Both viewers hardcode relation menus without `connects_to`. | Trace representative labels through extraction → rebuild → viewer before changing schema or documentation. [Data models](data-models.md) records the actual stage contracts. |
| H03 — stale conference metrics and legacy paths | [CONFERENCE_TABLES.md](../pipeline/outputs/research_writeup/CONFERENCE_TABLES.md) reports 999 validated nodes / 958 links; current [graph_diagnostics.csv](../pipeline/outputs/network_analysis/graph_diagnostics.csv) and [NETWORK_ANALYSIS.md](../pipeline/outputs/network_analysis/NETWORK_ANALYSIS.md) report 1,117 / 1,206. Conference tables and [claim ledger](../pipeline/outputs/research_writeup/CTR_CLAIM_GRAPH_LEDGER.md) still cite `Mine/outputs`; ledger checked 2026-08-21; its cited `References/CTR Report.pdf` is retained on this branch but its claim support was not rechecked. | Reconcile tables/LaTeX and claim examples with current assertion keys/source evidence before publication. Preserve the old snapshot until explicitly refreshed; row numbers are not stable IDs. |
| H04 — stale corpus/citation reports | [CORPUS_STATISTICS.md](../pipeline/outputs/corpus/CORPUS_STATISTICS.md) and [citation table](../pipeline/outputs/citations/citation_verification.csv) cover 1,475 edge rows; current [cleaned edges](../pipeline/outputs/cleaned_aggregated_edges.csv) and [validation](../pipeline/outputs/edge_validation.csv) have 1,511. `make graph` does not regenerate these reports. | After an authorized graph refresh, run/review separate corpus/citation workflows; do not align by old row IDs. Exact-stem corpus audit does not reuse validator aliases. |
| H05 — legacy legend helper root | [add_figure_legends.py](../figures/paper_pngs/add_figure_legends.py) sets `BASE` to `figures/paper_pngs`, then `REPO_ROOT = BASE.parents[2]`, which resolves above this repository, and constructs a legacy `Mine/outputs/paper_pngs` path. It falls back to local PNGs and overwrites them. Comment references missing `Mine/graph_rules.py`. | Inspect computed paths and preserve source images before any authorized use. Do not import as a harmless check: its file loop executes at import. |
| H06 — map source does not reproduce no-title filenames | [map builder](../figures/maps/build_himalayan_salt_trade_map.py) emits titled `himalayan_salt_trade_geography_conference.*`; stored map assets have `_no_title` filenames. Map places/routes are declared in code rather than extracted from graph. | Verify provenance of no-title versions before claiming exact figure reproducibility. Coordinate/route accuracy was not reviewed. |
| H07 — normalization scope needs stage qualification | README/report prose says OR phrases remain unchanged, but earlier [ENTITY_EXPANSIONS](../pipeline/graph_rules.py) explicitly expands `grain or dried apricots`. New [normalize_entity](../pipeline/normalize_entities.py) is more conservative. | Attribute the OR limitation to the new normalization stage, not the entire cleaning pipeline. Compare raw vs pre-stage assertions for publication examples. |

## Unverified assumptions and implementation limits

| ID / status | Evidence / uncertainty | Next useful check |
| --- | --- | --- |
| U01 — environment/reproducibility unverified | No manifest/lockfile/CI or dedicated test suite found. README lists packages not directly imported by current first-party source. Classification needs an existing entity JSON and rebuild needs existing viewer scaffolds. | Test a clean isolated checkout/environment separately; capture real supported versions only after it succeeds. |
| U02 — resume invalidation absent | [step_done](../pipeline/pipeline.py) checks completion/output readiness, not changed source, code or settings. Classification declares no checked outputs. | Review state/provenance after any changed input; design invalidation only in separately authorized application work. |
| U03 — service completion is not evidence completeness | [extract_entities.process_chunk](../pipeline/extract_entities.py) catches service errors and returns; [extract_triples_ollama](../pipeline/extract_relations.py) catches failures and returns no triples. Nonempty CSV/header can still satisfy orchestration readiness. | Review source-specific chunk/error coverage when extraction is actually run. No live service request was made here. |
| U04 — existing TLS override | [extract_entities.py](../pipeline/extract_entities.py) assigns the unverified default HTTPS context. Actual SDK transport behavior was not tested. | Review transport/certificate behavior in a separate security change; wiki integration leaves source untouched. |
| U05 — historical support not established by matching | [validation_category](../pipeline/validate_evidence.py) can accept phrase co-occurrence or old reference categories; [SALT_INTERPRETATION.md](../pipeline/outputs/salt_analysis/SALT_INTERPRETATION.md) includes template claims and flagged edges. | Close-read original passages and predicate direction before citing a claim. Never equate Validated with historically proven. |
| U06 — incomplete current-corpus coverage | Stored [NORMALIZATION_SENSITIVITY.md](../pipeline/outputs/NORMALIZATION_SENSITIVITY.md) reports 17/19 referenced sources available, with two missing; frozen reference acceptance can preserve earlier classifications. Local folders being present does not establish complete source mapping. | Compare required source IDs/aliases with available files, then review current-corpus recheck; do not silently reset the evidence baseline. |
| U07 — bibliography, rights and publication status unverified | [README citation](../README.md#citation) retains a DOI placeholder and notes differing rights. Existing related-work bibliography and manuscript PDF were not independently verified. | Confirm bibliographic records, release DOI, permissions and publication claims when doing release work. Never ingest restricted text into wiki. |
| U08 — provenance resolution has limits | `OriginalEdges` starts after legacy cleaning; `Books`/`Evidence` aggregate strings do not retain exact per-source weight allocation. Multiple result directories can contribute duplicate runs. | Return to per-source extraction and original documents for source-drop or edge-level historical claims. |
| U09 — generated report prose is not a checked conclusion | [analyze_salt.write_interpretation](../pipeline/analyze_salt.py) emits fixed superlative/robustness claims; [analyze_network.write_interpretation](../pipeline/analyze_network.py) asserts stable community structure in template text. | Check actual metrics and robustness outputs for the specific dataset before using generated interpretation. |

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

## Branch synchronization limits

- **H08 — retained legacy documentation and helper:** preserved Pipeline Report,
  Pipeline Presentation and Bibliography legend helper still refer to `Mine/` or
  old stage names. Use current Makefile and [workflows](workflows.md); reconcile
  historical documents only when their substantive claims are reviewed.
- **U10 — branch research not fully ingested:** [branch scope](branch-scope.md)
  catalogs preserved modules and documents. Inspect their actual sources before
  answering thesis or historical questions. Shared page counts and initial log
  entries describe the original Publish-Ready inspection, not this branch's entire inventory.
- **U11 — copied results are dated evidence:** outputs and normalization references
  were transferred together, without a graph rebuild or corpus check. Provision
  authorized source inputs and inspect reference acceptance before a separately
  requested regeneration; do not infer a new validation run from this migration.
