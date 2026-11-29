# Wiki activity log

Append new entries at the end. Never edit or remove historical entries; append a
correction instead. Conventions: [maintenance](maintenance.md). Navigation:
[index](index.md).

## [2026-11-29] ingest | Initial project knowledge compilation

- Read [llm-wiki.md](../llm-wiki.md) completely and inspected README, Makefile,
  all 23 first-party Python modules, graph/normalization configuration, static
  viewer code/CSS, stored schemas and existing Markdown research documentation.
- Proposed a flat source-linked wiki before implementing it. Sources remain in
  place; [architecture](architecture.md), [modules](modules.md),
  [data models](data-models.md), [dependencies](dependencies.md),
  [workflows](workflows.md) and [decisions](decisions.md) compile the findings.
- Added [index](index.md), [maintenance](maintenance.md), this append-only log,
  [documentation health](documentation-health.md) and root [AGENTS.md](../AGENTS.md).
  No existing AGENTS.md was found in project/ancestor instruction paths; no
  instructions were replaced. Added a README navigation link without rewriting
  pre-existing edits.
- Flagged H01–H07 and U01–U09, including deletion semantics, relation vocabulary
  differences, stale reports/legacy paths, resume limits and unverified research
  assumptions. Sources take precedence over wiki prose.
- No application code, runtime configuration, data or generated research outputs
  were intentionally changed. No new dependency, hook, service or automated job
  was added. Credential files and private configuration stores were not read.
- Runtime pipeline, service, browser and figure checks were not run; documentation
  validation results are recorded in a subsequent lint entry.

## [2026-11-29] correction | Initial module inventory count

The initial ingest entry's module count should read **22**: 18 pipeline modules
and four figure modules. All are linked in [modules](modules.md). The earlier
count of 23 was a counting error, not a missing module.

## [2026-11-29] lint | Initial wiki validation

- Standard-library checks passed for all 10 wiki pages: 259 local links at the
  time of lint, heading fragments, index completeness, inbound links, knowledge
  page metadata, Markdown table columns and all 22 first-party Python module
  links. Reviewed claims against the source inspections and stored schemas.
- Whitespace checks passed for new documentation and the README change. The
  repository-wide diff check reports existing whitespace issues in generated
  research files; those files were preserved unchanged.
- Compared SHA-256 hashes of tracked files against the task-start snapshot:
  only README changed, and removing the exact navigation insertion reproduces
  its original bytes. Application code, configuration, existing research outputs
  and pre-existing edits were preserved.
- Sensitive-value pattern checks on new instructions/wiki passed; reviewed text
  uses configuration names rather than credential values. This is a scoped
  documentation check, not a repository-wide secret scan.
- Runtime, browser, paid/external services, figure generation and historical
  source verification remain unchecked. See the unresolved health register;
  maintenance depends on future agents following the project instructions.

## [2026-11-29] update | Synchronize clean-pipeline pipeline and introduce wiki

- Carried the current shared [pipeline](../pipeline/), [Makefile](../Makefile),
  [README](../README.md) and [figures](../figures/) from Publish-Ready, including
  normalization rules, frozen references, aggregate snapshots and viewer assets.
- Migrated Mine/Results to pipeline/results and stage filenames; retained original
  per-source records and resume state. Preserved branch research and legacy assets.
- Introduced wiki/schema and reconciled [branch scope](branch-scope.md),
  [index](index.md), [architecture](architecture.md), [modules](modules.md) and
  [health](documentation-health.md) to the resulting tree. Earlier log entries
  are retained records of the source wiki's inspection, not new branch test results.
- No extraction, paid services, figure generation or production graph regeneration.
  Validation results follow in a separate lint entry.

## [2026-11-29] lint | Branch synchronization verification

- Six isolated checks passed: normalization, evidence validation, network analysis,
  salt analysis, citation verification and `rebuild_graph.self_check`. Python AST
  parsing passed for all branch Python files. Make dry runs confirmed graph,
  normal run and delete-preview command paths without executing those operations.
- Compared bytes against the shared source: all transferred pipeline/figure files,
  Makefile, AGENTS.md and LLM Wiki specification match. Verified 159 retained
  research files and per-source records against their original branch versions;
  extraction records and resume state are unchanged apart from directory paths.
- All 11 wiki pages are indexed with metadata and related links; 294 local
  links and heading fragments passed before this final log append. Rechecked links
  after final edits. Original wiki log remains an unchanged prefix. Scoped wiki
  sensitive-pattern review passed; this is not a repository-wide secret scan.
- Authored documentation passes staged whitespace checks. Full staged diff checking
  reports existing whitespace in 44 copied source/generated files; exact source
  bytes were preserved instead of reformatting unrelated research artifacts.
- No full pipeline, service, browser, figure or historical verification was run.
  Existing health issues remain explicit; copied outputs are not a new experiment.

## [2026-11-29] correction | Preserve one copy of each extraction run

- Final tree comparison found two Publish-Ready extraction directories whose
  timestamped names differ from this branch's original names. Excluded those
  additional copies so future rebuilds cannot double-count their assertions.
- Retained the complete original per-source inventory and resume state byte for
  byte under pipeline/results. Shared pipeline code, normalization references,
  aggregate snapshot and figures still match the transferred source.
- Rechecked preservation, source payloads, Python syntax and all wiki links.
