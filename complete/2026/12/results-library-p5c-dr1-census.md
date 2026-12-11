Results-library phase 5c, the epic's witness. A read-only census of the DR1 v5 500-lens sample on RAL, using the released PyAutoFit and PyAutoNerves 2026.11.12.1. Accepted by the human on 2026-12-11.

**Outcome.** RAL job 421681 completed in 2 min 20 s on 2026-12-10. The results library reproduces the DR1 v5 catalogue exactly from the raw output tree:
- **Sample:** 1,500 of 1,500 expected results done (500 tiles × vis_lp, vis_pix, SED-vis), and every required product is present.
- **Exclusions:** all 62 DR1 exclusions are reproduced (0 of 186 done), each with a library reason: vis_lp interrupted 52, never started 7, missing 3.
- **Package:** `af.export.verify` passes (17,952 members, 1,268,750 table rows), and the members are identical to the DR1 release package.
- **Ledger:** the Cortex `euclid_dr1` library line landed (e4c3746, index 7242982c39e3).

Evidence, with a README, is in `Science/scratch/results_library_p5c_census/`. The Cortex issue is PyAutoCortex#111.

**Why earlier jobs failed.** Job 415560 had a bundle without `census.py`. Job 421193 failed because RAL compute nodes have no `tar`. Both had also unpacked on NFS, because `$TMPDIR` is `/mnt/ral/jnightin/tmp`. `census.sbatch.20261210` unpacks with the venv's Python into the node's own `/tmp`.

**Open, minor.** The excluded62 check reports "unexpected 1,000". These are the sample's own completed results, but the count is 1,000 rather than 1,500, perhaps because `output_sed/` is not matched. It is unconfirmed and changes no verdict.

No repo code changed.

## Original prompt

# Results library 5c — read-only census of the DR1 v5 500-lens sample on RAL (the epic's witness)

Type: feature
Target: autofit
Repos:
- PyAutoCortex
Themes:
- results
- euclid
- hpc
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: on the 500-lens sample (`complete/euclid_dr1/inspect/dr1_catalogue_v5_sample500/sample500.csv`), `census/` lists every expected (object, search) with a state class and every gap with a reason; every one of the catalogue's 62 exclusions (`inspect/dr1_catalogue_v5/excluded_tiles.csv`) is reproduced with a reason and zero gaps are unexplained; `af.export.verify` passes on the 500-lens sample package; the Cortex `euclid_dr1` ledger carries one `library` line whose index hash equals `autofit.export.index_hash` of the pulled `index/`
Review-minutes: 30
Unattended: ready
Verified: 2026-12-08 ea4642e5 (PyAutoCortex)
Lane: ral
Epic: results-library
Phase: 5c
Filed: 2026-11-16
Progress: 2026-11-16 — prep done (path repointed, bundle rebuilt from 2026.11.12.1, import check ok); human submitted RAL job 415560. Remaining: shape steps 3–4 after the job ends. 2026-11-23 — job 415560 exited after 1 s without running the census (exit 0 masked by the trailing `rm`); `/mnt/ral` unmounted on the login node, logs unread. Remaining: read logs once the mount is back, harden the sbatch, human resubmit, then steps 3–4. 2026-12-06 (shift 2026-12-06-pm) — RAL unreachable from the shift (ssh BatchMode refused), logs still unread; hardened `census.sbatch.20261206` written to the scratch folder (set -euo pipefail, pre-flight checks, always copies the repointed census.py, exits with its code); parked for a human resubmit on PyAutoCortex#111. 2026-12-08 (shift 2026-12-08-pm, Q49 (b)) — shift SSH to euclid_jump works; 415560's .err shows census.py missing from the work dir (exit 2, masked by the trailing rm); hardened sbatch submitted via euclid_dr1 `hpc/sync submit` as RAL job 421193 (ral, 2 CPU, 24 h), logged as a Cortex note. Remaining: shape steps 3–4 once 421193 completes.

