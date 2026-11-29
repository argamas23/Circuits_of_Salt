# Architecture

Last verified: 2026-11-29. Status: verified by source inspection; no pipeline or browser run.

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
| [Bibliography/](../Bibliography/), [References/](../References/) | Preserved branch research and legacy figure sources; see [branch scope](branch-scope.md). |
| `Mine/` | Migrated to pipeline/; no tracked application remains at this path. References in older reports are flagged in [health](documentation-health.md). |
| [wiki/](index.md), [AGENTS.md](../AGENTS.md) | Derived knowledge and maintenance schema; not part of runtime execution. |

The README also mentions an optional `bibliography/`; no such directory was found
in this checkout. Preserved branch material is cataloged in [branch scope](branch-scope.md).
No dependency manifest, dedicated test suite or CI configuration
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
viewer generator. It does not update hardcoded menus or legends. The viewers
show cleaned extraction data, without a `ValidationCategory` filter; their strength
labels are heuristic visual scores, not evidence verification. Components of size
two or less are hidden by default. Their directed arrows differ from the
undirected projections used in analysis; see [data models](data-models.md).

Related: [modules](modules.md), [implementation decisions](decisions.md),
[documentation health](documentation-health.md).
