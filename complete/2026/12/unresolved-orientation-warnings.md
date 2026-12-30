- completed: 2026-12-30
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/995
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/675
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/995

Cloud Growth shift of 2026-12-29. Merged on the human's command in chat ("Merge last night prs").

- **What changed:** A twin setup of unresolved orientation warns if its noise map or PSF is north-up.
- **Note:** The first part, the same warning of `aa.Imaging`, merged in PyAutoArray#803.

## Original prompt

# Arrays of unresolved orientation are accepted with north-up data

Type: bug
Target: PyAutoArray
Repos:
- PyAutoArray
- PyAutoLens
Themes:
- orientation
- twins
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: `aa.Imaging` with north-up data and an asymmetric noise map or PSF of unresolved orientation gives the chosen message, and so does a twin setup of unresolved orientation given a north-up noise map; round PSFs and plain arrays give nothing new.
Review-minutes: 6
Unattended: ready
Lane: any

PyAutoLens#991 makes north-up twins refuse a noise map or PSF loaded with `orientation="native"` whose rows were never resolved. Two gaps remained, both without a message. **The first is done, only the second is to do:**

1. **`aa.Imaging`** accepts such a noise map or PSF with north-up data, so an ordinary fit can use an upside-down PSF. The human decided on 2026-12-28 that it **warns** and does not refuse. Merged in PyAutoArray#803.
2. **The mirror case for twins** (still to do): a setup of unresolved orientation accepts a north-up noise map.

Use the test of PyAutoLens#991, which accepts arrays that are the same upside down.

Source: cloud Growth shift of 2026-12-27 (PyAutoMind#670).

<!-- formalised by the Intake (Conception) Agent on 2026-12-28 from file:/tmp/claude-0/s/430080212897/scratchpad/file2/orientation_gaps.md -->
