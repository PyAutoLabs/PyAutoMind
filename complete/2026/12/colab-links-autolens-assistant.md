- completed: 2026-12-27
- pr: https://github.com/PyAutoLabs/PyAutoHands/pull/361
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/669

Cloud Growth shift of 2026-12-27. Merged on the human's approval in chat ("Yes do it all prm I approve").

- **What changed:** each release updates the Colab links in `autolens_assistant` (d934888). `autocti_assistant` is left out until releases tag it (df15c29).
- **Still to do:** the two links on `README.md` line 11 and `docs/setup/first_prompts.md` line 53 use `blob/main` and need pinning once. It is asked in the summary issue of the shift.
- **Not tested in a real release run:** rehearsals skip that job.

## Original prompt

# bump_colab_urls.sh: cover autolens_assistant Colab links

Type: feature
Target: pyautohands
Repos:
- PyAutoHands
Themes:
- release
- colab
Difficulty: small
Autonomy: safe
Priority: normal
Status: draft
Consequence: judge
Review-minutes: 5
Unattended: safe
Lane: any
Follows: (unblocked 2026-09-26) PyAutoMind/complete/2026/09/cosmos-web-ring-greeting.md (PyAutoBrain#419, autolens_assistant#137 merged 2026-09-26)
Filed: 2026-09-26

## Why

`autohands/bump_colab_urls.sh` (run from `release.yml`) rewrites the `blob/<tag>/` part of
Colab links only for `autofit/autogalaxy/autolens_workspace`, `HowToGalaxy`, `HowToLens`
and `HowToFit`. The COSMOS-Web Ring greeting (#136) adds a Colab notebook to
`autolens_assistant` (`docs/colab/cosmos_web_ring_colab.ipynb`) linked from its README and
from jamesnightingale.net, so its links would stay on `main` or go stale at each release.

## Plan

Add `autolens_assistant` (and its sibling `*_assistant` repos that gain notebooks) to the
script's repo pattern; add the assistant README to whatever file list it rewrites; test
with the release dry-run.
