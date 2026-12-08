## colab-url-check-advice
- issue: https://github.com/PyAutoLabs/PyAutoHeart/issues/397
- completed: 2026-12-08
- library-pr: https://github.com/PyAutoLabs/PyAutoHeart/pull/398

- url_check.sh: the `/blob/release/` and workspace `/blob/main/` Colab messages now name `/blob/latest-release/` (follow-up to PyAutoHands#350); the bumper comment is rewritten. The `/tree/release/` rule is a GitHub link, not Colab, and keeps its advice.
- New test: `blob/latest-release/` Colab links pass the check. Heart tests 1771 passed.

## Original prompt

# url_check.sh still tells people to use a date-tagged Colab URL

Type: bug
Target: PyAutoHeart
Repos:
- PyAutoHeart
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: glance
Issued: 2026-12-08
Issue: https://github.com/PyAutoLabs/PyAutoHeart/issues/397
Witness: `heart/checks/url_check.sh` messages for `/blob/release/` and `/blob/main/` workspace Colab URLs name `/blob/latest-release/` as the fix, and its tests pass

Request (human, 2026-12-08, after PyAutoHands#350): sort the follow-up "Heart's url_check.sh still tells people to 'use a date-tagged version', which is now the wrong advice."

## Situation

- PyAutoHands#350 (merged 2026-12-08) moved library Colab links to `.../blob/latest-release/...`. The release moves each workspace's `latest-release` branch to the new tag (PyAutoHands#351).
- `heart/checks/url_check.sh` line 25 flags `/blob/release/` with "(use a date-tagged version)". Line 30 flags workspace `/blob/main/` with "(use a date-tagged version — the release bumper skips main)". The comment near line 28 explains the old bumper design.
- Line 47's `/tree/release/` rule has the same wording.

## Goal

The advice names `/blob/latest-release/` (dated tags remain valid for workspace-internal links). Keep `/blob/release/` and `/blob/main/` flagged. Update the comments and any tests that match the message text.