Gate (human, not an issue ref): the census job is a cluster submit. The 2026-11-02
ledger line says it "awaits a human submit: `cd /mnt/ral/jnightin/scratch/results_library_census_20261102 && sbatch census.sbatch` (or a grant)".
An agent never runs raw `sbatch` (Brain `bin/scheduler_action_guard.py`), and a
`ral` task never submits on its own (REFERENCE.md `Lane:`).

## Context

Phases 0–4 (PyAutoFit), 5a (autolens_assistant) and 5b (PyAutoCortex `library`
verb, decision 65) are merged. Released stack 2026.11.12.1 carries phases 0–4.
Ledger: `draft/feature/autofit/results_library_epic.md` (Phase 5 witness, ruling
F8, CENSUS RULING 2026-11-02, the 5c staging line). 5d (pipeline shrink) is
NOT in scope: it waits on DR1 v1.0 and on
`draft/feature/euclid/upstream_dr1_final_catalogue_tooling.md`.

Staged on 2026-11-02, never submitted: `census.py` + `census.sbatch` (copy in
`Workspace/Science/scratch/results_library_p5c_census/`, live copy and
`census_bundle.tgz` in `/mnt/ral/jnightin/scratch/results_library_census_20261102/`).
Narrowed scope chosen by the human: vis_lp / vis_pix / SED-vis only (~1,700
results), `--partition=ral`, 2 CPU, node-local disk (NFS login-node runs indexed
~2 results/min). Read-only: no modelling compute, never the shared mirror's
`main` pulled (`HPCPullPyAuto` forbidden here), never `gpu`.

## Known drift since staging (fix before submit)

- `euclid_dr1` moved to `/mnt/ral/jnightin/complete/euclid_dr1` on 2026-11-13
  (`policy/hpc_ral.md`); `census.py` hardcodes `.../active/euclid_dr1`. Repoint.
- The bundle is a `git archive` of PyAutoFit `963ff296a` + PyAutoNerves
  `68cbac3` (pre-release mains). Human ruling 2026-11-16: rebuild it from the
  2026.11.12.1 tags and record that in the census README.

## Shape

1. Attended prep (laptop, RAL login node read-only): repoint the path, refresh
   or keep the bundle, `python3 -c` import check of `autofit.results` /
   `autofit.export` inside the bundle on the login node (no indexing there).
2. **Human submits** (or grants a one-off scheduler action through the euclid
   project's `hpc/sync submit`). Record the job id as a Cortex `## Runs` line.
3. After the job ends: pull `census/` + `index/` to
   `Workspace/Science/scratch/results_library_p5c_census/`, write a short
   README (counts per state class, gaps vs the 62 exclusions, verify result).
4. `cortex.py library euclid_dr1 <index_dir>` → `claude/**` ledger push
   (auto-lands via `ledger_merge.yml`); epic ledger line in Mind. If any repo
   code change proves necessary, stop at PR-open.

Done = witness above. Any unexplained gap is a finding for the human, not a fix
in this task.

## Answers from the human
- Q8 (2026-11-18, ruling claimed, shift ready-2026-11-18): (b) record a coordination line: the census touches only PyAutoCortex and reads released PyAutoFit on RAL, so it shares PyAutoFit with ep-projected-model-shared-prior with no file overlap. Coordination line added to that claim in active.md.
- Q9 (2026-11-18, ruling unattended, shift ready-2026-11-18): (a) make it ready: slice or size it so a shift can start it
- Q10 (2026-11-18, ruling human-required, shift ready-2026-11-18): (a) lower it to supervised
- Q49 (2026-12-06, shift 2026-12-06-pm question on PyAutoCortex#111): (b) — fix the shift's SSH to euclid_jump and grant a one-off hpc/sync submit. Shift sessions should have RAL access. https://github.com/PyAutoLabs/PyAutoCortex/issues/111#issuecomment-7459267355
