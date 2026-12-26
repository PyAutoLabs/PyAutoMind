- completed: 2026-12-26
- workspace-pr: https://github.com/PyAutoLabs/autocti_visualization/pull/9
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/667

autocti_visualization#9, merged on 2026-12-26 on the human's word in chat.

- **What changed:** a gallery rendered from the library mains records `main@<sha>` for autocti, autoarray and autofit. A value that does not name all three stops the build. PyPI renders are unchanged.
- **Checked:** 19 tests, and the workflow step's shell with the real builder on the 135 committed figures.
- **Not checked:** the workflow itself was not run.
- **Left, not filed:** the workflow header and `AGENTS.md` still say the PyPI render cannot work.

## Original prompt

# autocti_visualization manifest `rendered_with:` shows stale source-checkout versions in mains mode

Type: bug
Target: autocti_visualization
Repos:
- autocti_visualization
Difficulty: easy
Autonomy: supervised
Priority: low
Status: draft
Consequence: judge
Epic: cti-upkeep
Phase: 5
Filed: 2026-10-23
Lane: any

Since autocti_visualization#8, `render.yml` renders from the library mains by
default (autocti is not on PyPI past 2024.11). `gallery/gallery_build.py` still
stamps `gallery/viz_manifest.yaml` `rendered_with:` (and the `GALLERY.md` header,
via `--version-string`'s default) from `<lib>.__version__`. From a source checkout
that is a stale stamp: after render 40032877406 (commit c4a9752, PyAutoCTI
main@2a91ff5) the manifest says `autocti: 2024.11.13.2`, `autoarray: 2026.8.17.1`,
`autofit: 2026.8.17.1`. PyAutoEyes reads this manifest, so the dashboard shows a
2024 autocti for October figures.

Fix: let the builder take the stack identity from the workflow (e.g. a
`--rendered-with` override or env var set by `render.yml` to `main@<sha>` per
library in mains mode), keeping `__version__` for PyPI mode. Check the PyAutoEyes
read contract (`gallery/viz_manifest.yaml` schema 1) accepts a non-version string
there, or extend it together with the organ. The lens/galaxy/fit siblings render
from PyPI and are unaffected.
