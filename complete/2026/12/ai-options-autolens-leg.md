## ai-options-autolens-leg
- issue: https://github.com/PyAutoLabs/autolens_assistant/issues/213
- completed: 2026-12-21
- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/884 (merged 9c7e4ed82f)
- workspace-pr: https://github.com/PyAutoLabs/autolens_assistant/pull/214 (merged e078f27c97)
- approved: shift brief 2026-12-21-pm (decision-taken); merged by human /prm ("Merge all green") 2026-12-21
- summary: autolens_assistant gets the AI options stub and drops the legacy agent-setup pages; PyAutoBrain clone classifies AI_OPTIONS.md as shared generic. Tests: assistant 100 pass 1 xfail, Brain clone 48 pass; review CLEAN; CI GREEN.

## Original prompt

# autolens_assistant leg of the PyAutoLabs AI-options page (deferred from #87)

Type: docs
Target: autolens_assistant
Repos:
- autolens_assistant
Difficulty: small
Autonomy: supervised
Priority: high
Filed: 2026-10-23
Status: formalised
Consequence: glance
Lane: any
Witness: `AI_OPTIONS.md` exists beside `AI_POLICY.md`; `docs/setup/opencode_cli.md`, `docs/evaluation/agent_evaluation.md`, `docs/archive/` and `.gemini/settings.json` are gone; no dangling links; wiki-currency and boundary CI green
Verified: 2026-12-21 dc844b51 (autolens_assistant)

@autolens_assistant

## Context

PyAutoScientist#87 (record `complete/2026/10/assistant-ai-options-page.md`) shipped `PyAutoScientist/AI_OPTIONS.md` and simplified the autogalaxy, autofit and autocti assistant READMEs. The autolens_assistant leg was deferred because the repo was claimed by cosmos-web-ring-notebook (autolens_assistant#161). Start this once #161 has merged and its claim is released.

## Scope (mirror the merged autogalaxy_assistant#36 diff)

> **Update 2026-10-23:** the README bullet below is DONE — autolens_assistant#163 (record
> `complete/2026/10/assistant-readmes-human-style.md`) rewrote the README, linked the shared AI options page and
> moved Colab to a one-line pointer. Remaining scope: the `AI_OPTIONS.md` stub, the legacy deletions and the
> AGENTS.md / llms.txt wording.


- README: replace the "Choose Claude Code or Codex …" three-step block, the "If you cannot use either agent, OpenCode …" line and the "Experimental alternatives" section with the shared one-paragraph block + link + clone snippet + starting prompt. Move the Colab badge paragraph out of the getting-started block into the "Using PyAutoLens Assistant" learning context (keep `docs/colab/`).
- Add `AI_OPTIONS.md` stub beside `AI_POLICY.md`.
- Delete `docs/setup/opencode_cli.md`, `docs/evaluation/agent_evaluation.md`, `docs/archive/`, `.gemini/settings.json`; fold anything still unique in `docs/setup/{claude_code,codex_cli,troubleshooting,first_prompts}.md` into the shared page or keep `first_prompts.md` only.
- `AGENTS.md` line ~6 (drop CLAUDE.md/.gemini sentence), the "On any other harness (OpenCode, Gemini CLI, …)" sentence → Copilot CLI and OpenCode; `llms.txt`, `modes/maintainer.md`, `docs/setup/troubleshooting.md`, `skills/start-new-project.md` references.
- Grep for dangling links (`wiki-currency` checks them); `paper/paper.md` keeps its llms.txt mention.

## Done when

README shorter and linking to the shared page; listed legacy gone; wiki-currency and boundary CI green.

## Re-scoped 2026-11-05 — what is left (draft-queue sweep)

- **Done:** README rewrite: autolens_assistant#163 (record `complete/2026/10/assistant-readmes-human-style.md`).
- **Remaining:** The legacy deletions (`opencode_cli` refs, `docs/archive/*`) and the AI_OPTIONS.md stub.

_Evidence from the 2026-11-05 read-only sweep (Mind ledger + GitHub search); remaining items are the live scope of this prompt._
