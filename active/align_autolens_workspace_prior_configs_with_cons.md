# Align autolens_workspace prior configs with Constant redshift defaults

Type: bug
Target: autolens_workspace
Repos:
- PyAutoGalaxy
- autogalaxy_workspace
- PyAutoLens
- autolens_workspace
Difficulty: small
Autonomy: safe
Priority: normal
Status: formalised
Issued: 2026-12-08
Consequence: judge
Witness: in an autolens_workspace run, af.Model(al.mp.NFWMCRLudlowSph).prior_count excludes redshift_object and redshift_source, and no file under autolens_workspace/config/priors gives H0, Om0, redshift_object or redshift_source a non-Constant prior
Review-minutes: 9
Unattended: ready
Lane: any

Align autolens_workspace prior configs with Constant redshift defaults

Type: bug
Target: autolens_workspace
Repos: autolens_workspace
Difficulty: small
Consequence: judge
Lane: any
Witness: in an autolens_workspace run, af.Model(al.mp.NFWMCRLudlowSph).prior_count excludes redshift_object and redshift_source, and no file under autolens_workspace/config/priors gives H0, Om0, redshift_object or redshift_source a non-Constant prior

Follow-up to PyAutoGalaxy#839 / PR PyAutoGalaxy#841 (2026-12-08), which makes H0, Om0, redshift_object and redshift_source Constant at the constructor default in every library profile prior config. autolens_workspace ships its own prior configs that override the library inside the workspace, and they still give redshift_object / redshift_source Uniform(0, 1) priors in config/priors/mass/dark/{nfw_mcr,nfw_mcr_scatter,nfw_truncated_mcr,nfw_truncated_mcr_scatter,gnfw_mcr,gnfw_virial_mass_conc}.yaml and config/priors/mass/point/smbh.yaml. Until they match, the library fix does not reach workspace runs for those profiles (dPIE has no workspace override, so its H0/Om0 fix already applies).

Fix: set those keys to type Constant with the constructor defaults (redshift_object 0.5, redshift_source 1.0), or delete the workspace entries so the library default applies, whichever keeps the workspace config files consistent with how the rest are maintained. Check autogalaxy_workspace and the *_workspace_test repos for the same overrides. Ship after PyAutoGalaxy#841 merges (library first). Also note PyAutoLens test_autolens/config/priors/dark_mass_profiles.yaml still lists redshift priors in an old-style test config; tests pass, so align only if trivial.

<!-- formalised by the Intake (Conception) Agent on 2026-12-08 from user-intake -->
