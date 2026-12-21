# Data reduction phase 8: autoreduce_assistant, with instrument skills gated by the maturity record

Shipped 2026-12-21 under a human `/prm`, in order: autoreduce_assistant#1, PyAutoBrain#897, PyAutoMind#652, PyAutoCortex#118. Issue: PyAutoBrain#895.

## What shipped
- **The assistant:** a private repo born as a lightweight seed, with nine general `ar_*` skills, two instrument skills, a core wiki and a literature wiki of 30 checked papers. 118 lensing and model-fitting files were removed from the seed.
- **The gate:** a skill with `requires_maturity` is published only when its row's bar is `passed` and `ruled: true`. It fails closed; `check` without the record's repo reports UNVERIFIED.
- **Registered** in `repos.yaml`. The two HST projects in Cortex now name it.

## Evidence
- Discovery publishes the general skills plus F160W exposures and hides F814W mosaic. In a copy, flipping either row published or hid its skill.
- A fresh agent answered "should I drizzle F160W?" correctly from the record, with evidence, and declined to recommend an F814W reduction.
- Tooling tests 138 passed; symbol audit, citations, literature and links clean. No real reduction was run through the assistant.

## Left for phase 9b
- Going public, the Broca registration, and a `pyautoreduce` release.

## Traps
- The PyPI name `autoreduce` belongs to an unrelated project that imports under the same name. The code gate blocks installing it.
- The seed's audit saw only aliased calls (`al.X`), so it would have checked almost nothing here. It now reads `from autoreduce import ...` too.
- `pr_body_check.py` needs the PR in the issue's own repo to close the issue, so that PR closes it even when others follow.

## Original prompt

# Data reduction phase 8: autoreduce_assistant, with instrument skills gated by the maturity record

Type: feature
Target: PyAutoBrain
Repos:
- autoreduce_assistant
- PyAutoBrain
- PyAutoMind
- PyAutoCortex
- PyAutoBroca
Themes:
- reduce
- assistants
Difficulty: large
Autonomy: human-required
Priority: normal
Status: formalised
Consequence: judge
Witness: with the maturity record as it stands on the day, discovery publishes exactly the general skills plus the instrument skills whose row is passed; flipping a row in a fixture record publishes or hides the matching skill; the assistant answers "should I drizzle F160W?" from the record and the write-up, with the evidence.
Review-minutes: 30
Unattended: never
Lane: any
Epic: data-reduction
Phase: 8
Filed: 2026-12-12
Issued: 2026-12-21

Phase 8 of the `data-reduction` epic (ledger:
`draft/feature/autoreduce/data_reduction_epic.md`). Repos: a new
`autoreduce_assistant` (under `reduce/`), PyAutoBrain, PyAutoMind,
PyAutoCortex, PyAutoBroca. Brain goes first (the Clone Agent's rename table
and the discovery gate), then the birth. **Human-required:** repo creation,
the clone-mode question, and the name, owner and visibility are the human's.

## Why

The human, 2026-12-12: build an `autoreduce_assistant` that "should only
support data reductions which are at the good residuals on stars maturity
gate": general skills and papers always; instrument-specific skills only
after that gate.

Today: the Clone Agent's `lightweight-seed` is the only live birth mode
(`organs/PyAutoBrain/agents/conductors/clone/`); its `DOMAIN_NOUNS` table has
no reduction entry. Skills are published by
`organs/PyAutoBrain/bin/project_discovery.py:68-110` with no gating of any
kind. Registration points: `organs/PyAutoMind/repos.yaml`
(`category: assistant`), `PyAutoBroca/assistants.json`, the Cortex
`assistant:` field (both reduction projects currently say
`assistant: autolens_assistant`, `projects.yaml:576-599`). PyAutoReduce has
never been released (`draft/release/pyautoreduce/pyautoreduce_release_induction.md`
is filed and unstarted).

## Scope

- Birth through the Clone Agent's `lightweight-seed` from autolens_assistant;
  add a reduction entry to the clone rename table's `DOMAIN_NOUNS`. Born
  private; public only after its Heart newborn legs pass and PyAutoReduce has
  a release. Going public is done in phase 9b
  (`draft/release/pyautoreduce/data_reduction_p9b_ecosystem_induction.md`).
- Always-available layer: general reduction skills (`ar_` prefix: reduce a
  target, read a dataset's `reduction.md` / `reduction.png`, judge a PSF with
  the star tests, choose mosaic or exposures from pixels per FWHM, noise
  calibration, check lens centring and frame) and a literature wiki seeded
  through the ingest-paper skill (drizzle, ePSF, correlated noise, STARRED,
  the SLACS reductions). The guidance bullets in B's handoff
  (`Science/development/reduce_hst_f160w/wiki/project/handoff_pyautoreduce.md`)
  are the first general content, including the negative findings.
- Gated layer: an instrument skill declares `requires_maturity:`
  (instrument, filter, product, bar) in its frontmatter;
  `organs/PyAutoBrain/bin/project_discovery.py` publishes it only when the
  maturity record says passed. The assistant reads the record from the
  installed `autoreduce` package.
- Register in `repos.yaml`, `PyAutoBroca/assistants.json`, and switch the
  Cortex `assistant:` field of reduction projects.

## Out of scope

- Making the assistant public: phase 9b does that, after the first release
  (phase 9a) and once the Heart newborn legs pass.
- Ruling maturity rows (phase 2 and the human).
- Euclid skills.

## Dependencies

Needs phase 2 (the maturity record and its reader), phase 7 (the write-ups
the assistant answers from) and ruling D1 (RULED 2026-12-12 in the epic ledger: when a
bar counts as passed; strict, only when code on PyAutoReduce main
reproduces the result through the autoreduce_workspace script, with the
assistant going public only after a release). The release itself is phase
9a (`draft/release/pyautoreduce/pyautoreduce_release_induction.md`); going
public is phase 9b
(`draft/release/pyautoreduce/data_reduction_p9b_ecosystem_induction.md`).

## Evidence

- `organs/PyAutoBrain/agents/conductors/clone/` (`DOMAIN_NOUNS`,
  `lightweight-seed`).
- `organs/PyAutoBrain/bin/project_discovery.py:68-110`.
- `organs/PyAutoMind/repos.yaml`, `PyAutoBroca/assistants.json`, Cortex
  `projects.yaml:576-599`.
- B's handoff file above.
