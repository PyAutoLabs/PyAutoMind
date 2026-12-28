# Two JAX speed-ups in PyAutoGalaxy: Gaussian-light images and the weak-lensing shear

Shipped 2026-12-28 on the human's "yes, mark #933 ready and merge it": PyAutoLabs/PyAutoGalaxy#933. Found by the cloud Adaptation shift of that day. Heart showed no merge freeze, and every GitHub test was green.

- **Gaussian-light (MGE) images.** The sub-pixels are averaged while each Gaussian is evaluated, so no over-sampled image is stored. On one CPU core a JWST likelihood is 16% faster and HST 11%. There is no clear gain on Euclid or for the gradient. It applies only when the Gaussians share a centre and shape.
- **Weak-lensing shear.** Distances between fixed redshifts are the stored number instead of an integral on every call, and the JAX Hessian is worked out for all positions at once. One isothermal model is 51% faster (0.05 ms), 32 at once 14%, and 32 NFW models 34%.
- **Same answers:** log likelihoods agree to 6 parts in 10^15 and gradients to 2 parts in 10^14. NumPy is unchanged.

**Not tested:** a GPU, RAL's CPUs, 32-bit runs, and the time of everything else that calls the JAX Hessian, such as point-source magnifications. Plans and measurements: `wiki/research/adaptation_mge_mapping_matrix.md` and `adaptation_weak_model_shear.md` in autolens_profiling (PyAutoLabs/autolens_profiling#602).

- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/933
