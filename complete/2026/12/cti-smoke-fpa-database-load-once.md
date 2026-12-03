Shipped in PyAutoLabs/autocti_workspace#53 (merge `2e322f1`, 2026-12-03), closing autocti_workspace#52.
Tier glance, tiered in-turn merge on CI GREEN (7/7) per the approved plan.

What changed: `scripts/plot/fpa/imaging_ci/database.py` loads the full-dataset list and the max-likelihood
fit list once each (were four times each), and its Classic Aggregator section now wraps the
`ClassicAggregator` it builds. It previously wrapped the sqlite `agg`, so the legacy path never ran.
AGENTS.md carries a dated timing note.

Measured (laptop, Python 3.13), old vs new back to back on the same output:
- profile_smoke: 89.9 -> 82.6 s (about -8 %)
- profile_release: 89.8 -> 67.9 / 77.6 s (about -20 %)

The gain is smaller than the plan's estimate. The output set of 8 PNGs is identical. Local full smoke
passed 44/44.

Origin: /health diagnosis of ci_timing:autocti_workspace/Smoke Tests (2026-12-03). The gate's 11-05
jump is the intentional #43 expansion; later creep is runner-speed noise.

Follow-ups, not filed here:
- The masked-dataset load (about 26 s) is the next speed-up target.
- Release `plot/fpa/imaging_ci/fit.py` hit the 300 s cap once on the laptop.
- AGENTS.md's "Five scripts that currently fail" list wrongly includes `plot/fpa/imaging_ci/database.py`.

## Original prompt

# Speed up the autocti_workspace FPA database smoke script by loading each result list once

Type: maintenance
Target: autocti_workspace
Repos:
- autocti_workspace
Difficulty: small
Autonomy: safe
Priority: low
Status: formalised
Consequence: glance
Witness: `scripts/plot/fpa/imaging_ci/database.py` builds the full-dataset list and the max-likelihood fit list once each (reused across the region plots and the charge-injection profiles), its "Classic Aggregator" section reads from the `ClassicAggregator` it constructs, every output PNG the script wrote before is still written, and its smoke time from a fresh clone (Python 3.13, `profile_smoke` and `profile_release`) is measured before and after and recorded in AGENTS.md's smoke table, with the autocti_workspace Smoke Tests gate green.
Review-minutes: 3
Lane: any
Filed: 2026-12-03
Issued: 2026-12-03
Issue: https://github.com/PyAutoLabs/autocti_workspace/issues/52

Request (verbatim, from the /health session 2026-12-03):

> Speed up autocti_workspace scripts/plot/fpa/imaging_ci/database.py, the slowest smoke script (36-60s, ~1/5 of the smoke runner step). It reloads the same 36 datasets from the database at least six times via repeated generator passes, draws 36-panel subplots, then repeats via the classic aggregator. Plan a speed-up (e.g. load once and reuse) without reducing coverage or changing thresholds. Source: /health ci_timing:autocti_workspace/Smoke Tests diagnosis 2026-12-03.

Diagnosis (health session): the 11-05 Smoke Tests jump is the intentional autocti_workspace#43
expansion; later creep is runner-speed noise (per-script median ratio 0.88-1.56 across legs, this
script moving with it). This script is the one real cost: 35.8-59.5 s per leg. It rebuilds the
masked dataset list once, the full dataset list four times (two plots, two regions, plus the
profiles pass) and the max-likelihood fit list four times (two regions via the database, two more
in the "Classic Aggregator" section). That section constructs `aggregator = ClassicAggregator...`
but then wraps `agg` (the sqlite aggregator), so the classic path is not actually exercised; fixing
that is in scope as a correctness point, measured separately because it may change cost.
