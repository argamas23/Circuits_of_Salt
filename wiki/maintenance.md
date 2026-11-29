# Wiki schema and maintenance

Last verified: 2026-11-29. Status: adopted documentation workflow; maintained by
agents following [AGENTS.md](../AGENTS.md), not an automatic background service.

## Three layers and authority

1. **Sources:** current first-party code/configuration and existing documentation
   stay at their original paths. Treat them as read-only during wiki work. Source
   code is primary for implementation claims; generated reports are observations
   of a particular run, while research texts need independent interpretation.
2. **Compiled wiki:** this directory stores concise synthesis, cross-references,
   verified contracts, decisions and open questions. Do not copy datasets or make
   a second setup manual. Link original instructions and reports.
3. **Schema:** root [AGENTS.md](../AGENTS.md) and this page define conventions
   and operating procedures, following [llm-wiki.md](../llm-wiki.md).

Sources are immutable *for wiki ingestion*, not a prohibition on normal authorized
code changes. Never change code to make a wiki claim true; reconcile prose to the
actual implementation. Preserve existing agent instructions when extending them.

## Page conventions

Use ordinary relative Markdown links so the wiki works on disk, in Git hosting
and in Markdown browsers without plugins. Keep the initial flat topic structure
until a real need justifies subdivision. [index.md](index.md) catalogs every page
with a one-line purpose, including operational pages. [log.md](log.md) records
chronology only; it is not a second knowledge index.

Every knowledge page starts with a title and:

```text
Last verified: YYYY-MM-DD. Status: source-inspected / runtime-verified / unverified / stale.
```

Qualify what was verified. Include source links near claims, named functions or
constants for important behavior, limitations and related page links. Avoid
brittle line-number links and permanent claims based on changing metric counts.
Use verified dates in the user's timezone; do not backdate a check. The index
date describes its latest reconciliation, not blanket verification of every page.

For unresolved items, use **Unverified** or **Outdated** explicitly and add a
stable H/U entry in [documentation-health.md](documentation-health.md) with date,
supporting source, consequence and verification step. Do not silently resolve a
contradiction by selecting the more convenient document. Mark a page stale if
you cannot finish checking affected claims; state what remains to inspect.

## Ingest or reconcile a significant change

1. Read the index, relevant pages and applicable instructions. Inspect the actual
   changed files and their callers/readers, not just the old wiki or commit title.
   Preserve the user's pre-existing edits and unrelated instructions.
2. Establish the implementation facts. Distinguish source observation, measured
   result, explicit recorded decision and inferred rationale. Keep guesses labeled.
3. Update the smallest set of affected pages, including cross-links, schemas and
   downstream workflows. Reuse existing reports for numerical detail. When a
   source is removed/renamed, reconcile inbound links and affected assertions.
4. Check the change-to-page map below. Update index entries for additions/renames
   or changed scope; review index accuracy on every ingest even if no edit is needed.
5. Record unresolved contradictions/assumptions in the health register and update
   the verification metadata only for what was actually rechecked.
6. Lint links, coverage and privacy; review the diff. Append a log entry stating
   changed sources, affected wiki pages, checks/results and remaining uncertainty.
   Significant coding work is unfinished until these relevant updates are included.

| Change touches | Reconcile these pages |
| --- | --- |
| Stage order, CLI flags, resume/delete or Make targets | [architecture](architecture.md), [modules](modules.md), [workflows](workflows.md), [health](documentation-health.md). |
| New/removed module, viewer or directory | Architecture, modules, [index](index.md), inbound links. |
| CSV/JSON/TXT writers or downstream readers | [data models](data-models.md), modules, workflows; inspect every affected reader. |
| Imports, runtime tools, service/model/configuration | [dependencies](dependencies.md), architecture, workflows, health. |
| Rules, identity, pruning, relation/evidence categories | Data models, [decisions](decisions.md), modules, health; check sensitivity/provenance implications. |
| Graph metrics, figure selection or visual export | Decisions, modules, workflows, health; link run-specific reports instead of copying tables. |
| Existing documentation/report/new research source | Relevant topic page, health, index as needed; cite source and date, distinguish retrieval from historical verification. |
| Wiki schema/conventions | This page, AGENTS.md, index where scope changes. |

## Query and retain useful findings

Read the index first, then relevant pages and supporting source. Answer with file
citations and disclose known contradictions and unverified assumptions. If the
question reveals a durable implementation fact, decision or research connection,
merge it into an existing page or create one justified page; update links/index
and append a `query` entry. Do not save every conversational answer or speculation.
External research is optional and must be requested or needed for the task;
never replace code evidence with an external description of how code should work.

## Lint procedure

- Verify every local Markdown link resolves relative to its file; check headings
  for fragment links. Ensure every wiki page appears in the index and has useful
  links to related pages; check inbound links/orphans.
- Trace substantive claims back to current symbols/configuration, especially
  writer/reader schemas and commands. Flag unreviewed source changes as stale.
- Check contradictory claims, outdated paths/counts, missing topics and unnecessary
  repeated README/report content. Track unresolved findings in the health register.
- Check dates/status/source links on knowledge pages. The log is exempt from
  knowledge-page metadata because each entry carries its own date and scope.
- Review `git diff --check`, the task diff and new/untracked files. Ensure only
  authorized paths changed; do not mistake the initial dirty tree for your edits.
- Inspect additions for credentials or sensitive data. Do not open key files to
  compare values. Only document configuration variable names, never live values.
- Verify log history is unchanged and new events are appended. If an earlier
  entry is wrong, append a correction referring to it; do not rewrite history.

Use existing shell/Python standard-library tools when helpful. No runtime pipeline
rerun is needed for wiki-only linting. Never invoke figure helpers or extraction
modules merely to read documentation: some write files or initialize clients at
import time. The task's check results belong in the log, including skipped checks.

## Activity format and confidentiality

Append headings in the format `## [YYYY-MM-DD] ingest | Subject`, using operations
`ingest`, `update`, `query`, `lint` or `correction`. Multiple entries per day are
fine. List sources, pages, checks and unresolved issues briefly, using relative
links. Never include source passages, service response/error payloads, private
account paths, keys, tokens, personal data or credential values in the log.

Do not ingest credential files or `.aws/`, `.codex/`, `.agents/`, `.git/` internals
or environment dumps. Historical PDFs and extracted corpus can have redistribution
limits; cite approved source metadata/paths rather than reproducing their text.
Existing public documentation is not a license to copy private material into it.

Related: [documentation health](documentation-health.md), [activity log](log.md), [index](index.md).
