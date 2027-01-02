- completed: 2027-01-02
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1925
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1925

Built by cloud shift 2027-01-01-pm, no issue. Reviewed by a separate agent. Merged on the human's command ("Yes to all fix and prm").

Reproduced: the region where a search starts can lie wholly outside an assertion, and the search then drew for ever. It now raises an error which names the assertion. Assertions which are possible alone but not together still loop, with a warning.

## Original prompt

# An Emcee fit with a model assertion ran 16 minutes without its first update

Type: bug
Target: autofit
Repos:
- PyAutoFit
Difficulty: small
Autonomy: supervised
Priority: low
Status: formalised
Consequence: judge
Witness: an Emcee fit of a one-dimensional Gaussian with `sigma < 4.5` asserted finishes in about the time of the fit without the assertion, or the reason it cannot is documented.
Review-minutes: 4
Unattended: ready
Lane: any
Filed: 2026-12-31

Seen once, on `main` (PyAutoFit `0660a2cd8`), by the reviewer of PyAutoFit#1921: a small Emcee fit with the assertion `sigma < 4.5` used one core for over 16 minutes and never reached its first update. The cause was not looked into, and the run was stopped. DynestyStatic and Nautilus fits with a model assertion finish.

Start by reproducing it, and find out whether it is slow or never ends.

Source: cloud shift 2026-12-31-pm, final review of PyAutoFit#1921.
