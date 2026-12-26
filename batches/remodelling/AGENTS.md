# Remodelling findings

`findings.jsonl` holds one JSON line per pair of files in one library, keyed by
`id`. PyAutoBrain `agents/physiology/_remodelling_findings.py` writes and checks it.
Nobody edits it by hand. PyAutoBrain `docs/concepts/remodelling.md` says how to
record a review or a ruling.

- `reviews` and `rulings` only grow. A finding's state is worked out from them and
  never stored. `_remodelling_findings.py --mind . list` shows it.
- **A review is a reviewer's judgement, not a decision.** Only an entry in
  `rulings` decides, in the human's own words. An approval starts nothing by itself.
  Each ruling names the exact review it answered.
- **Unknown is null**, never 0.
- **Escape every text field you render.** Reasons, notes and rulings are free text
  and may hold `<`, `>` or Markdown.

One unreadable line stops every later write, so fix or revert it first.

`unread_leads_2026-12-26.jsonl` lists the 211 discovery leads that shift did not
read, one per line, most joint edits first within each library. They are not
findings: nobody has judged them. `process_remodelling.py` starts at the last
reviewed tip, so it never offers them. To read them, name the row's `base` with a
newer tip in a brief, or run discovery on the row's `base` and `tip` by hand and
`record` the assessment. A pair in `findings.jsonl` reviewed since is no longer unread.
