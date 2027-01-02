- completed: 2027-01-02
- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/986

Built by cloud shift 2027-01-01-pm, no issue. Reviewed by a separate agent. Merged on the human's command ("Yes to all fix and prm").

The checks say which values they could not read. The human ruled on 2027-01-02 that a library checkout which could not be read holds a release.

## Original prompt

# Brain: two checks which pass over what they did not read

Type: maintenance
Target: pyautobrain
Repos:
- PyAutoBrain
Difficulty: small
Autonomy: supervised
Priority: normal
Status: draft
Consequence: judge
Witness: validate.sh lists a null dirty or behind count under unknowns, and the hygiene config check reports a key missing from a visualize/ file and from autocti_workspace.
Review-minutes: 8
Unattended: ready
Lane: any
Filed: 2026-12-31

Found by the Homeostasis shift 2026-12-31-pm2.

1. `agents/conductors/release/validate.sh`, about lines 357 and 369: `None` for `dirty_real`, `dirty_files` or `behind` counts as 0. The comment there says that an absent key means clean. Since PyAutoHeart#429 Heart writes null when it could not read the checkout, so null now means unread. Tell an absent key from a null value, and list null under `unknowns`. Whether an unread checkout should hold a release is a question for the human, asked in PyAutoHeart#429.
2. `agents/conductors/hygiene/_hygiene_config.py`, `diff_detail`: it reads only `config/*.yaml`, not sub-folders, so it misses keys missing from `config/visualize/*.yaml`. `PAIRS` has no entry for autocti_workspace and the HowTo repositories.
3. The `slow:unit` findings show a 7-run median, so a test fixed days ago stays listed: the PyAutoCTI ones were already fast in the run of 29 December. Show the newest run beside the median.
4. `autonomic check` reports `two-writers` for a reviewer's scratch checkout, which reviewers change on purpose for mutation tests. It was a false alarm each time in this shift (5 checkouts). `start` could take the path of a reviewer as one which may change.
