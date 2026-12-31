# Prior configs: drop the duplicate variant entries from the HowTo and test workspaces too

Type: maintenance
Target: workspaces
Repos:
- HowToGalaxy
- HowToLens
- autogalaxy_workspace_test
- autolens_workspace_test
Difficulty: small
Autonomy: supervised
Priority: low
Status: draft
Consequence: judge
Witness: The priors af.Model resolves for every public light profile are identical before and after in each repository.
Review-minutes: 8
Unattended: ready
Lane: any
Filed: 2026-12-31

Found by the Homeostasis shift 2026-12-31-pm2.

autogalaxy_workspace#302 and autolens_workspace#780 cut 129 duplicate prior entries to 2 each. HowToGalaxy, HowToLens and both `*_workspace_test` repositories hold the same files under `config/priors/light/{linear,operated,linear_operated}`. Do the same there with the same proof: compare type, limits, mean, sigma and width modifier for every public class, and keep `sigma` of the operated and linear-operated `Gaussian`.

`HowToGalaxy/config/priors/light/shapelets/` is probably never read (wrong folder); check it and remove it.
