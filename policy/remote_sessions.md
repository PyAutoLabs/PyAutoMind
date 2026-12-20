## Remote sessions (Claude Code on web and mobile)

Three facts, measured in web/mobile containers. A session holding several
organs is cwd'd at the repos' *parent*, where no project hook fires, so
nothing has set it up — this block is what does.

- **Bootstrap in the first turn, unconditionally** — before the first test
  command, not as a remedy: `bash PyAutoMind/scripts/session_bootstrap.sh`
  (`--check` reports only). It supplies pytest/PyYAML/xdist and **unshallows
  the clones**, without which `git merge-base --is-ancestor` calls a merged
  branch "not an ancestor" and the close-out acts on it.
- **Run the suite in parallel**: `python3 -m pytest -q -n auto` (4 cores,
  ~3.5x).
- **Probe GitHub once with a REST read, never install `gh`.** Some sessions
  have `mcp__github__*` tools and no `gh`. Others (measured 2026-12-20) have a
  preinstalled `gh` whose `gh api` REST works while `gh pr`/GraphQL is refused
  and `gh auth status` exits 1. `PyAutoBrain/skills/GITHUB_ACCESS.md` has the
  probe and both mappings, and is the one full page on the subject.
