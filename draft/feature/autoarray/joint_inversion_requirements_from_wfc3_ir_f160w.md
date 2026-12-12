# Joint inversion requirements from WFC3/IR F160W: exposure-level modelling of undersampled HST data

Type: feature
Target: PyAutoArray
Repos:
- PyAutoArray
- PyAutoReduce
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Epic: joint-inversion
Phase: 9
Consequence: judge
Witness: the joint-inversion epic ledger lists these five requirements against the phase that meets each, and the phase 9 F160W prompt cites them.
Review-minutes: 9
Unattended: ready
Lane: any

Requirements for the `joint-inversion` epic from reduce_hst_f160w (handoff items L1, L2, L3), filed
in phase 0 of the `data-reduction` epic. The human placed them in `joint-inversion` (chat,
2026-12-12), whose phase 9 brings in real F160W data and whose earlier phases (1b `DatasetModel`,
2a-2c joint fits) must not rule these out. The F160W project's draft says they serve the same
library feature as the Euclid exposure-level plan
(`Science/active/euclid_detailed/wiki/project/2026-12-08-exposure-level-modelling-plan.md`).

Why: drizzled WFC3/IR F160W cannot be modelled to publication quality: the STScI library PSF fits
stars to 0.8% of peak on the exposures, but every drizzle from 0.065" to 0.13" leaves 3.6-5.0% on
stars and a 0.65-1.4% pixel-scale checkerboard in lens cores. Joint fitting of the four FLTs removes
the checkerboard.

Requirements:
1. (L1) Shared source across exposures: one pixelised source and one lens light fitted to all
   exposures, each exposure with its own PSF, sky and registration.
2. (L2) Fitted per-exposure registration with the lens centre pinned (or fitted as its own stage).
   The MAST WCS registers IR exposures to ~0.1 native px rms. On 1430, with exposure 1 fixed and the
   lens centre free, the sampler misses a 0.008" shift (+290 log L); with all offsets free and the
   centre pinned, every exposure core reaches 1.7-3.0 sigma. Prior ~0.02". Free rotation is not needed
   (it went to its prior edge without improving the cores).
3. (L3) 4x oversampled library PSF convolved without double-counting the pixel box ("deboxed");
   rotated, non-square detector pixels (0.1357" x 0.1214" for IR, a flip, ~17 deg rotation) carried by
   each exposure's affine map; over-sampling of light near the core (1.31 native px per FWHM).
4. Surface-brightness units and a per-exposure measured sky (`MDRIZSKY` holds only matching offsets;
   the PyAutoReduce side is `data-reduction` phase 6b/6c).
5. A cosmic-ray mask that does not clip compact cores (`data-reduction` phase 6e).

Evidence: `Science/development/reduce_hst_f160w/wiki/project/drafts/phase2_f160w_requirements.md`
(the full draft), `2026-12-10-aliasing-tests.md` (12 Dec sections), `scripts/flt_imaging.py`
(loader + `DatasetModel` per exposure, self-test chi-squared/N ~ 1.0), `scripts/core_fits.py
--data exposures [--free-offsets]`, `results/tables/aliasing/`.

<!-- formalised by the Intake (Conception) Agent on 2026-12-12 from file:/tmp/claude-1000/-home-jammy-Code-PyAutoLabs/023a84ab-0df3-4ef6-8b1a-35839f47e92b/scratchpad/intake/l1.md -->
