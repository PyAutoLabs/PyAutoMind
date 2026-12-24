## prior-logpdf-physical-density
- completed: 2026-12-24
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1894 (merged 325f2166d8)
- approved: cloud Growth run of 12 bugs, launched by the human 2026-12-24; merged on the human's message "merge the green PRs in the right order"
- review: by the orchestrating session, not a separate review agent; CI green. Before merging, the 15 PRs of the run were merged together and all four library suites run: PyAutoArray, PyAutoGalaxy (3791) and PyAutoLens (1657) passed with no failure; PyAutoFit had only the 18 failures main has in that container. The merged mains equal the tested trees.
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1894
- summary: Public Prior.logpdf and Prior.pdf return the physical density for Uniform, LogUniform and LogGaussian priors. This is one part of PyAutoFit#1498, which stays open: the message-level contract, PriorFactor and logpdf_gradient wait for the design decision in PyAutoFit#1500. The remaining work stays in draft/bug/priors/15_transformed_message_logpdf_jacobian.md. Checks: full suite 4745 passed, with the same 18 container-only failures as main.
