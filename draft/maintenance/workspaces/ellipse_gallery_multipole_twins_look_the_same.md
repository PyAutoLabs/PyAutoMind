# Ellipse gallery: the multipole and the scaled multipole figures are the same picture

Type: maintenance
Target: workspaces
Repos:
- autogalaxy_visualization
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: glance
Witness: the `multipole` and `multipole_scaled` figures of the ellipse gallery differ visibly.
Review-minutes: 5
Unattended: ready
Lane: any
Filed: 2027-01-01

A critique for the Eyes agent. `scripts/ellipse/visualization.py` draws both with `major_axis = 1.0`, where the scaled multipole equals the plain one, so the pair shows nothing. With a major axis of 0.5 they differ. Draw the pair at such a value and render the two scenarios again with the released libraries.

On a machine with its own `/etc/matplotlib/matplotlibrc`, set `MATPLOTLIBRC` to the file of matplotlib: fonts and resolution change otherwise.

Source: cloud shift 2027-01-01-pm, autogalaxy_visualization#9.
