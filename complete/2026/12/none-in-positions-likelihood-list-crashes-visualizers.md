- completed: 2026-12-26
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/989
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/667

One of seven fixes in PyAutoLens#989, merged on 2026-12-26 on the human's word in chat. Its pending release is tracked in `galaxy-model-visibilities-drop-ordinary-light.md`.

- **Witness met:** `visualize_before_fit` skips the `None` entries and draws the positions that exist. Lists with different numbers of positions work too.
- An empty positions list no longer writes an empty figure.

## Original prompt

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
