# Digestion records

What Digestion (software waste orchestrator) looked at, and what was decided.
PyAutoBrain `agents/physiology/_digestion_findings.py` writes and checks both files, and
nobody edits them by hand. PyAutoBrain `docs/concepts/digestion.md` says how to use them.

- `findings.jsonl` has one line per subject, keyed by `id`. `reviews`, `rulings` and
  `results` only grow. A subject's state is worked out from them and never stored:
  `pyauto-brain digestion list` shows it.
- `cycles.jsonl` has one line per inspection, so one that found nothing is remembered too.
- **A review is a reviewer's judgement, not a decision.** Only an entry in `rulings`
  decides, in the human's own words. Nothing here deletes or condemns anything. Condemned
  material is in `condemned.md`.
- **Unknown is null**, never 0.
- **Escape every text field you render.** Reasons and rulings are free text.

One unreadable line stops every later write, so fix or revert it first.
