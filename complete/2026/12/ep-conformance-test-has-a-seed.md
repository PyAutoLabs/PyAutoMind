- completed: 2026-12-30
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1919
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/677
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1919

Cloud Growth shift of 2026-12-29. Merged on the human's command in chat ("Merge last night prs").

- **What changed:** The expectation propagation conformance test has a seed.

## Original prompt

# The SMC test of EP conformance fails by chance about once in 6,000 runs

Type: test
Target: PyAutoFit
Repos:
- PyAutoFit
Difficulty: small
Autonomy: supervised
Priority: low
Status: formalised
Consequence: judge
Witness: the initial points in `test_search_samples_the_cavity` are the same in every run, for each search which it covers.
Review-minutes: 9
Unattended: ready
Lane: any

`test_autofit/graphical/functionality/test_ep_conformance.py::test_search_samples_the_cavity[SMC]` checks that no initial point is further out than a probability of 1e-6 in either tail. The points are random and have no fixed seed, so it can fail when nothing is wrong. It turned the CI of PyAutoFit#1908 red once (a point at 7.5e-8), a change which does not touch this code.

Measured on `main` at `bfd6a347e`: there are 80 values in each run, which gives a chance of 1.6e-4 to fail. In 1,723 runs the lowest tail probability was 4.7e-6, where about 3.6e-6 is expected if the points are drawn from the cavity as they should be. So the search is right and the limit is what fails.

Seed the points in the test, without a change of what the searches do by default. Check the other searches of this test for the same.

Source: CI of PyAutoFit#1908, 2026-12-28.

<!-- formalised by the Intake (Conception) Agent on 2026-12-28 from file:/home/user/shift/scratch/file5/smc.txt -->
