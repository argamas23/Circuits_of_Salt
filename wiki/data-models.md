# Data models and contracts

Last verified: 2026-11-29. Status: writer/reader source and stored headers inspected;
historical meaning and regeneration not independently verified.

Category correction verified: 2026-12-18 by rebuild, embedded-data assertions
and viewer regression checks; unrelated contracts retain their earlier scope.

Approved merges verified: 2026-12-18 by exact before/after endpoint projection,
weight/evidence/provenance checks and rebuilt viewer payloads.

Persistence is TXT, CSV, JSON/JSONL and embedded HTML JSON; no database migration
layer exists. Follow writer code when stored legacy data has a smaller schema.
See [modules](modules.md) for the producers and [decisions](decisions.md) for limits.

## Source identity and extraction

The PDF filename stem identifies corpus text. Result folders can append
`_YYYYMMDD_HHMMSS`; [rebuild_graph.book_name](../pipeline/rebuild_graph.py) removes
that suffix to assign `Books`. Multiple result directories with the same stem
are all read by rebuild, so multiple runs may contribute to aggregate weights.
The orchestrator selects one latest directory for resuming, not for aggregation.

| Artifact | Contract and reader |
| --- | --- |
| Corpus TXT | [extract_text.pdf_to_text](../pipeline/extract_text.py) joins page text with blank lines; no page IDs are stored. Citation lookup rereads PDFs. |
| NER TXT | [extract_entities.process_chunk](../pipeline/extract_entities.py) emits chunk headers, slash-prefixed Freebase categories, entity relevance/confidence lines and scored Topics. Parsed by co-occurrence and classifier modules. |
| Topic TXT | [selected_topics.txt](../pipeline/selected_topics.txt) is curated category anchors; [unique_topics.txt](../pipeline/unique_topics.txt) is the accumulated sorted category list. |
| Co-occurrence TXT | [extract_cooccurrences.main](../pipeline/extract_cooccurrences.py) writes `Anchor Entity:`, bracketed category, example context and `↳` entity/count lines. `extract_relations.load_anchor_pairs` consumes it. |
| Per-source graph CSV | [extract_relations.main](../pipeline/extract_relations.py) writes `Source,Relation,Target,Weight,Evidence,Confidence`. Lowercase endpoints; weight counts repeated accepted triples; evidence joins up to three snippets with a spaced pipe delimiter; confidence is their mean. Legacy CSVs may contain only the first four columns. |
| Evidence JSONL | One record per evidence item: `subject,relation,object,weight,confidence,evidence_sentence,chunk_index`. Weight repeats aggregate triple count. Error JSONL has `chunk_index,error,response`; do not ingest raw payloads into wiki. |
| Resume JSON | [pipeline.save_state](../pipeline/pipeline.py) writes a top-level `steps` mapping to `completed`, not input hashes or a complete run manifest. |

LLM confidence range and verbatim evidence are requested in the prompt, but the
writer does not clamp confidence or require nonempty evidence. These are not
guaranteed input-validation properties.

## Entity and relation models

Five types are used: `PERSON`, `GROUP`, `LOCATION`, `COMMODITY`, `CONCEPT`.
The user-reviewed salt-neighbour categories are explicit in
`ENTITY_TYPE_OVERRIDES` in [graph_rules.py](../pipeline/graph_rules.py):
government of nepal (and its nepal government alias) is `CONCEPT`;
tarangpurians, thakalis, purangbas, newars and tibetan populations are `GROUP`;
jang bahadur rana and ma bufang are `PERSON`. Subsequent requested corrections
make chinese authorities and chinese government `CONCEPT`, and the desert
`LOCATION`. Further merged-view corrections make Shamma `GROUP`, Korzok monastery
and Thugje monastery initially `CONCEPT`, and Azem, Suraj Sen and Tsering Samphel `PERSON`.
The 2026-12-19 instruction supersedes the monastery categories: every current
monastery-labelled node is `GROUP`, including Korzok, Thugje, Lhagong, monastery
of 'l'ashi lhunpo and the two generic monastery labels. Matching overrides and
canonical keep rules persist the decision; singular/plural monastery keywords
classify future unreviewed monastery labels as groups.
These six have matching `keep` normalization records and explicit type overrides.
Further Rupshu-Tso Kar corrections (2026-12-18) make assistant commissioner of
nyoma `PERSON`, pastoral and forest products for goods required by the pastoralists
and peasants and wool of the pastoralists `COMMODITY`, and tibetan government
`CONCEPT`, with matching keep rules and overrides. `classify_entity` applies
reviewed canonical types when an explicit override is present before group-keyword
heuristics; occupation/group words inside these labels no longer override the
reviewed category. All four changes preserve node/link identities and selections.
The earlier `RETAINED_CONTEXT_ENTITIES` exemption is removed: monastery groups
are not subject to disconnected Concept leaf pruning.
The alias row in
[normalization rules](../pipeline/entity_normalization_rules.csv) also assigns
government of nepal to `CONCEPT`, consistent with `CANONICAL_TYPES` in
[normalize_entities.py](../pipeline/normalize_entities.py). These are requested
research classifications, not independent historical verification. See
[decisions](decisions.md) and [health](documentation-health.md).

