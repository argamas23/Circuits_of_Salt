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

## [2026-12-01] query | Conference pipeline architecture comparison

- Compared the rendered [conference architecture PDF](../figures/Pipeline_Architecture_conference.pdf)
  with current extraction, category selection, co-occurrence, relation extraction,
  classification, rebuild/normalization and orchestration sources. Saved the
  source-inspected comparison in [architecture](architecture.md#conference-architecture-diagram-alignment),
  added H08 to [documentation health](documentation-health.md) and updated the
  [index](index.md) catalog/date scope.
- Confirmed broad workflow alignment; recorded topic/category semantics, text
  extraction limits, manual selection/review, the salt sentence path, aggregate
  cleaning and omitted evidence/analysis stages. No PDF, application, configuration,
  data or generated research outputs changed.
- Checks passed: local links across all 10 wiki pages, page metadata, index
  coverage, original log preserved before append, scoped sensitive-value check
  and whitespace check. Source claims were traced to named functions; PDF labels
  and arrows were inspected visually. No pipeline, browser, external extraction
  service or historical accuracy test was run.

## [2026-12-01] update | Minimal architecture figure correction

- At the user's request, corrected only major misleading labels/arrows in the
  [architecture SVG](../figures/Pipeline_Architecture_conference.svg): NER category
  deduplication/selection, NER input arrow, text extraction/OCR fallback, graph
  cleaning/normalization and manual feedback. Preserved the four-stage layout.
- Exported matching PDF and PNG with installed Inkscape. Visually reviewed PNG
  text/arrow layout and checked extracted PDF labels. Updated
  [architecture](architecture.md#conference-architecture-diagram-alignment) and
  H08 in [documentation health](documentation-health.md); the index already
  catalogs this comparison. Earlier log entries remain unchanged.
- Application code, runtime configuration and research data unchanged. This is a
  conceptual overview; detailed extraction/validation/analysis branches remain
  outside the requested figure scope. No pipeline/services were run.

## [2026-12-01] update | Requested architecture terminology

- Restored “Topic Modelling” and changed only the blue connector label to
  “Refined Themes” in the [SVG](../figures/Pipeline_Architecture_conference.svg),
  per the user's wording preference. Re-exported matching PDF and PNG; retained
  other figure corrections and left pipeline code unchanged.
- Reconciled [architecture](architecture.md) and [documentation health](documentation-health.md).
  Checked SVG labels/XML and exported PDF labels. No pipeline execution needed.

## [2026-12-01] update | Readable Cytoscape presentation highlights

- Updated `showPresentation`, `updatePresentationScale` and `clearHighlight` in
  the [viewer](../pipeline/network_cytoscape.html) and its
  [output copy](../pipeline/outputs/network_cytoscape.html). Highlighted labels
  keep at least 13 screen pixels, neighbour nodes 14, salt 22, with white label
  backgrounds. Zoom updates sizing; clearing restores it. Data and positions
  are unchanged; existing presentation PNG export retains these styles.
- Added the isolated [Node regression check](../pipeline/tests/cytoscape_presentation.cjs).
  Both HTML copies passed sizing across four zoom levels, reset and unchanged
  synthetic-data assertions. Headless Chrome passed three zoom levels and
  actual PNG rendering with the active presentation styles; preview inspected.
- Reconciled [modules](modules.md), [decisions](decisions.md),
  [workflows](workflows.md), [health](documentation-health.md) and the
  [index](index.md). U10 records remaining label overlap at small zoom.
- No extraction, corpus analysis or historical verification was run. No dataset,
  static research figure, configuration or dependency was changed.
- Final checks passed: wiki local links, metadata and index coverage; log prefix
  preserved; embedded JSON unchanged in both viewers; diff reviewed for scope,
  sensitive material and whitespace. No sensitive values were added.
