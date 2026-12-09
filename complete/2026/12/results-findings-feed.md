Slice 6c of the results-library epic (phase 6, project results website). The results site
gained a front-page timeline of the project's findings and automatic dated build notes; the
assistant gained the finding template and the drafting / confirming rules.

- PyAutoFit#1840 (merged 31bc10f78): `autofit/export/findings.py` (finding parser, feed);
  `site(findings=, project_root=)` and `--findings` / `--project-root` on `site` and `publish`;
  campaign `publish.findings`. Agent drafts are badged "agent draft — not confirmed";
  retracted struck through; malformed files listed under "Findings not shown". Every build
  that sees new or changed results appends one entry to `<site>.feed.jsonl` beside the site.
  A finding's PNG figure (inside the project root, ≤ 5 MB) is the one widening of 6a's
  copy allow-list.
- autolens_assistant#208 (merged 22c78e4ae): `wiki/project/findings/README.md`,
  `_finding_template.md`, the rules in `wiki/project/README.md` (agents draft; only the user
  confirms, and confirming writes `cortex.py log --kind result`), the `start-new-project`
  scaffold, a "results site" section in `wiki/core/operations/results_library.md`; clone
  findings are gitignored like the journal.
- Ruling (human, 2026-12-09): findings live one file each in the project's
  `wiki/project/findings/`; confirming one also writes a dated Cortex `result` entry.
- Pilot: three agent-draft findings from sdssj0946_subhalo_v2's journal (scratch only,
  `Science/scratch/results_site_p6c/`); 36 results, all 22 finding links resolve, build 45 s.
  Whether they go into the project is the human's call.
- Follow-ups: 6d hosting (human decisions), 6e assistant wiring of `al_build_results_library`.

- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1840

## Original prompt

# Results library 6c — findings record and dated feed on the results site

Type: feature
Target: PyAutoFit
Repos:
- PyAutoFit
- autolens_assistant
Themes:
- results
Difficulty: medium
Autonomy: human-required
Priority: high
Status: formalised
Filed: 2026-12-09
Issued: 2026-12-09
Issue: https://github.com/PyAutoLabs/PyAutoFit/issues/1839
Epic: results-library
Phase: 6c
Consequence: judge
Witness: a site built with a findings folder holding one confirmed finding, one agent draft and one malformed file shows the confirmed one as confirmed and the draft marked as an unconfirmed agent draft, newest first, each opening a page that links to its evidence result pages; the malformed file is reported and not rendered; and of three builds, the one after one new completed and one new failed result appends exactly one automatic dated feed entry naming them, while a build with nothing new appends none
Review-minutes: 14
Unattended: no
Lane: any

Slice 6c of phase 6. The phase map, with the design, the rulings not to reopen and the
findings-home ruling of 2026-12-09, is
`draft/feature/autofit/results_library_p6_project_results_website.md`. 6a (site,
PyAutoFit#1836) and 6b (publish, PyAutoFit#1838) are merged. Do not start 6d–6e.

## Scope (from the phase map)

> **6c — findings record and dated feed (PyAutoFit export + autolens_assistant project
> template).** The record format, the front-page timeline, the automatic digest entry,
> and the confirmed / agent-draft distinction.

Rulings that bind this slice:

- Findings live one file each in the project's `wiki/project/findings/`, drafts and
  confirmed alike; confirming one also writes a dated Cortex `result` entry linking to
  the file (human, 2026-12-09).
- Cortex: "Never write a result or a lesson the human did not say." Agents may draft a
  finding in the project; only a confirmed one is shown as confirmed or reaches the
  ledger.
- The automatic entry is factual and needs no author; it is never shown as a finding.

## Original request (verbatim, 2026-12-09)

> continue

(after 6b was merged and closed; the human then chose "Project files + ledger" for where
findings live.)
