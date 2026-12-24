# A mask which cuts the critical curve gives a wrong Einstein radius with no warning

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: for an SIE of Einstein radius 1.4906, masks of radius 3.5 to 1.4 arcsec give 1.4906, or an explicit warning or error, and never a silent wrong number.
Review-minutes: 8
Unattended: ready
Lane: any
Blocked-by: PyAutoGalaxy#920
Filed: 2026-12-24

When a mask cuts through the tangential critical curve, the contour splits into open arcs. `LensCalc.einstein_radius_from` treats each arc as a closed curve and returns a wrong radius. The log only says that there are several critical curves.

SIE with `einstein_radius=1.5`, circular masks, 0.05" pixels, measured 2026-12-24:

| Mask radius | Curves found | main (sum) | PyAutoGalaxy#920 (largest) |
|---|---|---|---|
| 3.5" | 1 | 1.4906 | 1.4906 |
| 1.8" | 1 | 1.4906 | 1.4906 |
| 1.6" | 2 | 2.0443 | 1.0221 |
| 1.5" | 2 | 1.8431 | 0.9216 |
| 1.4" | 4 | 2.0672 | 0.5852 |

Both rules are wrong here. Options: evaluate on a grid which extends past the mask until the curves close, or detect open contours and warn or raise. Caustics have the same fault.

Source: cloud Growth run, 2026-12-24 (12 bugs); filed at the human's request.
