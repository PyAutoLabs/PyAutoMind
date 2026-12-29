# Blur two Gaussian images in each Fourier transform

Type: feature
Target: autoarray
Repos:
- PyAutoArray
- PyAutoGalaxy
Themes:
- jax
- mge
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: PyAutoArray#809 is merged and the new method uses its GPU-safe transforms; on a GPU no Gaussian-light likelihood is more than 3% slower, or the change is limited to CPUs; on CPU the group and several-galaxy cells are at least 10% faster with log likelihoods within 1e-9.
Review-minutes: 10
Unattended: no
Lane: ral
Filed: 2026-12-29

The PSF blur is about 40% of the group and several-galaxy Gaussian-light likelihoods on JAX CPU. Two images can share one complex transform, because the kernel is real. With that, and with pixels going straight into the FFT frame, one CPU core gives:

| Likelihood | Whole-call saving |
|---|---:|
| Group | 13.8% (95% interval 12.4 to 14.9) |
| Several galaxies | 28.8% (26.6 to 29.8) |
| One lens: JWST, HST, Euclid | 10.1%, 9.7%, 14.4% |
| Four models at once: group, several galaxies, JWST | 10.6%, 7.2%, 13.9% |
| Value and gradient: group, several galaxies, JWST | 11.3%, 5.5%, 10.4% |

Log likelihoods agree to 4 parts in 10^14. Two tested patches are in autolens_profiling, in `results/misc/likelihood_breakdown/mge_several_galaxies/`: `mge_image_pairs_autoarray.patch`, then `mge_image_pairs_autogalaxy.patch`.

**Why it waits.** PyAutoArray#809 is open and changes the same file, `convolver.py`. It works around an XLA bug in large inverse transforms on GPUs. The new method calls `jax.numpy.fft` directly, so it has to use the transforms of #809 first. It is not limited to CPUs, and nothing was timed on a GPU.

A batch of 50, as Nautilus sends, was not timed.

Source: cloud Adaptation shift, 2026-12-29 (PyAutoLabs/autolens_profiling#603). Note: `wiki/research/adaptation_mge_several_galaxies.md`.
