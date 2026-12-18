# Implementation decisions and research constraints

Last verified: 2026-11-29. Status: observed implementation and explicit existing
documentation; motivations beyond those sources are not established.

Abstract metrics verified: 2026-12-02 by CSV inspection and read-only graph
recomputation; see the dated section below.

Browser readability update verified: 2026-12-01 by automated sizing checks and
Chrome zoom/export execution; other decisions retain their existing status.

This records the current design, not new architecture proposals or reconstructed
author intent. See [architecture](architecture.md) and [data models](data-models.md).

| Observed choice | Source and consequence |
| --- | --- |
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

## Abstract number check, 2026-12-02

Status: read-only CSV inspection and in-memory graph recomputation; historical
source support was not independently revalidated. This is a dated snapshot.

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
