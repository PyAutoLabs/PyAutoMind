# Register reduce_hst_f160w as a Cortex project with a ledger

Type: maintenance
Target: PyAutoCortex
Repos:
- PyAutoCortex
Themes:
- reduce
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: glance
Witness: `projects.yaml` has a reduce_hst_f160w row and `projects/reduce_hst_f160w.md` exists; `cortex drift` is clean for it; the four F160W bars in PyAutoReduce `autoreduce/maturity.yaml` can then cite the ledger URL instead of the PyAutoReduce#97 comment.
Review-minutes: 5
Unattended: ready
Lane: any
Epic: data-reduction
Filed: 2026-12-13

Found in data-reduction phase 2 (PyAutoReduce#106): PyAutoCortex has a ledger for
reduce_hst_f814w (`projects/reduce_hst_f814w.md`) but none for
`Science/development/reduce_hst_f160w`, so the maturity record's F160W bars could only
cite a local laptop path. The human ruled (2026-12-13) to cite
PyAutoReduce#97 (issuecomment-7527414879) for now and file this prompt to add the
project to Cortex.

## Scope

- Add reduce_hst_f160w to `projects.yaml` and write its ledger from the project's
  `wiki/project/results_summary.md`, handoff and journal (runs, results, where to pick up).
- Afterwards, a one-line follow-up in PyAutoReduce switching the four F160W `evidence:`
  fields and the two F160W decision pages to the ledger URL.
