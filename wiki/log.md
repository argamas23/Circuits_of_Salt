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
