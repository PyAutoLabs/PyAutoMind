- completed: 2027-01-02
- library-pr: https://github.com/PyAutoLabs/PyAutoCTI/pull/143
- library-pr: https://github.com/PyAutoLabs/PyAutoHeart/pull/430
- workspace-pr: https://github.com/PyAutoLabs/autogalaxy_workspace/pull/305
- workspace-pr: https://github.com/PyAutoLabs/autolens_workspace/pull/784
- workspace-pr: https://github.com/PyAutoLabs/autofit_inference/pull/31

Five questions left by cloud shift 2027-01-01-pm, each answered "yes" by the human on 2027-01-02 ("Yes to all fix and prm"). No issue, no prompt. The code changes were reviewed by a separate agent; the config entries and the wiki line were not.

- **`correlated_nd@2` stays at 200 NSS live points.** Recorded in the wiki of autofit_inference.
- **A library checkout which git could not read holds a release.** Heart gives the STALE reason `lib_unread`, and the release paths need GREEN. Development ships are not held. A library with no checkout on the machine is not held. The same rule in the preflight of `release validate` is PyAutoBrain#987, open when this was written.
- **The config check compares `config/priors/`.** Also PyAutoBrain#987; it compares the workspaces of PyAutoLens with the priors of PyAutoGalaxy. 110 missing entries were added to autogalaxy_workspace and 79 to autolens_workspace, with the library's values; no model changes. The HowTo repositories were not compared.
- **A pixel line is centred on its warm pixel.** `Dataset1D.from_pixel_line_dict` put the first entry there. A line which begins with the warm pixel is no longer placed right.
- **A CTI flat field lights only the first region on purpose.** Said in the docs and held by a test; no change of behaviour.
