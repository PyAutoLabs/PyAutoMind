# Data reduction phase 9b, slice 5: reduction in Memory, DNA and the hygiene lists

Merged 2026-12-22 on the human's command: PyAutoMind#656, PyAutoMemory#159, PyAutoBrain#916, PyAutoDNA#11. Issue: PyAutoMemory#158.

## What shipped
- **Memory:** `wiki/reduction/`, with seven source pages (30 papers and reports) and three concept pages.
- **Brain:** PyAutoReduce in the config-drift and dead-reference scans and the repo_cleanup scope; reduction tasks route to the new sub-wiki.
- **DNA:** `decisions/reduction-stack-2026-12.md`, and exemptions with a review date for the `spherical_geometry` and `tweakwcs` caps.

## Traps
- A new library name in Brain's hygiene scans needs PyAutoMind's `FIREWALL_ALLOWLIST` first, or Brain's CI fails on the tenant firewall.
- Heart does not poll PyAutoDNA, so it always reads STALE. The human approved opening and merging PyAutoDNA#11 anyway.

## Left for the human
- PyAutoReduce is not in Brain's `public_name_libraries` (`config/policy.yaml`), which limits public-name changes in unattended merges. It is an autonomy rule, so it was not changed.

## Original prompt

# Data reduction phase 9b, slice 5: reduction in Memory, DNA and the hygiene lists

Type: feature
Target: PyAutoMemory
Repos:
- PyAutoMemory
- PyAutoDNA
- PyAutoBrain
- PyAutoMind
Themes:
- reduce
- docs
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Epic: data-reduction
Phase: 9b
Issue: https://github.com/PyAutoLabs/PyAutoMemory/issues/158

Slice 5 of `draft/release/pyautoreduce/data_reduction_p9b_ecosystem_induction.md`: Brain's hygiene lists, a DNA dependency specification and a reduction sub-wiki in Memory.
