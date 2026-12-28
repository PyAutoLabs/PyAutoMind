- completed: 2026-12-28
- library-pr: https://github.com/PyAutoLabs/PyAutoReduce/pull/166
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/670
- pending-release: PyAutoReduce@https://github.com/PyAutoLabs/PyAutoReduce/pull/166

Cloud Growth shift of 2026-12-27. Merged on the human's command in chat ("Prm all").

- **What changed:** `match_candidates` uses a k-d tree. 50,000 candidates and 5,000 stars add 2 MB, where 300 stars added 458 MB before.
- **Effect:** the same matches on about 29,000 random catalogues. The one difference: a candidate at a NaN position is ignored, where it used to remove every match.
- **Not run:** a real ACS reduction.

## Original prompt

# match_candidates builds a full distance array

Type: bug
Target: PyAutoReduce
Repos:
- PyAutoReduce
Themes:
- psf
- memory
Difficulty: small
Autonomy: supervised
Priority: low
Status: formalised
Filed: 2026-12-27
Consequence: judge
Witness: 50,000 candidates against 5,000 Gaia sources peak below 200 MB, and the matches and measured offset are identical to the current code on random catalogues, including ties and shared candidates.
Review-minutes: 5
Unattended: ready
Lane: any

`match_candidates` (`autoreduce/psf/star_identity.py`) computes the distance of every candidate to every Gaia source, twice when a search radius is given. That was put at 480 MB for 50,000 candidates and 300 Gaia sources, and it grows with both.

PyAutoReduce#165 fixed the same problem in `reject_crowded` with a k-d tree, after an ACS reduction ran out of memory. This function runs later in the same reduction with `psf_star_pass="no_cr"`. Reuse that approach.

Source: follow-up of the cloud Growth shift of 2026-12-27 (PyAutoMind#669).

<!-- formalised by the Intake (Conception) Agent on 2026-12-27 from file:/tmp/claude-0/s/169261710173/scratchpad/file/match_candidates_builds_a_full_distance_array.md -->
