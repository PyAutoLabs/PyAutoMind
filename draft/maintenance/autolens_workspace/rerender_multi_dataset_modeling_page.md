# Re-render the multi_dataset modeling page after the mask loop fix

Type: maintenance
Target: autolens_workspace
Repos:
- autolens_workspace
- autogalaxy_workspace
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Filed: 2026-12-23

`markdown/multi_dataset/modeling.md` in both workspaces was rendered from a fit in which the first waveband held the second's data (PyAutoLabs/autolens_workspace#770). Once each workspace's fix is merged, re-render it with PyAutoHands `generate_markdown.py <project> --only multi_dataset/modeling`. This needs a full sampling run, so time it first and do not run it on the laptop if it takes hours.
