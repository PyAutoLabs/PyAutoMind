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

Do this after the PyAutoGalaxy change "Give every cored light profile one default radius_break, 0.025" is merged, because it changes these values. The two intensities were wrong before it too. Measured on 2026-12-31 with both defaults, on datasets simulated that day:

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
