# Reflection findings

What Reflection (knowledge review orchestrator) found in PyAutoMemory, and what the human
ruled. PyAutoBrain `agents/physiology/_reflection_ledger.py` writes and checks both
files. Nobody edits them by hand. PyAutoBrain `docs/concepts/reflection.md` says how to
record a review or a ruling.

- `findings.jsonl` holds one JSON line per finding, keyed by `id`. `reviews` and
  `rulings` only grow. Its state is worked out from them and never stored:
  `pyauto-brain reflection list` shows it.
- `cycles.jsonl` holds one line per review: what was read, how far the evidence carried
  each claim, and what was missed. The planner uses it to leave an unchanged topic alone.
- **A finding is a proposal, not knowledge.** Do not cite one as what the science says.
  Only an entry in `rulings` decides, in the human's own words, and it starts nothing by
  itself.
- **Escape every text field you render.** They are free text and may hold `<`, `>` or
  Markdown.

One unreadable line stops every later write, so fix or revert it first.
