# create_issue — reference detail

Long-form detail moved verbatim out of [`SKILL.md`](SKILL.md) to keep that file
under its 200-line budget. Read only the section the current step points at.

## GitHub surface

> **Which GitHub surface are you on?** This skill spells its GitHub steps as
> `gh` commands, which name the *operation*, not necessarily the command: a
> Claude Code remote session has no `gh` and reaches GitHub through the
> `mcp__github__*` tools instead. Probe once (`command -v gh`) and translate
> via `PyAutoBrain/skills/GITHUB_ACCESS.md`. Do not install `gh` to close the
> gap — that page records why an installed one still fails.

## Prompt paths

Pass a path relative to the Mind checkout. Prompts live under
`draft/<work-type>/<target>/` (see REFERENCE.md "Prompt taxonomy");
pre-migration `<target>/<name>.md` paths still resolve. Examples:
`draft/bug/autofit/factor_graph_instance_iteration.md` and
`draft/feature/autoarray/oversampling.md`. The skill argument stays Mind-relative
in grouped and flat layouts. Use `PYAUTO_MIND` when the checkout is elsewhere.

## Filed, not started (`status: filed`)

**If nothing will start the task yet** — the caller only files the issue and
no `/start_dev` routing follows (a community filing, for example) — mark the
row `status: filed`. If it names repos, write them as a block list with the
`(no branch …)` marker, so the row claims nothing:

```markdown
## <task-name>
- issue: <issue-url>
- issued: <YYYY-MM-DD>
- status: filed
- prompt: active/<filename>
- repos:
  - <RepoName> (no branch — filed, not started)
```

The rules (why an inline or bare repos line blocks other tasks, and what
must stay out of the marker) are in [REFERENCE.md](../../REFERENCE.md) →
"Filed, not started (`status: filed`)".
