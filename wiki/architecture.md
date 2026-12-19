# Architecture

Last verified: 2026-11-29. Status: verified by source inspection; no pipeline or browser run.

Conference diagram comparison verified: 2026-12-01 by source inspection and PDF
rendering; no pipeline execution. Other sections retain their verification date.

## Purpose and boundaries

The project builds a source-derived Himalayan trade relation graph to investigate
salt's position in commodity, social and governance circuits. It is a collection
of Python command-line scripts and static HTML/JavaScript viewers. There is no
repository-defined web server, database, ORM, REST API or application router in
the inspected first-party sources. Files are the interfaces between stages.
See [dependencies](dependencies.md) for the two extraction service boundaries.

## Repository map

| Location | Role and authority |
| --- | --- |
| [Makefile](../Makefile), [README](../README.md) | Command entry points and existing user documentation. Prefer Makefile/source when prose differs. |
| `Books/`, `corpus/` | Local PDF inputs and extracted text; ignored by [.gitignore](../.gitignore). Present locally, availability varies by checkout. Wiki ingestion does not copy their contents. |
| [pipeline/](../pipeline/) | Extraction, shared rules, normalization, validation, analysis and source-removal scripts. |
| [pipeline/results/](../pipeline/results/) | Per-source extraction records, evidence sidecars, errors and optional resume state; also legacy exploratory artifacts. |
| [pipeline/outputs/](../pipeline/outputs/) | Aggregated graph, evidence views, review queues, preserved references, generated reports and viewer copies. Not all files are disposable caches. |
| [figures/](../figures/) | Maps, network panels, paper figures, assets and four figure-building scripts. |
| [Submissions/](../Submissions/) | Existing publication PDF; not an executable module or verified specification. |
| `Mine/` | Local legacy remnants; no Python source found there in this inspection. References in older reports are flagged in [health](documentation-health.md). |
| [wiki/](index.md), [AGENTS.md](../AGENTS.md) | Derived knowledge and maintenance schema; not part of runtime execution. |

The README also mentions an optional `bibliography/`; no such directory was found
in this checkout. No dependency manifest, dedicated test suite or CI configuration
was found in the repository inventory. Some modules have embedded self-checks.

## Main data flow

```text
Books/<book>.pdf
  -> extract_text -> corpus/<book>.txt
  -> extract_entities (TextRazor) -> results/<source>/ner_results.txt
  -> deduplicate_topics -> unique_topics.txt
  -> extract_cooccurrences (+ selected_topics.txt) -> entity_cooccurrences.txt
  -> extract_relations (Ollama llama3) -> weighted_knowledge_graph.csv + JSONL

all results/**/weighted_knowledge_graph.csv + current entity types + graph rules
  -> rebuild_graph -> normalize_edges (+ reviewed normalization rules/references)
  -> cleaned_aggregated_edges.csv + cleaned_entities.json + browser payloads
  -> validate_evidence -> edge_validation.csv
  -> analyze_normalization -> controlled sensitivity and current-corpus recheck
  -> analyze_network / analyze_salt -> metrics and interpretation reports
  -> audit_salt_recall -> sentence coverage audit (reads cleaned graph)

separate workflows:
  audit_corpus / verify_citations -> corpus / page candidate reports
  figure builders -> publication assets
```

Source: [pipeline.py](../pipeline/pipeline.py), especially `run_step` and `main`;
[Makefile](../Makefile); [rebuild_graph.py](../pipeline/rebuild_graph.py) `main`;
[normalize_entities.py](../pipeline/normalize_entities.py) `normalize_edges`.

## Conference architecture diagram alignment

[Pipeline_Architecture_conference.pdf](../figures/Pipeline_Architecture_conference.pdf)
matches the broad extraction, selection, relation and viewer workflow, but is not
an exact execution diagram. The original version reviewed on 2026-12-01 had the
following differences from source:

- `extract_text.pdf_to_text` extracts embedded text with conditional Tesseract OCR;
  it does not implement general corpus normalization or OCR error repair.
- The diagram's corpus-to-topic-modeling arrow should originate at NER output.
  `deduplicate_topics.extract_topics_from_ner_file` collects slash-prefixed entity
  categories, not the separate scored topic labels emitted by
  `extract_entities.process_chunk`. This is category deduplication, not a separate
  historical theme model. Selection is an existing `selected_topics.txt` input;
  `pipeline.main` does not pause for manual filtering.
- The co-occurrence window is correctly shown as ±50 words. Relation extraction
  also reads corpus sentences directly: `extract_relations.build_relevant_chunks`
  selects anchor-pair matches OR salt-term matches, then Ollama extracts triples.
- Between per-source triples and the browser graph, `rebuild_graph.main`
  aggregates all result CSVs, maps relations, filters noise, prunes and calls
  `normalize_entities.normalize_edges`. Aliases/type decisions are applied here
  as well as separate NER-based correction; config does not feed only the latter.
- `classify_entities.main` corrects an existing `cleaned_entities.json` before
  rebuilding. The diagram's review loop is a human workflow: review CSV edits
  are not automatically imported. A clean first run needs an existing entity
  JSON for this stage; it does not classify directly from new triples alone.
