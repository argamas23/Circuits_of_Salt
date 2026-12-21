# Project knowledge index


Graph/abstract refresh: 2026-12-20. The complete local `make graph` sequence
finished, including salt-specific reports; H13 is resolved. Current numerical
findings and remaining source/figure caveats are linked in
[decisions](decisions.md#abstract-verification-after-full-refresh-2026-12-20)
and [health](documentation-health.md#h13-resolution-and-abstract-recheck-2026-12-20).

Last verified: 2026-12-19 (all monasteries classified as Groups with selections retained, following salt-neighbour category corrections and actor merges; other sections retain their verification dates). Status: source-inspected working-tree snapshot; selected runtime checks are recorded in the log; general runtime
and historical claims are not independently verified.

This persistent wiki compiles project knowledge from existing files using the
three-layer pattern in [LLM Wiki](../llm-wiki.md): sources stay in place,
interlinked Markdown holds the synthesis, and [AGENTS.md](../AGENTS.md) defines
maintenance. Source files take precedence over this wiki. The initial inspection
includes pre-existing uncommitted work; it is not a description of a clean release.

## Knowledge pages

| Page | Contents |
| --- | --- |
| [Architecture](architecture.md) | Repository boundaries, data flow, orchestration, browser outputs and conference diagram alignment. |
| [Modules](modules.md) | Every first-party Python module, its responsibilities and consumers. |
| [Data models](data-models.md) | File schemas, identity, provenance, evidence categories and graph projections. |
| [Dependencies and integrations](dependencies.md) | Imported packages, system tools, SDK boundaries and API endpoint inventory. |
| [Workflows](workflows.md) | Run, resume, rebuild, review, analysis, figures and source removal. |
| [Implementation decisions](decisions.md) | Observed design choices, research constraints, source-based salt-neighbour merge recommendations and their consequences. |
| [Documentation health](documentation-health.md) | Confirmed stale documentation, contradictions and unverified assumptions. |

## Wiki operations

| Page | Contents |
| --- | --- |
| [Maintenance](maintenance.md) | Schema, change-to-page map, ingest/query/lint procedures and privacy rules. |
| [Activity log](log.md) | Append-only history of ingestion, reconciliation and checks. |

## Existing documentation and source entry points

- [README](../README.md): setup, commands, research purpose, output catalog and rights notes.
- [Makefile](../Makefile): actual command sequences; [orchestrator](../pipeline/pipeline.py): stage order.
- [Normalization audit](../pipeline/outputs/ENTITY_NORMALIZATION_AUDIT.md) and
  [sensitivity report](../pipeline/outputs/NORMALIZATION_SENSITIVITY.md): generated normalization evidence.
- [Network analysis](../pipeline/outputs/network_analysis/NETWORK_ANALYSIS.md) and
  [interpretation](../pipeline/outputs/network_analysis/NETWORK_INTERPRETATION.md).
- [Salt metrics](../pipeline/outputs/salt_analysis/SALT_METRICS.md) and
  [interpretation](../pipeline/outputs/salt_analysis/SALT_INTERPRETATION.md).
- [Corpus statistics](../pipeline/outputs/corpus/CORPUS_STATISTICS.md) and
  [citation verification](../pipeline/outputs/citations/CITATION_VERIFICATION.md): stored reports; see health flags before reuse.
- [Conference tables](../pipeline/outputs/research_writeup/CONFERENCE_TABLES.md),
  [claim ledger](../pipeline/outputs/research_writeup/CTR_CLAIM_GRAPH_LEDGER.md) and
  [related work](../pipeline/outputs/research_writeup/DH_RELATED_WORK.md): existing writing, not newly verified scholarship.

Read the index, then the relevant page and its source links before answering.
Use [documentation health](documentation-health.md) when evidence conflicts.


Abstract deliverables refreshed: 2026-12-20. Verified numeric corrections are
applied to HNR LaTeX/PDF and all abstract panel exports; H09 is resolved for
those exports. See [applied corrections](decisions.md#abstract-and-figure-corrections-applied-2026-12-20)
and [remaining caveats](documentation-health.md#h09-abstract-panel-resolution-2026-12-20).


Circuits manuscript numerical audit: 2026-12-21. Fresh isolated network/salt
runs agree with stored outputs; all manuscript tables and numerical findings
were reconciled. See [audit decision](decisions.md#circuits-of-salt-manuscript-numerical-audit-2026-12-21)
and [remaining scope limits](documentation-health.md#circuits-manuscript-audit-scope-2026-12-21).
