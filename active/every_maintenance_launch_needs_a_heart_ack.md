# Every maintenance launch needs a heart-ack for the same STALE release reason

Type: research
Target: PyAutoBrain
Repos:
- PyAutoBrain
- PyAutoHeart
Difficulty: medium
Autonomy: safe
Priority: low
Status: formalised
Issued: 2026-12-01
Consequence: judge
Witness: A recorded ruling. If (a) or (b), `brief --check` accepts a maintenance brief with no `heart-ack:` when this is the only STALE reason, and still refuses on any other reason.
Review-minutes: 9
Unattended: never
Lane: local-dev

## What happened

Launching maintenance shift 2026-11-30-pm, `brief --check` refused for a missing `heart-ack:`. Heart read STALE, score 85, with one reason: "release validation incomplete: no rehearsal for current source". The `release` maintenance source is also always "STALE: listed, never filed or cleared". This reason holds between every release, so every maintenance launch needs the same hand-typed acknowledgement.

## The decision

Choose one:
(a) maintenance shifts leave the release-rehearsal evidence gap out of leg 4, since their tasks never touch the release path;
(b) a standing heart-ack for that one reason, recorded once with an expiry (for example until the next release);
(c) leave it as is.
Read AUTONOMY.md "leg 4 under a batch launch" (rulings of 2026-11-27) first. This is a ruling for the human; it builds nothing until ruled.

<!-- formalised by the Intake (Conception) Agent on 2026-11-30 from file:/tmp/claude-1000/-home-jammy-Code-PyAutoLabs/c5a0a3ac-2339-45ec-9b8d-7385056160ab/scratchpad/intake5/5_release_stale_heart_ack.md -->