[cleaned_entities.json](../pipeline/outputs/cleaned_entities.json) is an array;
the rebuild writer emits `entity,type,circuit,confidence`. Its confidence is 1.0
for salt-component nodes and 0.8 otherwise, not calibrated NER certainty.
The classifier can add `source` and `relevance`, but rebuild rewrites the schema.

[entity_normalization_rules.csv](../pipeline/entity_normalization_rules.csv)
has `Alias,CanonicalEntities,Type,Action,Reason`; actions are `merge`, `keep`,
`review`. `load_rules` validates unique normalized aliases, nonempty fields,
single canonical targets, allowed actions and consistent canonical types.
Lexical keys use NFKC, lowercase, normalized typography and whitespace.
Known explicit AND lists can produce multiple endpoints; cross-products inherit
the original assertion weight, and resulting self-loops are omitted.

Approved actor merges in that table map q e tibetans and tibetan populations to
tibetans, and champas to chang-pa. Thakali traders, families and thakalis map to the `GROUP` canonical ID
`thakali traders and family`; the existing thakali merchants alias follows that
grouping. `rebuild_graph.main` displays it as **Thakali Traders and Family**,
while IDs and CSV endpoints retain the normal lowercase convention. Original
assertions preserve the merchant/household/community wording and source evidence.
The Tibetan population merge is a user-requested grouping; it does not resolve
the monopoly subject/predicate errors flagged in [health](documentation-health.md).
Tibetan Changpas and Tarali traders remain separate. See the applied subset of
the [merge review](decisions.md#salt-neighbour-merge-review-2026-12-18).

Relation vocabularies differ by stage:

- [extract_relations.ALLOWED_RELATIONS](../pipeline/extract_relations.py) permits
  17 labels, including `exchanges_for`, `regulates`, `connects_to`,
  `migrates_through`, `administers`.
- [graph_rules.ALLOWED_RELATIONS](../pipeline/graph_rules.py) declares 12 labels:
  `trades_with`, `extracts_from`, `taxes`, `licenses`, `controls`, `governs`,
  `supplies`, `depends_on`, `transports_via`, `monopolizes`, `disputes`, `negotiates_with`.
- Rebuild's actual `mapped_relation` accepts the 13 keys in
  `EDGE_COLOR_BY_RELATION` (the 12 plus `connects_to`) or the first matching
  ordered `RELATION_PATTERNS` entry; legacy fallback uses `LEGACY_RELATION_ALIASES`.
  Extraction labels are therefore not guaranteed to survive into the cleaned graph.

## Aggregated edges and provenance

[rebuild_graph.main](../pipeline/rebuild_graph.py) writes
[cleaned_aggregated_edges.csv](../pipeline/outputs/cleaned_aggregated_edges.csv):

| Fields | Meaning |
| --- | --- |
| `Source,Target,MappedRelation` | Canonical directed assertion key. |
| `Circuit` | Heuristic research circuit assignment. |
| `Weight,Confidence,Score` | Sum of assertion weights, maximum contributing confidence, visual ranking heuristic. |
| `RawRelations` | Current writer emits mapped edge label here; the name does not guarantee raw verbs. |
| `SourceType,TargetType` | Canonical node types. |
| `Books,Evidence` | Pipe-joined contributing source IDs and stored snippets. Delimiters within evidence are not a structured per-book association. |
| `OriginalEdges` | JSON array of pre-normalization assertions, including original endpoints/types, relation, weight/confidence, books/evidence, `RawSources,RawTargets,ReferenceValidationCategory`. Already passed legacy cleaning/pruning; not untouched LLM output. |

Normalization writes [baseline edges](../pipeline/outputs/normalization_baseline_edges.csv)
before the new normalization stage. The
[type reference](../pipeline/outputs/normalization_reference_entity_types.csv)
stores `Entity,Type` and appends previously unseen input labels to stabilize
pre-normalization pruning. The
[validation reference](../pipeline/outputs/normalization_reference_validation.csv)
preserves prior evidence categories only for exact matches of source, target,
mapped relation, books, evidence and numeric weight. Do not casually regenerate
or delete references as if they were temporary outputs.

The [entity inventory](../pipeline/outputs/entity_inventory.csv) records entity,
original/canonical types, canonical labels, decision/reason/candidates, membership
in baseline/normalized graph, books/evidence/raw mentions, corpus files, source
context and check status. The [review queue](../pipeline/outputs/entity_normalization_review.csv)
selects `review` rows. [Applied audit](../pipeline/outputs/entity_normalization_audit.csv)
records changed labels and omitted self-loops. These are generated review aids;
decisions belong in the rule table rather than edits to generated CSVs.

## Why normalization can increase relation counts

Last verified: 2026-12-18. Status: normalization functions executed on the saved
baseline; resulting assertion keys match rebuilt production exactly.

`normalize_entity`/`normalize_rows` in
[normalize_entities.py](../pipeline/normalize_entities.py) perform both alias
consolidation and explicit known-commodity AND-list decomposition. In the current
[baseline](../pipeline/outputs/normalization_baseline_edges.csv), read-only
recomputation gives:

| Stage | Expanded assertion rows | Unique directed relation keys |
| --- | ---: | ---: |
| Before this normalization stage | 1,475 | 1,475 |
| Aliases only | 1,474 | 1,466 |
| Aliases plus list decomposition | 1,517 | 1,508 |

Twenty baseline records expand to multiple assertions, adding 43 rows; one
self-loop is omitted, then nine duplicate normalized keys aggregate. Thus
1,475 - 1 + 43 - 9 = 1,508. An endpoint such as `tea and tobacco` becomes two
commodity endpoints with the same original relation/evidence; when both endpoints
split, the implementation emits their cross-product. This increases represented
relations without providing additional independent source evidence.

The stored [sensitivity table](../pipeline/outputs/normalization_sensitivity.csv)
reports validated simple-graph links changing from 1,184 (legacy) to 1,170
(aliases) to 1,201 (aliases plus splitting), while validated nodes change from
1,171 to 1,113 to 1,113. Merging alone reduces links; list decomposition more
than offsets that reduction. These graph links differ from CSV relation records.
See [decisions](decisions.md#abstract-number-check-2026-12-02) and
[health](documentation-health.md) for snapshot/evidence limitations.

## Viewer degree

Last verified: 2026-12-18. Status: rebuilt embedded viewer data counted and
checked against the requested endpoint merges; Node presentation checks passed.

Viewer `degree` counts incident directed relation rows, not distinct neighbours:
[rebuild_graph.graph_stats](../pipeline/rebuild_graph.py) increments each endpoint
once per `(source, relation, target)` key. In the inspected
[Cytoscape viewer](../pipeline/network_cytoscape.html), Salt has 49 incident edges
and 42 distinct neighbours, or 43 nodes including salt. This
differs from the simple-graph degree used by analysis below. See also
[architecture](architecture.md#static-viewers).

## Evidence view and analysis projection

[validate_evidence.validation_category](../pipeline/validate_evidence.py) checks
original assertions first when `OriginalEdges` exists. An original's preserved
reference category takes precedence over live corpus matching. Otherwise:

| Category | Actual criterion |
| --- | --- |
| `Validated` | At least one stored evidence snippet/long shortened fragment occurs in a referenced corpus, **or** endpoint phrases/known aliases share a sentence/two-sentence window of at most 900 characters. |
| `Probable` | Endpoint term matches reach 60% for each endpoint within a window. Matching uses string membership. |
| `Missing` | Neither criterion is met; absent corpus can cause this too. |

These labels describe text retrieval, not proof that a predicate is entailed.
Merged edge category takes the strongest original category. The
[edge_validation.csv](../pipeline/outputs/edge_validation.csv) writer adds
`ValidationCategory` and JSON `ValidationWeights`; each original receives its
own category. `ValidationWeights` partitions original weights by category so
unsupported contributions do not enter accepted weighted views after merges.

[analyze_salt.graph_from](../pipeline/analyze_salt.py), reused by other analysis
and figure code, constructs an undirected simple `networkx.Graph`, filters by
category/optional relation/type, sums accepted category weights, and combines
parallel relations and reverse directions. Analysis edge counts differ from
directed relation rows. Betweenness is unweighted on the largest component;
PageRank/strength use weights. Six views combine strict or strict-plus-probable
acceptance with all nodes, no concepts, or trade-only relations.

Citation output has `edge_id,Source,MappedRelation,Target,Books,PDFs,CitationPages,
CitationStatus,ValidationCategory,Evidence`. IDs enumerate that run's rows and
are not persistent assertion IDs; pages are one-indexed PDF positions.
Recall audit has `Book,SentenceIndex,CircuitTags,InFinalEvidence,
MentionsFinalGraphNode,MatchedEdges,Sentence`; sentence coverage is a heuristic,
not measured extraction recall against an annotated gold corpus.

Related: [workflows](workflows.md), [health](documentation-health.md), [index](index.md).
