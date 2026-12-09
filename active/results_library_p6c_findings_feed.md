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
