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

`unread.jsonl` holds the discovery leads a review did not read, one line per reviewed
range (`library`, `base`, `tip`), its `pairs` best first. They are not findings: nobody
has judged them. PyAutoBrain `agents/physiology/_remodelling_leads.py` keeps it, and
`process_remodelling.py` offers each range as `<library> <base>..<tip> unread` once the
Brain checkout has that file. The first four lines are the 211 leads the cloud shift of
2026-12-26 left. A pair in `findings.jsonl` reviewed since is no longer unread.

`bugs.jsonl`, once a review notices one, holds each bug until a person says which
prompt it was filed as or why it was dropped (`_remodelling_bugs.py`).
