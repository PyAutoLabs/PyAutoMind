# Set REPOS (folder with the PyAuto* library checkouts) and WORKSPACE (autolens_workspace checkout); python needs the libraries' dependencies and jax.
: "${REPOS:?folder with PyAutoNerves, PyAutoFit, PyAutoArray, PyAutoGalaxy, PyAutoLens}" "${WORKSPACE:?autolens_workspace checkout}"
export WORKSPACE A="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
export PYTHONPATH="$REPOS/PyAutoNerves:$REPOS/PyAutoFit:$REPOS/PyAutoArray:$REPOS/PyAutoGalaxy:$REPOS/PyAutoLens:$A:$A/lib"
export JAX_PLATFORMS="${JAX_PLATFORMS:-cpu}" PYTHONDONTWRITEBYTECODE=1
