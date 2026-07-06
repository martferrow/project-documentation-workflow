---
name: project-documentation-workflow
description: Create and maintain local project knowledge in docs/HU, docs/AI, and docs/Plans during non-trivial implementation, debugging, review, investigation, testing, documentation, and deployment work. Use when these folders exist, when resuming work from docs/Plans, or when asked to establish interruption-safe project documentation. Keeps local docs out of Git, routes context selectively, records verified checkpoints, and synchronizes runbooks and architecture notes with behavior changes.
---

# Project documentation workflow

## Establish paths

Use `${CLAUDE_SKILL_DIR}` as `<skill-dir>` and `${CLAUDE_PROJECT_DIR}` as
`<repo-root>`. These substitutions are provided by current Claude Code. On an
older version without project-directory substitution, resolve `<repo-root>` to
the current repository root. Never derive it from the installed skill's
location.

Use an available Python 3 launcher: `python3`, `python`, or `py -3`.

## Start or resume

If `docs/AI/BOOTSTRAP.md` exists:

1. Read it and `docs/Plans/inline.md` before broad exploration.
2. If `inline.md` links an in-progress plan, read it and resume at its single
   `CURRENT` step.
3. Use `docs/AI/README.md` to load only the context relevant to the task.
4. Verify volatile claims against the source files named by the pages.

If the structure is absent and the user authorized project changes, run:

```text
<python3> "${CLAUDE_SKILL_DIR}/scripts/bootstrap_docs.py" --root "${CLAUDE_PROJECT_DIR}"
```

The bootstrap is additive: it creates missing files, preserves existing files,
and adds `/docs/` to `.gitignore`. For a read-only request, do not create the
structure; report that it is absent and continue read-only.

Before substantive edits, record the task or checkpoint in
`docs/Plans/inline.md`.

## Route information

- Put owner actions, commands, expected output, stop conditions, and rollback in
  `docs/HU`.
- Put architecture, contracts, dependencies, invariants, flows, source
  ownership, and verification maps in `docs/AI`.
- Put task state, decisions, checkpoints, blockers, and history in `docs/Plans`.
- Keep executable deploy, config, and script files in code-owned locations; HU
  links to them.
- Treat Archive, Reviews, Evidence, and `Plans/Done` as history, not current
  truth.

Read `references/routing.md` before classifying ambiguous material. Use the
page templates in `assets/` when creating new AI, HU, or plan pages.

## Work interruption-safely

For multi-step work, create
`docs/Plans/In_progress/YYYY-MM-DD-kebab-case.md` from
`assets/plan-template.md` and link it from `inline.md`.

Maintain one stable task id and one `CURRENT` marker. Record the last verified
result, exact next action, relevant docs and files, blockers, and Definition of
Done. Check a step only after verification.

Before a risky or long action and before session end, update the checkpoint. On
resume, repeat only the last verification and continue at `CURRENT` unless new
evidence invalidates earlier work.

Move a completed plan to `Done` without renaming it. Move unresolved remainder
into a separate `Todo` plan.

## Keep docs synchronized

When behavior changes:

1. Match changed source paths against `docs/AI/_meta/registry.yaml`.
2. Update affected AI pages or mark them stale in `inline.md`.
3. Update HU in the same task when commands, deploy, recovery,
   troubleshooting, or user-visible operation changed.
4. Cite source paths and symbols, not brittle line numbers.
5. Separate repository-intended state from live-observed state.
6. Do not store test counts, branch position, or last commit as durable
   architecture facts.

Use frontmatter with `doc_id`, `verified_at`, `sources`, optional `tests`, and
`volatility` on current AI pages.

## Delegate carefully

Use subagents only when the current environment and user instructions permit
delegation. Keep assignments bounded and request exact source evidence. The
primary agent verifies conclusions and owns canonical documentation.

Read `references/delegation.md` before delegating documentation work.

## Finish

1. Run relevant product checks.
2. Run:

   ```text
   <python3> "${CLAUDE_SKILL_DIR}/scripts/docs_guard.py" --root "${CLAUDE_PROJECT_DIR}"
   ```

3. Fix guard failures; do not hide or downgrade them.
4. Ensure no active step is falsely checked.
5. Synchronize affected AI/HU pages and close or update the plan.
6. Leave `inline.md` with the next real task or an explicit idle state.
7. Never stage or commit `docs/`.
