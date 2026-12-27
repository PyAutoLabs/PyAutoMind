- completed: 2026-12-27
- library-pr: https://github.com/PyAutoLabs/PyAutoReduce/pull/165
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/669

Cloud Growth shift of 2026-12-27. Merged on the human's approval in chat ("Yes do it all prm I approve").

- **What changed:** `reject_crowded` finds close pairs with a k-d tree (51462d1). 50,000 sources need 13 to 32 MB instead of about 40 GB. The mask matched the old one in about 80,000 random cases.
- **Witness half open:** SLACS J0008-0004 with `psf_star_pass="no_cr"` has not been reduced again. When it is, look at the chosen stars: in a rough simulation about 20 to 30 cosmic rays passed the cuts for every star kept. `match_candidates` also needs a lot of memory.

## Original prompt

# ACS reductions with psf_star_pass="no_cr" run out of memory while choosing PSF stars

Type: bug
Target: PyAutoReduce
Repos:
- PyAutoReduce
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: reject_crowded on 50,000 sources peaks below 1 GB and returns the same mask as the current code on random catalogues with every option on; the ACS reduction of SLACS J0008-0004 with psf_star_pass="no_cr" gets past star selection.
Review-minutes: 5
Unattended: ready
Lane: any

`reject_crowded` in `autoreduce/psf/stars.py` compares every detected source with every other one in full n by n arrays. Its memory grows as the square of the number of sources. An ACS reduction with `psf_star_pass="no_cr"` keeps cosmic rays in the star image, so it detects tens of thousands of sources and the reduction stops with a memory error.

The default, `psf_star_pass="auto"`, is not affected: the same target finished with it.

## Evidence

- SLACS J0008-0004, ACS F814W, programme 10886, 3 exposures, drizzlepac 3.11.0. Star finding returned 50,884 sources, then: `Unable to allocate 19.3 GiB for an array with shape (50884, 50884)`. The same happens before and after PyAutoReduce#164.
- `reject_crowded` peaks at 16 bytes per pair of sources (measured from 1,000 to 8,000 sources), so this case needs about 41 GB.
- The drizzles had already finished, so their time is lost too.

## Suggested fix

Find the close pairs with `scipy.spatial.cKDTree.query_pairs`, then apply the strict `<` separation, `neighbour_peak_ratio` and `neighbour` rules to those pairs only. A prototype gave the same mask as the current code in 200 random catalogues of up to 400 sources, half of them on whole pixels so that some separations are exactly the limit. With 50,884 sources at random positions it peaked at 12 MB and took 0.05 s.

## Check as well

Once the memory is fixed, check that this pass picks real stars on ACS. Cosmic rays that pass the roundness cut count as neighbours, so with this many of them real stars may be thrown out as crowded. This is by reading and was not tested.

Source: cloud Growth shift 2026-12-26 (PyAutoMind#667); filed at the human's request.

<!-- formalised by the Intake (Conception) Agent on 2026-12-27 from file:/tmp/claude-0/s/260907122181/scratchpad/intake/acs.md -->
