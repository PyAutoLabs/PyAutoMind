# Joint inversion phase 5: colour regularization and the coupled dense route

Type: feature
Target: PyAutoArray
Repos:
- PyAutoArray
- autolens_workspace_developer
Themes:
- multi-band
- pixelization
Difficulty: large
Autonomy: supervised
Priority: high
Status: formalised
Consequence: judge
Witness: on every combination of smoothing coefficient {1e-4, 1, 1e6, 1e12} and colour coefficient {1e-6, 1, 1e6, 1e12}, the coupled route's log det(F+H), log pdet(H), regularization term and reconstruction match a high-precision reference to 1e-9 on NumPy and JAX, for constant-mode and positive-definite schemes; with positive-definite H at zero coupling it equals the independent route to 1e-10
Unattended: no
Lane: any
Epic: joint-inversion
Phase: 5
Blocked-by: PyAutoLabs/PyAutoArray#769
Filed: 2026-12-22

Phase 5 of `draft/feature/autoarray/joint_inversion_epic.md`; design D4-D6 and rule R7 (as corrected by P3), on PyAutoArray#733.

## What

- `aa.reg.ColourDifference`: mu * sum_edges sum_pixels (s_b / a_b - s_b' / a_b')^2 between the source reconstructions of different bands on one mesh. Default edges: a chain in the band order. One coefficient; one flux scale per band, one for the reference.
- A `coupled_dense` joint route: per-band F and H blocks, plus the coupling, solved as one system per connected group.
- One grounding per coupled group in log pdet(H): ln det(H without row and column k) + ln(P sum a_b^2 / a_b(k)^2).
- The coupling objects are passed to `JointInversion` on every evaluation; the plan holds only their keys and edges, so the coefficient and flux scales can be free parameters without retracing.
- Then the D6 measurement script in `autolens_workspace_developer`.

## Why it waits for PyAutoArray#769

#769 separates each mapper's constant mode in `inversion/abstract.py` and `joint/group.py`, and assumes H is block diagonal. A coupling breaks that assumption, and both tasks edit the same files.

## Pilot (2026-12-22; 24 pixels, 3 bands, against 60-digit arithmetic)

| Method | Largest error in log det(F+H) | Largest error in log pdet(H) |
|---|---|---|
| Direct F + H | not positive definite at smoothing 1e12, colour 1e-6; else 1e-5 | 3 |
| #769's level per band | not positive definite at smoothing 1e-4, colour 1e12 (positive-definite H); else 7e-5 | 0.3 |
| Reference band and band-to-band differences, then #769's levels | 5e-13 | 5e-13 |

The third method writes s_b = a_b (y + sum of the differences up to b), so the colour coefficient appears only on the diagonal of the difference blocks. It adds 2 P sum ln a_b to both determinants. Scripts: `Science/scratch/joint_inversion_p5_pilot/`.
