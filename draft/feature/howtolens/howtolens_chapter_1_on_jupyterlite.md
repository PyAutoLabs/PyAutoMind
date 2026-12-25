# Put HowToLens chapter 1 on JupyterLite, beside Colab

Type: feature
Target: HowToLens
Repos:
- HowToLens
- PyAutoNerves
Difficulty: medium
Autonomy: supervised
Priority: medium
Status: draft
Consequence: judge
Witness: the shipped tutorial 2 notebook runs with no errors in headless Chrome from the built site, with the released PyPI wheels and no `psutil` stand-in, and prints the same final image sum as native Python.
Review-minutes: 10
Lane: any
Filed: 2026-12-25

Approved by the human on 2026-12-25 ("yes" to "Should HowToLens chapter 1 go on JupyterLite beside Colab?"). The trial is `complete/2026/12/browser-native-howtolens-trial.md`; its report, timings and scripts are at https://github.com/PyAutoLabs/PyAutoMind/issues/665#issuecomment-8064328846

**Start only after a PyAutoFit release with PyAutoLabs/PyAutoFit#1897.** The first release to have it is the one after 2026.12.25.1. Without it `import autolens` fails in the browser.

- Build a JupyterLite site with all eight chapter 1 tutorials and publish it on GitHub Pages. Pin `jupyterlite-pyodide-kernel` 0.9.0, which matches Pyodide 314.0.8, the version tested.
- Add a JupyterLite branch to `autonerves/setup_colab.py` that installs the wheels with `piplite.install(deps=False)`. Take the compiled packages from Pyodide, and include scikit-image: without it the critical curves vanish from the figures with no error.
- Bundle `config/` and the datasets. A browser cannot run the simulators, because `simulate_if_needed` starts a subprocess.
- Add a JupyterLite button beside the Colab one.
- Check in Firefox and Safari, on a slow connection, and that a student's edits survive a page reload. The trial covered headless Chrome only, with files served locally.

Not in scope: chapter 2 (next, about 92 MB to download) and chapter 3 (too slow until the matrix product uses SciPy).
