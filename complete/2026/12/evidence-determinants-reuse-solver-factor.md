- completed: 2026-12-26
- library-pr: https://github.com/PyAutoLabs/PyAutoArray/pull/794
- pending-release: PyAutoArray@https://github.com/PyAutoLabs/PyAutoArray/pull/794
- pending-release: PyAutoArray@https://github.com/PyAutoLabs/PyAutoArray/pull/788

PyAutoArray#794 and its research, autolens_profiling#591, merged on 2026-12-26 on the human's word. There was no GitHub issue or prompt: the work came from a chat about what costs the time late in a Nautilus search. The pending release of PyAutoArray#788 (the solver's better starting point, merged earlier) is carried here because it had no record of its own.

- **What changed:** with linear light profiles, `log det(F + H)` is read off the positive-only solver's factor instead of factorising the matrix again. `log det H` scans its matrix in row-major order. CPU only.
- **Result:** about 19% of the likelihood time on late models of an imaging Delaunay search. Up to 17% on other pixelized sources, nothing on MGE, interferometer or datacube likelihoods. Log likelihoods agree to 8 parts in 10^12.
- **Next largest cost:** the positive-only solve, about 64 of the remaining 236 ms. How much is avoidable is not known.
- **Not tested:** more threads, other machines, and the combination with PyAutoArray#793.

Evidence: autolens_profiling `wiki/research/adaptation_late_search_costs.md`.
