# keck-sky-angle

- shipped: 2026-12-16
- issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/145
- library-pr: https://github.com/PyAutoLabs/PyAutoReduce/pull/146
- epic: data-reduction phase 6

The NIRC2 narrow-camera sky angle now subtracts the camera offset: 0.252 deg before 2015-04-13, 0.262 after it, 0.380 from 2019 on
(the further 0.118 deg of arXiv:2512.05191). Data from 2015-04-13 to 2018 are recorded as uncertain. The old code added the
offset, so labels were about 0.5 deg off, 0.64 from 2019. Header and record only: 22 synthetic mosaic arrays are identical.

Witness: eight KOA cluster frames solved against Gaia DR3 agree to 0.1 deg, and are a regression test. 685 tests (726 merged with
phase 6). Not checked: 2015 to 2018 data, and a real science mosaic. No independent review.

Existing Keck products keep the old label until they are reduced again; PR 146 lists the corrections. Still open in
`draft/bug/autoreduce/pyautoreduce_keck_nirc2_mosaics_are_not_north.md`: north-up resampling, CRVAL, and one stale sentence
in `autoreduce_workspace/scripts/keck_nirc2/start_here.py`.

## Original prompt

# The Keck NIRC2 sky angle has the wrong offset sign

Type: bug
Target: PyAutoReduce
Repos:
- PyAutoReduce
Themes:
- reduce
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: on eight public KOA cluster frames solved against Gaia DR3, the labelled sky angle agrees with the measured one to 0.1 deg, and no pixel of a NIRC2 mosaic changes.
Review-minutes: 5
Unattended: ready
Lane: wsl-data
Epic: data-reduction
Phase: 6

Issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/145

The human, 2026-12-16: "Yes, fix Keck", to the proposal: subtract the camera offset, add the extra 0.118 deg
from 2019 on, mark 2015-2018 as uncertain. Evidence: `draft/bug/autoreduce/pyautoreduce_keck_nirc2_mosaics_are_not_north.md`,
which stays open for resampling north-up and CRVAL.
