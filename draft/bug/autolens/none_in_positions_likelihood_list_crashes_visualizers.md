# A None in positions_likelihood_list crashes the visualizers

Type: bug
Target: PyAutoLens
Repos:
- PyAutoLens
Themes:
- visualization
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: `visualize_before_fit` runs for imaging and interferometer analyses with `positions_likelihood_list=[None, positions_likelihood]`, and draws the positions that exist.
Review-minutes: 5
Unattended: ready
Lane: any
Filed: 2026-12-26

The likelihood penalty and the joint visualizer accept `None` entries in `positions_likelihood_list`. The single-dataset visualizers do not: `autolens/imaging/model/visualizer.py:50` and `autolens/interferometer/model/visualizer.py:48` raise `AttributeError: 'NoneType' object has no attribute 'positions'`.

Reproduced on `main` (0309492035d2) for both. By reading only, lines 133 and 136 of the same files have the same gap.

Source: cloud Remodelling shift, 2026-12-26; filed at the human's request.
