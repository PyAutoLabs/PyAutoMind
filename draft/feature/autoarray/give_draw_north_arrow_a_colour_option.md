# Give draw_north_arrow a colour option so the north arrow is readable…

Type: feature
Target: PyAutoArray
Repos:
- PyAutoArray
- PyAutoLens
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Blocked-by: PyAutoLens#956
Consequence: glance
Witness: a positions panel on a white background shows a clearly readable dark north arrow, image panels are pixel-identical to before, and a unit test checks the colour that each kind of panel passes.
Review-minutes: 2
Unattended: ready
Lane: any

Give draw_north_arrow a colour option so the north arrow is readable on white panels

`draw_north_arrow` in `autoarray/plot/utils.py` always draws a white arrow with a black outline. That is clear on images but faint on the white positions panels which PyAutoLens#956 adds it to.

- Add a colour option to `draw_north_arrow`, with the current white and black outline as the default.
- In PyAutoLens, make `draw_north_arrow_from` in `autolens/point/plot/multi_source_plots.py` use the dark version when there is no image under the positions.

Library order: PyAutoArray, then PyAutoLens. The PyAutoLens half needs PyAutoLens#956 merged. Render both kinds of panel and judge them by eye.

<!-- formalised by the Intake (Conception) Agent on 2026-12-22 from file:/tmp/claude-0/s/385619322880/scratchpad/intake/arrow.txt -->
