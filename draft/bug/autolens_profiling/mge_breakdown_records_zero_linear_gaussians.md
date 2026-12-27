# The MGE breakdown records 0 linear Gaussians for a model with 40

Type: bug
Target: autolens_profiling
Repos:
- autolens_profiling
Difficulty: small
Autonomy: safe
Priority: low
Status: formalised
Consequence: glance
Witness: `python scripts/imaging/mge/likelihood_breakdown.py --instrument jwst` records `linear_gaussians: 40`.
Review-minutes: 3
Unattended: ready
Lane: any
Filed: 2026-12-27

`scripts/imaging/mge/likelihood_breakdown.py` counts them with `tracer.cls_list_from(cls=al.lp_linear.LightProfileLinear)` (line 313), which gives 0 for the JWST model although it has 40. The committed JWST breakdown has the same 0. Timings are not affected.

Two related limits of the same script, worth stating in its output or docs:

- Its "Blurred mapping matrix" row evaluates every Gaussian again, so it overlaps the "Mapping matrix" row.
- It and `gradient_breakdown.py` give every Gaussian its own inputs. A search shares them within a galaxy, so the rows overstate a search's cost, and they will not show the gradient speed-up of PyAutoLabs/PyAutoGalaxy#929.

Source: cloud Adaptation shift, 2026-12-27.
