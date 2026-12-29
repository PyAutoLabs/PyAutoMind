## retire-unused-names

- completed: 2026-12-29
- library-pr: https://github.com/PyAutoLabs/PyAutoNerves/pull/233
- pending-release: PyAutoNerves@https://github.com/PyAutoLabs/PyAutoNerves/pull/233

From the first Digestion (software waste orchestrator) inspection. Merged on the human's command in chat ("Prm").

- **What changed:** `make_config_for_class`, `Site.check_cpu_job`, `Site.cpu_partitions` and `Partition.accepts_cpu_jobs` keep working and give a `FutureWarning`. `Config.push_site` and `Config.site` are gone: use `load_site(site_path(name, config_paths=conf.instance.paths))`.
- **Kept:** `Site.energy_accounting`, which the human plans to implement soon.
- **Not checked:** the private repositories ECLIPSE_lens_catalogue, euclid_assistant and pyauto_results_site were not searched before the merge. A `push_site` call there now fails with an `AttributeError`.
- **Still open:** taking the four deprecated names out needs its own approval.

## Original prompt

# Deprecate four unused PyAutoNerves names and remove Config.push_site

Type: refactor
Target: autonerves
Repos:
- PyAutoNerves
Difficulty: small
Autonomy: human-required
Priority: normal
Status: formalised
Consequence: judge
Witness: test_autonerves and PyAutoFit's test_autofit/campaign pass, and importing every PyAuto library raises no FutureWarning.
Unattended: never
Lane: any

The first Digestion (software waste orchestrator) inspection found these, and the human
decided on them in chat on 2026-12-29. The change is written and tested on the PyAutoNerves
branch `claude/vigilant-einstein-2qv0zs`: https://github.com/PyAutoLabs/PyAutoNerves/pull/233.

## Deprecate: "1 yes"

Each keeps working and gives a `FutureWarning`. Removing them later needs its own approval.

- `make_config_for_class`, and with it the constant `default_prior`.
- `Site.check_cpu_job`, `Site.cpu_partitions` and `Partition.accepts_cpu_jobs`. PyAutoFit's
  `autofit.campaign.lint.check_partitions` is the check that campaigns use.

Digestion-finding: PyAutoNerves:autonerves/json_prior/config.py::make_config_for_class
Digestion-approval: 098769acc9bd

Digestion-finding: PyAutoNerves:autonerves/site_config.py::Site.check_cpu_job
Digestion-approval: bdb507730c83

Digestion-finding: PyAutoNerves:autonerves/site_config.py::Partition.accepts_cpu_jobs
Digestion-approval: eccfa205bfd0

Digestion-finding: PyAutoNerves:autonerves/site_config.py::Site.cpu_partitions
Digestion-approval: fdc941c777cc

## Remove: "2 is it used much it can go if no evidence of use i don't use it"

`Config.push_site`, and the `Config.site` attribute it set. Fifty repositories were searched
and only its own tests called it. PyAutoFit uses `load_site(site_path(name))`. Three private
repositories were not searched: ECLIPSE_lens_catalogue, euclid_assistant and
pyauto_results_site. It has been on PyPI since 2026.11.1.1, so the release notes should say
what replaces it.

Digestion did not approve this one: its ledger holds a removal of a public name that was
not deprecated first. The human's words above are the approval.

## Keep: "3 keep it we will implement this soon"

`Site.energy_accounting` stays. The change does not touch it.

## Before merging

- Search the three private repositories for the five names.
- A human merges the PR.
- Then run `pyauto-brain digestion result "<id>" shipped <PR URL> --write` for each of the
  four deprecations.
