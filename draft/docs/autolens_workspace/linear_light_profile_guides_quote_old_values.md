# Linear light profile guides quote values the scripts no longer print

Type: docs
Target: autolens_workspace
Repos:
- autolens_workspace
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: each value quoted in the imaging and interferometer guides below is what the script prints with the PyAutoGalaxy that has one default `radius_break` of 0.025.
Review-minutes: 5
Unattended: ready
Lane: any
Filed: 2026-12-31

PyAutoGalaxy#942 (one default `radius_break` of 0.025, merged 2027-01-01) changes these values. Do this after it is released. The two intensities were wrong before it too. Measured on 2026-12-31 with both defaults, on datasets simulated that day:

| Guide (`scripts/...`) | Text says | Prints, 0.01 | Prints, 0.025 |
|---|---|---|---|
| `imaging/features/linear_light_profiles/fit.py` | bulge intensity ~0.75 | 2.013 | 2.012 |
| `interferometer/features/linear_light_profiles/fit.py` | source intensity ~0.3 | 28.5 | 21.1 |
| `multi_galaxy/features/linear_light_profiles/fit.py` | log likelihood 12399.8 | 12443.1 | 12449.7 |
| the same, truth tracer from `tracer.json` | 12583.4 | not run | 12609.3 |

- The simulators draw new noise on every run, which changes a log likelihood by about 100 (two runs of the multi-galaxy guide gave 12347 and 12450). So its 12399.8 and 12583.4 are not out of date, but the text should say that they vary.
- What is wrong there is the explanation: the gap to the truth (~180 in the text, 160 on 2026-12-31) "is the price of solving the source's intensity linearly rather than knowing it". The solve picks the intensities which fit best, so with the true shapes it should do about as well as the truth or better, and one `radius_break` closes only 7 of the 160. Find the cause (compare the fitted tracer with `tracer.json`, for example the extra galaxy, which the fit leaves out), then correct the text.
- The interferometer guide fits another source than its dataset has: `effective_radius=0.1, sersic_index=1.0`, while `interferometer/simulator.py` uses 1.0 and 2.5 (intensity 10). Give the fit the shape of the simulator, or say that it is wrong on purpose.
- Check the same guides in `group/`.

Source: cloud session 2026-12-31, while checking which guides the `radius_break` change affects.

**Built on 2027-01-01, not merged:** branch `claude/quirky-mayer-ohrtpo` of autolens_workspace, autolens_workspace#782. Merge it after the next release. Do not start it again. The cause of the multi-galaxy gap is the light of the extra galaxy outside its noise-scaled mask: without that galaxy the truth gives 12447.0 and the solve 12449.7, and with it added to the fit the solve gives 12612.7. `interferometer/fit.py` had an intensity of 0.3 instead of 10 and is corrected too. `group/` quotes no values.
