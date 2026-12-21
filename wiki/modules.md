# Modules and source map


Full graph refresh verified: 2026-12-20. All six `make graph` stages completed,
including the previously stale salt-specific analysis and recall audit. See
[abstract verification](decisions.md#abstract-verification-after-full-refresh-2026-12-20)
and [H13 resolution](documentation-health.md#h13-resolution-and-abstract-recheck-2026-12-20).
No extraction, paid service, static figure or separate corpus/citation refresh ran.
Earlier dated stale-report statements below are historical snapshots.

Last verified: 2026-11-29. Status: source-inspected; module execution not tested.

All-monastery GROUP correction verified: 2026-12-19 by rebuild and four-viewer
payload assertions. `GROUP_KEYWORDS` includes monastery/monasteries; matching
overrides and canonical keep rules cover all six existing monastery-labelled
nodes. Classifier self-check includes a new monastery label with stale Concept
input; presentation regression asserts every existing monastery is GROUP.

Rupshu-Tso Kar category corrections verified 2026-12-18: assistant commissioner
of Nyoma PERSON; pastoral/forest products and wool of the pastoralists COMMODITY;
Tibetan government CONCEPT. `classify_entity` gives matching canonical/override
decisions precedence over group-word heuristics. Rebuild/self-check and both
viewer regressions pass; all three view selections are unchanged.

Six additional category corrections verified 2026-12-18: Shamma is GROUP; Korzok/
Thugje monasteries initially CONCEPT (superseded by GROUP on 2026-12-19);
Azem, Suraj Sen and Tsering Samphel PERSON. `rebuild_graph.self_check` tests stale
input types. The obsolete monastery Concept retention exemption was removed.
`saltLayerSelectionType`
retains the layer’s original selection roles while displayed categories change,
and membership assertions still require the full 74-node/98-link union.

Category correction checked: 2026-12-18 by rebuild and assertions across all four
viewer payloads. `rebuild_graph.self_check` exercises the reviewed neighbour
types against stale input types and checks canonical-type agreement. Other
module contracts retain their previous verification scope; see
[data models](data-models.md) and [workflows](workflows.md).

Subsequent checks on the same date cover chinese authorities/government as
`CONCEPT`, the desert as `LOCATION`, and normalization of tibetan populations
into tibetans. The original source-attribution issue remains documented in
[health](documentation-health.md).

Merge checks: 2026-12-18. `normalize_entities.self_check` covers approved actor
aliases, canonical `GROUP` types, unchanged legacy scenarios and preserved
Tibetan Changpa/Tarali distinctions. `rebuild_graph.main` uses the requested
Thakali display name while retaining lowercase IDs. Before/after assertions
check exact endpoint projection, aggregated weights and original provenance.

Unified salt/thematic presentation checked: 2026-12-18 by actual-payload Node checks.
`showPresentation`/`applyFilters` reuse salt-neighbour styles for Rupshu-Tso Kar and
Governance while retaining their selected node/edge sets; salt has one selector entry
combining the restored ranked layer and neighbour sets. Node assertions freeze the
original 75 layer links and verify exact union membership (74 nodes/98 links).

Browser presentation sizing verified: 2026-12-01, automated Node checks and
headless Chrome zoom/export checks; other modules retain their earlier scope.

Embedded PNG legend export verified: 2026-12-18 by Node regression checks and
native Chrome canvas composition/PNG rendering with deterministic harness callbacks.
The fixture substitutes canvas reuse for bitmap decoding; native Blob decoding
and operating-system downloads were not exercised.

This is the first-party Python inventory. Paths link to implementations; symbol
names locate the relevant behavior without brittle line numbers. Data contracts
are in [data models](data-models.md), invocation sequences in [workflows](workflows.md).

## Extraction and orchestration

| Source | Responsibilities and notable symbols | Inputs / consumers |
| --- | --- | --- |
| [pipeline.py](../pipeline/pipeline.py) | `main`, `run_step`, `step_done`, `latest_results_dir`, `run_command`; one-book extraction, resumability, aggregate refresh or delete dispatch. | Makefile `run`, `delete`, `delete-preview`; executes stage scripts. |
| [extract_text.py](../pipeline/extract_text.py) | `pdf_to_text`, `ocr_page`; embedded text, Tesseract fallback below 20 characters/page at 300 DPI. | PDF → corpus TXT; orchestrator. |
| [extract_entities.py](../pipeline/extract_entities.py) | `load_api_key`, `process_chunk`, `safe_write`; paragraph-based UTF-8 chunking at roughly 190 KiB, TextRazor entities/topics, category-grouped text. Client initializes at import time. | Corpus → NER text; topics/co-occurrence/classification read it. |
| [deduplicate_topics.py](../pipeline/deduplicate_topics.py) | `extract_topics_from_ner_file`, `load_existing_topics`, `save_topics_to_file`; unions slash-prefixed categories into sorted topic file. | NER → shared unique_topics.txt; not the API's scored prose topic labels. |
| [extract_cooccurrences.py](../pipeline/extract_cooccurrences.py) | `parse_ner_file`, `aggregate_cooccurrences`; first-word buckets, longest phrase first, punctuation-stripped word matching in ±50-word windows. Writes counts and first context. | NER/corpus/selected topics → anchor report; relation extraction. `all_topics` is loaded but does not restrict `all_entities`. |
| [extract_relations.py](../pipeline/extract_relations.py) | `build_relevant_chunks`, `parse_ollama_json`, `extract_triples_ollama`, `main`; anchor-pair OR salt-term sentence selection, roughly 3,000-character chunks, threaded Ollama calls, recovered JSON and ordered aggregation. | Corpus/co-occurrences/selected topics → weighted CSV and evidence/error JSONL. Rebuild consumes CSV, not sidecars. |

## Graph, evidence and research

| Source | Responsibilities and notable symbols | Inputs / consumers |
| --- | --- | --- |
| [graph_rules.py](../pipeline/graph_rules.py) | Shared path/focus constants, vocabularies, entity aliases/expansions/type overrides, pruning terms, relation patterns and colors. | Rebuild, extraction salt lane, validator alias matching and recall audit. No single relation set controls every consumer. |
| [classify_entities.py](../pipeline/classify_entities.py) | `build_ner_lookup`, `resolve_type`, `normalize_confidence`, `main`; aggregate NER, manual rules, conditional type corrections, timestamped backup, atomic entity JSON replacement, correction log and review CSV. | All NER and existing cleaned entity JSON → corrected types for rebuild. `--dry-run` avoids writes. Review CSV edits are not automatically imported. |
| [rebuild_graph.py](../pipeline/rebuild_graph.py) | `mapped_relation`, `classify_entity`, `is_noise`, `preserve_input_types`, `edge_score`, `replace_html_data`, `main`; source scoping, legacy handling, aggregation, pruning, normalization, rendering payloads. | All per-source CSVs/types/rules → cleaned tables, HTML, review and normalization outputs. |
| [normalize_entities.py](../pipeline/normalize_entities.py) | `load_rules`, `canonical`, `normalize_entity`, `normalize_rows`, `entity_inventory`, `normalize_edges`, `self_check`; reviewed aliases/types, commodity list splitting, original assertions, inventories/context retrieval/reference matching. | Rebuild calls normalization; salt analysis and sensitivity reuse row normalization; rule CSV loaded at import. |
| [validate_evidence.py](../pipeline/validate_evidence.py) | `load_corpus`, `evidence_found`, `phrase_pair_found`, `term_pair_found`, `validation_category`, `main`; original-assertion validation, optional frozen category, per-category weights. | Cleaned edges + corpus/reference metadata → edge_validation.csv; shared with normalization and sensitivity. |
| [analyze_normalization.py](../pipeline/analyze_normalization.py) | `main`; four entity scenarios × two evidence views; checks production graph equivalence, exports current-corpus recheck separately. | Normalization baseline and validated production graph → sensitivity CSVs/report. |
| [analyze_network.py](../pipeline/analyze_network.py) | `diagnostics`, `community_rows`, `write_report`, `write_interpretation`; six graph views and multi-seed Louvain summaries. | Validated edges → network_analysis; shares salt module's `graph_from`. |
| [analyze_salt.py](../pipeline/analyze_salt.py) | `graph_from`, `node_metrics`, `removal_effect`, `source_drop_rows`, `salt_label_permutation`, `salt_community_rows`, `salt_brokerage_paths`; salt centrality, comparison/null/removal/community/evidence outputs. | Validated edges → salt_analysis; common graph projection for network, sensitivity and abstract figures. |
| [audit_salt_recall.py](../pipeline/audit_salt_recall.py) | `research_sentences`, `sentence_matches`, `main`; keyword circuit sentence selection and evidence/node coverage. | Corpus + cleaned edges → audit and summary CSVs; not restricted to validated edges. |
| [audit_corpus.py](../pipeline/audit_corpus.py) | `corpus_rows`, `write_report`, `write_dh_related_work`; exact-stem source statistics and generated literature note. | Validated edges + matching TXT/PDF files → corpus reports and DH related work; does not reuse validator corpus aliases. |
| [verify_citations.py](../pipeline/verify_citations.py) | `pdf_for`, `page_texts`, `find_pages`, `verify`; one-indexed embedded-text PDF page hits and token-overlap candidates. | Validated table + PDFs → citations CSV/report; no OCR fallback here. |
| [delete_source.py](../pipeline/delete_source.py) | `result_dirs_for`, `delete_book`, `filter_graph_outputs`; remove matching result directories then filter embedded HTML data and rewrite reduced graph/entity tables. | Delete CLI/orchestrator; does not invoke rebuild or validation/analysis. See [health](documentation-health.md). |

## Figures and browser source

| Source | Responsibility / limitations |
| --- | --- |
| [build_abstract_figures.py](../figures/abstract_panels/build_abstract_figures.py) | Reuses `analyze_salt.graph_from`; `salt_panel`, `removal_panel`, `overview_positions`, `save`; validated salt neighborhood, removal, whole graph and composite figures in PNG/SVG/PDF, supporting CSVs/caption. Checks input hashes and removal consistency. |
| [build_extended_commodity_removal.py](../figures/abstract_panels/build_extended_commodity_removal.py) | Reuses abstract figure helpers; independent removal for all commodity nodes. Plots degree ≥4 plus rice/blankets, excludes Tibetan/Indian salt groups from display only. Assertions assume certain nodes exist. |
| [build_himalayan_salt_trade_map.py](../figures/maps/build_himalayan_salt_trade_map.py) | `xy`, `clipped`, `draw_geojson`, `main`; manually declared places/routes/zones, optional local GeoJSON background, PNG/PDF/SVG. Not generated from graph coordinates. |
| [add_figure_legends.py](../figures/paper_pngs/add_figure_legends.py) | `font`, `add_legend`; Pillow legend overlay, copies legacy source PNGs if found, otherwise rewrites PNGs in place. Executes its file loop at import. Legacy root calculation needs review before use. |
| [vis viewer](../pipeline/network_visualization.html), [Cytoscape viewer](../pipeline/network_cytoscape.html), [CSS](../pipeline/network_visualization.css) | Embedded graph data, event handlers and styling. Cytoscape `buildPaperView`, `runLayout`, `exportPng`, `stepComponentDrag`; `showPresentation`/`updatePresentationScale` keep highlighted nodes and labels readable on zoom; `spreadPresentationNodes`/`findPresentationOffset` move each highlighted node together with its attached label as a collision-free block. `presentationPositions` preserves the original layout for zoom recalculation and `clearHighlight` restoration. The [output copy](../pipeline/outputs/network_cytoscape.html) carries the same behavior. See [architecture](architecture.md). |
| [cytoscape_presentation.cjs](../pipeline/tests/cytoscape_presentation.cjs) | Node assert checks against both viewer files using bundled Cytoscape: presentation membership (including actual embedded-data salt/Rupshu/Governance selections and theme/filter switching), minimum screen sizes, node/label block collision geometry, no cumulative zoom drift, original-position restoration and unchanged data. No external dependencies or research pipeline execution. |
| [cytoscape_export.cjs](../pipeline/tests/cytoscape_export.cjs) | Checks `drawExportLegend`/`exportPng` in both Cytoscape copies: one PNG download, overlay geometry and unchanged output dimensions for narrow/wide/tall graphs and a 13-relation key, compact two-column node-type/relation key including connects_to, reused entity palette, research focus, omitted circuit key/notes, hidden-element exclusion, Blob URL/bitmap cleanup, decode/encoding failure cleanup and restored data/positions, including Rupshu/Governance presentation exports. Browser APIs are mocked; native canvas composition was checked separately. |

Bundled third-party JS under [pipeline/lib/](../pipeline/lib/) is a runtime asset,
not project-authored logic. Legacy Ladakh HTML/JS/XML under
[results/Ladakh/](../pipeline/results/Ladakh/) is retained extraction/exploration
material, not invoked by the present orchestrator. No first-party `.py` files
were found outside the 18 pipeline and four figure modules listed above.

Related: [dependencies](dependencies.md), [decisions](decisions.md), [index](index.md).


## Figure-builder execution check, 2026-12-20

The existing standard and extended abstract figure builders executed successfully
against the refreshed graph, without implementation changes. Standard removal
checks and all 119 commodity-removal assertions pass; the extended selection
contains 20 plotted nodes. PNG/SVG/PDF exports and supporting CSV/caption files
were refreshed. See [applied abstract corrections](decisions.md#abstract-and-figure-corrections-applied-2026-12-20).
