# Project instructions

## Persistent project wiki

Start project questions and significant changes at [wiki/index.md](wiki/index.md).
Follow [wiki/maintenance.md](wiki/maintenance.md) for ingest, query, change and
lint workflows. This implements the pattern in [llm-wiki.md](llm-wiki.md).
Keep any existing or subsequently added agent instructions; extend them without
replacing unrelated guidance. More local instructions still apply in their scope.

- Treat current source code and configuration as the authority for implementation
  claims. Existing reports are dated evidence, not proof of current behavior.
- Wiki maintenance alone must not change application code, configuration, data,
  generated outputs, or research architecture. Reference sources in place; do not
  move or duplicate them into the wiki. Normal authorized coding work may change
  source code, then reconcile the wiki with the resulting implementation.
- For every significant change to modules, dependencies, file schemas, integrations,
  commands, normalization, validation, analysis or visualization behavior, update
  the affected wiki pages in the same change. Trace callers and downstream readers;
  use the change-to-page map in maintenance.md. For a truly irrelevant change,
  explain why no wiki update was needed.
- Give each knowledge page a verification date, evidence status, relative links to
  actual source files and named symbols, and links to related wiki pages. Do not
  label static inspection as a successful runtime test or historical verification.
- Maintain wiki/index.md as the complete catalog. Append dated entries to
  wiki/log.md for ingests, significant reconciliations, saved query syntheses and
  lint passes. Never rewrite or delete prior log entries; append corrections.
- Flag contradictions, stale material and unverified assumptions in
  wiki/documentation-health.md, with evidence and a concrete verification step.
  Preserve unresolved uncertainty rather than inventing explanations or intent.
- Never read credential files for wiki ingestion or copy credentials, tokens,
  private personal information, local account details, restricted source text or
  sensitive error payloads into documentation or logs. Document configuration
  variable names only; use synthetic examples. Do not ingest .git history,
  .aws/, .codex/, .agents/, API_KEYS.txt, or environment dumps as wiki sources.
- Link existing setup documentation and generated reports instead of duplicating
  them. Avoid new dependencies, search services, databases, hooks and application
  integration for the wiki. Maintenance is an agent workflow, not a background job.
- Before finishing, check source claims, local links, index coverage, page metadata,
  cross-references, append-only log changes, and the diff for sensitive material.
  Run only checks appropriate to the authorized change; wiki-only work must not
  regenerate research artifacts or call paid/external extraction services.
