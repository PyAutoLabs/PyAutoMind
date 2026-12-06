# Rename CertifiedPointSolver to PointSolver (and PointSolver to TrianglePointSolver)

Type: refactor
Target: autolens
Repos:
- PyAutoLens
- autolens_workspace
Themes:
- point-source
- cluster

Human decision, 2026-12-03 (recorded on PyAutoLabs/PyAutoLens#909): once the certified solver covers `PowerLaw` and
multi-plane lensing, rename it to `PointSolver` and the triangle solver to `TrianglePointSolver`.

Blocked until both are covered. Phases 1-3 of #909 shipped 2026-12-06 (complete/2026/12/certified-point-solver.md);
the workspace cluster scripts already use `CertifiedPointSolver`, so the rename touches them too.
