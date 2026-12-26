# Twins read a north-up mask as having an unknown sky frame

Type: bug
Target: PyAutoLens
Repos:
- PyAutoLens
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: for a mask written with `sky_frame="north_up"`, the twins and the aggregator return the same `sky_frame` from the same HDU.
Review-minutes: 5
Unattended: ready
Lane: any
Filed: 2026-12-26

`autolens/twins/_util.py:264` restores only the row order from a mask's header. PyAutoGalaxy's `mask_header_from` has also restored `sky_frame` since 542388f3, and the twins docstring says to keep the two alike.

Reproduced on `main` (0309492035d2): from one HDU with the cards `PYROWS=NATIVE` and `PYFRAME=NORTH_UP`, the aggregator read `north_up` and the twins read `unknown`.

Source: cloud Remodelling shift, 2026-12-26; filed at the human's request.
