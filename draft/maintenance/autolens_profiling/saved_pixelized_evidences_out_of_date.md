# autolens_profiling: saved pixelized evidences are out of date

Type: maintenance
Target: autolens_profiling
Repos:
- autolens_profiling
Themes:
- profiling
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Filed: 2026-12-23

The saved October evidences of the hst standard-size pixelized cells no longer match the library. Measured on numba with the same data and configuration (PyAutoLabs/autolens_profiling#580):

| Cell | Saved | Library of 2026-12-22 |
|---|---|---|
| imaging/delaunay | 25893.2801 | 25902.4904 |
| imaging/rectangular | 27525.9646 | 27584.9890 |

- +9.21 in both, between 2026-11-05 and 2026-11-20. Probably PyAutoArray#683 (pseudo-determinant); not isolated to it.
- +49.81 in rectangular, from PyAutoArray#755 or #756 (2026-12-20); #756 changed the zeroed pixels of the adaptive rectangular meshes.
- PyAutoArray#770 (2026-12-22) moves both by less than 0.001.

Other pixelized cells saved before those dates were not checked and are probably affected too. The MGE cell is not (its pinned check passes).

Plan: list the affected rows from their recorded PyAutoArray revisions, then re-measure them with the joint-inversion 4b, 4c, 8b and 8c runs on RAL. Needs a release holding PyAutoArray#778 and the human's RAL go.
