- issue: https://github.com/PyAutoLabs/PyAutoHeart/issues/392
- completed: 2026-12-02
- library-pr: https://github.com/PyAutoLabs/PyAutoHeart/pull/393
- summary: heart-health.yml and url-check.yml found their tracking issues with `gh issue list --search '"[heart-health]"'` / `'"[url-check]"'`. GitHub search drops the brackets and searches bodies, so a green run closed any open issue mentioning the name (plan issue Heart#380 on 2026-11-30, which turned Mind's Registry Reconcile red). Both the open/update and close steps of both workflows now search `in:title` and keep titles starting with the exact prefix (`-L 100`). Workflow files only.
- witness: read-only dry run of the edited commands on the live tracker: heart-health → #391 only, url-check → #10 only; at state all the heart-health selector excludes #380 and #368 (the old url-check search also matched #261, #20, #39, #53, #151). YAML parses. Workflow-reading tests 164 passed; the 4 test_health_writeback.py failures are identical on main (`python: command not found` on the laptop). Heart dev gate GREEN; CI green (pytest 3.12, 3.13).
- traps: `gh issue list --search '"[x]"'` is a free-text search, not a title match; filter on `.title | startswith(...)` in jq.

## Original prompt

# heart-health auto-closer closes any open Heart issue whose body mentions heart-health

Type: bug
Target: PyAutoHeart
Repos:
- PyAutoHeart
Difficulty: small
Autonomy: supervised
Priority: medium
Status: formalised
Filed: 2026-12-02
Issued: 2026-12-02
Issue: https://github.com/PyAutoLabs/PyAutoHeart/issues/392
Consequence: judge
Review-minutes: 10
Unattended: no
Lane: any
Witness: a dry run of the new selector against the live tracker lists only issues titled `[heart-health] …`; Heart#380 (body mentions `heart-health.yml`, title does not) is not selected; the open/update step finds the same single tracking issue as before.

## Original request (human, 2026-12-02)

> Plan the 3 bugs

(From the /health review the same day: "Heart's health workflow closes issues it shouldn't.")

## What happened

`.github/workflows/heart-health.yml`, step "Close [heart-health] issue when clean" (around line 360):

```bash
for n in $(gh issue list --search '"[heart-health]"' --state open --json number --jq '.[].number'); do
  gh issue close "$n" --comment "Cloud health checks are green — closing automatically."
done
```

GitHub search drops the brackets and searches titles **and bodies**, so the query matches any
open issue containing the words "heart health". On 2026-11-30 19:55 it closed Heart#380
("plan: CLI noise as a keyed maintenance finding (M7)"), whose body says "two daily
`heart-health.yml` ticks …". That left Mind's `active.md` entry `maintenance-cli-noise-plan`
listing a closed issue, so PyAutoMind's Registry Reconcile workflow went red on 2026-11-30 and
2026-12-02 (`scripts/lifecycle.py issues`).

The "Open or update [heart-health] tracking issue" step uses the same search to find the
existing tracking issue, so it can also comment on the wrong issue.

## Fix (library-first: the workflow is the source)

- Select by title, not free text: `--search 'in:title "heart-health"'` plus an exact jq filter
  `select(.title | startswith("[heart-health]"))`, or select by the `heart-health` label the
  create step already tries to add (falling back to the title filter when the label is missing).
- Use the same selector in both the close step and the open/update step.
- Check `url-check.yml` (line ~116, "Central URL sweep is clean — closing automatically.") for
  the same pattern and fix it the same way if it matches.

## Reproduce

`gh issue list -R PyAutoLabs/PyAutoHeart --search '"[heart-health]"' --state all -L 30` lists
#368 "Fix Heart Health writeback when main advances" alongside the real tracking issues;
any open issue whose body mentions heart-health.yml would be closed on the next green run.

## Out of scope

Heart#380 itself: the human closed its plan out in Mind on 2026-12-02 (all four M7 slices had
shipped), so it stays closed.
