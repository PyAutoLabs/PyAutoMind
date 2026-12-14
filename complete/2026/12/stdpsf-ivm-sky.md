The library-PSF weight map uses the science drizzle's per-chip sky.

Re-measured with sky matching working (#128): drizzlepac builds each chip's IVM weight map from
that chip's own subtracted sky (the global minimum plus the exposure's match offset), and writes
that value back into the inputs' MDRIZSKY. F160W: 0.5447 / 0.4629 / 0.4609 / 0.4501 e-/s; F814W:
86.41 / 87.92 / 97.78 / 86.53 e-. `_set_ivm_sky` collapsed every chip to the minimum for
`globalmin*`, so every exposure except the faintest was over-weighted. The earlier "global minimum"
claim (#119) was measured while matching silently fell back (#127). Bug as filed ("MAST MDRIZSKY on
IR") was a mis-diagnosis: MAST values never reach the IVM when the sky step runs.

The science drizzle now records `drizzle.sky.chips` (via `capture_ivm_sky`, which wraps drizzlepac's
`buildIVMmask`; it falls back to the post-run header). stdpsf copies the record and raises
`MissingIVMSkyError` without it, so older reductions need the science combine re-run. The 6b
wording that said the library's drizzle never rewrites MDRIZSKY is corrected in the library and
the workspace.

Witness: library-PSF WHT divided by science WHT, median 1.000000 on both targets (old 1.024 F160W,
1.027 F814W); with the CR bit left bad, 99.8% / 99.7% of pixels are equal and none is lower. The
kernel changes by at most 0.8% / 0.4% of peak. Star tests are within noise; the F160W bright half
(3 stars) is 1.1% worse (14.36 -> 14.52), the one miss against "match or beat". 660 tests pass.
Heart was GREEN at the door; the dev-ship gate was STALE (reduce repos not polled), shipped with
the human's OK.

Filed from this task: `draft/bug/autoreduce/relative_cache_root_drops_flat_field_in_drizzle.md`.

- issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/129
- library-pr: https://github.com/PyAutoLabs/PyAutoReduce/pull/130
- workspace-pr: https://github.com/PyAutoLabs/autoreduce_workspace/pull/21

## Original prompt

# Library PSF weight map uses MAST's MDRIZSKY as the science sky on WFC3/IR

Type: bug
Target: PyAutoReduce
Repos:
- PyAutoReduce
Themes:
- reduce
- psf
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: on slacs1430+4105 F160W the stdpsf drizzle's IVM sky equals the sky the science drizzle subtracted (0.450 e-/s), and the phase-4 star tests match or beat the 6a numbers.
Epic: data-reduction
Filed: 2026-12-14
Issued: 2026-12-14
Issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/129

Found during data-reduction slice 6b (PyAutoReduce#125). `autoreduce/psf/stdpsf.py` `_set_ivm_sky`
copies each chip's header MDRIZSKY (minimum over exposures for globalmin) into the blank PSF copies as
"the sky the science IVM used". The library's AstroDrizzle never writes MDRIZSKY back into its inputs,
so the header value is MAST's: on WFC3/IR its MDRIZTAB uses skymethod='match', which stores only the
matching offsets (cbq = 0). The science drizzle actually subtracted 0.450 e-/s (globalmin, see the
skymatch bug), so the library-PSF weights on IR likely use the wrong sky. ACS MDRIZSKY (MAST localmin)
is close to the true sky, so ACS is probably fine. Use the sky the science run used (from its log or
the 6b measured sky), check how the IVM weight depends on it, and rerun the 6a witness.
Related: `complete/2026/12/skymatch-fallback.md (PyAutoReduce#128, merged)`.