- `pipeline.main` refreshes HTML during rebuild, then runs evidence validation,
  normalization sensitivity, network/salt analysis and salt recall auditing.
  These branches are omitted from the diagram; the browser is not filtered to
  validated edges. See [data models](data-models.md) and
  [documentation health](documentation-health.md) H08.

Sources: [text extraction](../pipeline/extract_text.py),
[NER](../pipeline/extract_entities.py),
[category deduplication](../pipeline/deduplicate_topics.py),
[co-occurrence](../pipeline/extract_cooccurrences.py),
[relation extraction](../pipeline/extract_relations.py),
[classification](../pipeline/classify_entities.py),
[rebuild](../pipeline/rebuild_graph.py),
[normalization](../pipeline/normalize_entities.py),
[orchestrator](../pipeline/pipeline.py).

The figure was subsequently corrected on 2026-12-01 in its
[SVG source](../figures/Pipeline_Architecture_conference.svg), with matching
[PNG](../figures/Pipeline_Architecture_conference.png) and PDF exports. It now shows
the user-requested heading “Topic Modelling” for NER category deduplication,
with the blue connector labelled “Refined Themes”, selected entity categories, text extraction with
OCR fallback, cleaning/normalization and manual feedback. The four-stage layout
is preserved as a conceptual overview. Detailed salt sentence selection,
configuration dependencies and validation/analysis branches remain outside its
scope; the figure does not establish that browser edges are validated. Exports
were checked visually and PDF labels inspected; application code was unchanged.

## Execution and persistence

The orchestrator chooses the most recently modified exact or timestamped results
directory for the book stem. New directories get a timestamp. Steps record
completion in `.pipeline_state.json`; a stage with declared outputs skips only
when marked completed and all those outputs are nonempty. Input content, code,
model and settings are not fingerprinted. Classification declares no output files
for this check and requires an existing entity JSON. Aggregate rebuild,
validation, normalization sensitivity, network/salt analysis and recall audit run
on every normal invocation, even when extraction stages resume-skip.

Most extraction subprocesses use literal `python3`; aggregate commands use
`sys.executable`. Make's `PYTHON` therefore does not select every child interpreter.
Failures stop orchestration through `run_command`, but service scripts can catch
their own errors and produce incomplete outputs. See [workflows](workflows.md).

## Static viewers

[network_visualization.html](../pipeline/network_visualization.html) uses bundled
vis-network. [network_cytoscape.html](../pipeline/network_cytoscape.html) renders
with Cytoscape and uses a hidden vis-network instance to compute its initial
layout. Both parse embedded JSON script elements `graph-nodes-data` and
`graph-edges-data`, use the shared [stylesheet](../pipeline/network_visualization.css),
and offer filters/search and neighborhood highlighting. Cytoscape adds paper
views, presentation highlighting, component dragging and PNG export.

`rebuild_graph.main` updates embedded payloads in existing HTML, copies CSS and
bundled JS to outputs, and uses the pipeline Cytoscape file as the source for its
output copy. Existing HTML scaffolds must exist; rebuilding is not a complete
viewer generator. It does not update hardcoded menus or on-screen legends. The viewers
show cleaned extraction data, without a `ValidationCategory` filter; their strength
labels are heuristic visual scores, not evidence verification. Components of size
two or less are hidden by default. Their directed arrows differ from the
undirected projections used in analysis; see [data models](data-models.md).

The Cytoscape Paper view selector unifies Salt layer and Salt + neighbours into
one salt-neighbour presentation (`SALT_COMMODITY`). `applyFilters` selects the
presentation mode rather than hiding other themes; `showPresentation` emphasizes
the union of salt and its neighbours with the restored ranked Salt layer, or
the existing `buildPaperView` Rupshu/Governance sets, over faded filtered context.
The combined salt focus preserves every node/link from both original selections.
`saltLayerSelectionType` keeps the original selection roles for Shamma and the
monastery nodes when their user-reviewed display categories change; this does
not override their stored types.
Theme changes and reset restore prior presentation positions/styles. This is UI
state; embedded graph payloads remain unchanged. Verified 2026-12-18 by Node checks.

PNG export update verified: 2026-12-18. `exportPng` in the Cytoscape source and
output copy calls `drawExportLegend`, decodes the graph PNG with `createImageBitmap`
and draws both onto a browser canvas. Output dimensions exactly match the graph
PNG; the legend overlays the lower-right corner rather than extending the canvas.
The legend preserves its aspect ratio within 32% of image width and 28% of height,
with a margin of 1.5% of the shorter image side. Existing filenames are retained.
The compact bordered key at the lower right contains node types and relations
only; relation keys derive from the filtered graph and entity colours reuse the
on-screen legend. Circuit keys and explanatory notes are omitted. No graph payload, service or dependency changes are required;
see [workflows](workflows.md) for verification and limitations.

Related: [modules](modules.md), [implementation decisions](decisions.md),
[documentation health](documentation-health.md).
