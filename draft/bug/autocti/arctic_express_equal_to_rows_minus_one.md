# arctic: add_cti returns wrong values when express is the number of rows minus one

Type: bug
Target: autocti
Repos:
- PyAutoCTI
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: draft
Consequence: judge
Witness: add_cti gives the same first-pixel loss for express = rows - 1 as for its neighbours, within the express approximation, for 2 to 100 rows and in both directions.
Review-minutes: 6
Unattended: needs-human
Lane: any
Filed: 2026-12-31

Found by the Homeostasis shift 2026-12-31-pm2. The fault is in arctic (C++, `jkeger/arctic`, version 2.7), not in PyAutoCTI. Whether to report it upstream, and how, is for the human.

**When.** Only with `ROE(empty_traps_for_first_transfers=True)` (the default is False) and `express == rows - 1` exactly; parallel and serial. A reviewer swept 2 to 30 rows with all express values, and hit it at 50 and 100 too.

**What.** 2-3 rows: the trail is lost. From 4 rows the loss of the first pixel is about double, and it grows to the whole signal at 100 rows. At times NaN or about 1e275, different between calls, which points to memory that was never set.

**Reproducer.** 50 rows, one column, 100 electrons in row 1, `TrapInstantCapture(density=10, release_timescale=1)`, `CCDPhase(full_well_depth=1e4, well_notch_depth=0, well_fill_power=0.5)`:

| express | first pixel | next pixel |
|---|---|---|
| 0, 48, 50 | 98.005 | 1.141 |
| 49 | 77.384 | 11.027 |

**Reach.** autocti_workspace uses express 5 and 2, on images with many more rows. PyAutoCTI's own test fixtures set `empty_traps_for_first_transfers=True`, with 7 rows and express 2. A guard in PyAutoCTI's clockers (an error, or express = rows) would protect users until arctic is fixed.
