# profile-prior-constant-cosmology

Made `H0`, `Om0`, `redshift_object` and `redshift_source` `Constant` at the constructor default in every PyAutoGalaxy profile prior config (14 files, 20 profiles), so `af.Model(profile)` never samples model constants by default. Root cause found in the health chat on 2026-12-08: `dPIEMassSph` sampled `H0`/`Om0`, which JAX traced into `FlatLambdaCDM`'s NumPy path and broke Heart Release Integrate (autolens_workspace#737/#738).

- PR: PyAutoGalaxy#841 (merged 2026-12-08, `298d00855c`); issue PyAutoGalaxy#839.
- Guard test: `test_autogalaxy/test_priors_config.py::test__cosmology_and_redshift_arguments_are_constant_at_constructor_default`; witness `af.Model(ag.mp.dPIEMassSph).prior_count == 5` passes.
- PyAutoGalaxy 2817 passed, PyAutoLens 1332 passed, 4 autolens_workspace scripts pass under smoke settings.
- User-visible: these profiles' model identifiers changed, so re-running an existing default-prior search starts a new output folder.
- Shipped under the human Heart RED development-only override (health chat, "Override for both").
- Follow-up: `draft/bug/autolens_workspace/align_autolens_workspace_prior_configs_with_cons.md` (workspace prior configs still free the redshifts for 7 profiles).

- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/841

## Original prompt

# Profile prior configs: make cosmology and redshift constructor arguments Constant by default

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
- autolens_workspace
Difficulty: medium
Autonomy: safe
Priority: normal
Status: formalised
Issued: 2026-12-08
Consequence: judge
Witness: af.Model(al.mp.dPIEMassSph).prior_count is 5 (centre x2, sigma, r_core, r_cut) and a new PyAutoGalaxy test fails if any profile prior config gives H0, Om0, redshift_object or redshift_source a non-Constant prior
Review-minutes: 9
Unattended: ready
Lane: any

Profile prior configs: make cosmology and redshift constructor arguments Constant by default

Type: bug
Target: autogalaxy
Repos: PyAutoGalaxy, autolens_workspace
Difficulty: medium
Consequence: judge
Lane: any
Witness: af.Model(al.mp.dPIEMassSph).prior_count is 5 (centre x2, sigma, r_core, r_cut) and a new PyAutoGalaxy test fails if any profile prior config gives H0, Om0, redshift_object or redshift_source a non-Constant prior

Human (health chat, 2026-12-08): "it is also good we spotted the issue with the cosmology not being fixed and that is something we should intake a task to address properly. In my opinion the default config on dPIE and any other profile should have those parameters as Constants so it is always the default."

Evidence: PyAutoGalaxy autogalaxy/config/priors/mass/total/dual_pseudo_isothermal_mass.yaml gives dPIEMass and dPIEMassSph H0 and Om0 as UniformPrior (50-100, 0.1-0.5), so af.Model(al.mp.dPIEMassSph) has 9 free parameters and JAX traces H0 into the FlatLambdaCDM numpy path (TracerArrayConversionError at autogalaxy/cosmology/model.py:596). That is the cause of autolens_workspace#737 and the Heart Release Integrate failure (run 47810327120). Precedent: config/priors/cosmology.yaml already makes FlatLambdaCDM H0 and Om0 Constant.

Same pattern: redshift_object and redshift_source are UniformPrior(0,1) on about 20 profiles: cNFWMCRLudlow and Sph, cNFWMCRScatterLudlow and Sph, gNFWMCRLudlow, gNFWVirialMassConcSph, KaplinghatCoredNFWMCRLudlowSph, NFWMCRDuffySph, NFWMCRLudlow and Sph, NFWMCRScatterLudlowSph, NFWTruncatedMCRDuffySph, NFWTruncatedMCRLudlowSph, NFWTruncatedMCRScatterLudlowSph, NFWVirialMassConcSph, YangSIDMMCRLudlowSph, SMBH, SMBHBinary, dPIEMass and Sph. Workspace scripts pin them by hand today (group/start_here.py, weak/features/strong_lensing/a2744.py, the group sensitivity example after autolens_workspace#737).

Fix: set H0, Om0, redshift_object and redshift_source to type Constant in every profile prior config, with value equal to the constructor default, so af.Model(profile) never samples them unless a user sets a prior explicitly. Add a test that walks every profile prior config and fails if any cosmology or redshift constructor argument is a non-Constant prior. Check af.Model prior_count changes and any test or workspace script that relied on them being free. Afterwards the hand pins in workspace scripts become redundant; decide whether to keep them as documentation or remove them.

Decision for the human at start_dev: redshifts in scope alongside H0/Om0 (recommended), or H0/Om0 only.

<!-- formalised by the Intake (Conception) Agent on 2026-12-08 from user-intake -->
