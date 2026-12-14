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
