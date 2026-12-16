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
