# Hands release.yml fires the visualization re-render dispatches

Type: feature
Target: pyautohands
Repos:
- PyAutoHands
Themes:
- visualization
- infrastructure
Difficulty: small
Autonomy: supervised
Priority: normal
Lane: local-dev
Status: draft
Consequence: judge
Witness: after a release run, `gh run list -R PyAutoLabs/autolens_visualization -w render.yml` and `-R PyAutoLabs/autogalaxy_visualization -w render.yml` each show a `repository_dispatch` run carrying the released version
Review-minutes: 5
Epic: pyautoeyes-birth
Filed: 2026-09-29
Issued: 2026-12-14

## Why

The `<lib>_visualization` project repos re-render their tracked figures on a library
release: `autolens_visualization`'s `render.yml` listens for `repository_dispatch`
type `pyautolens-release`, and `autogalaxy_visualization`'s (PyAutoEyes phase 3) for
`pyautogalaxy-release`; each then fires `eyes-refresh` at PyAutoEyes so the dashboard
picks up the new render.

Today **nothing sends either event** (verified 2026-09-29: the PyAutoLens,
PyAutoGalaxy and PyAutoHands workflows contain no `repository_dispatch` sender). The
galleries therefore only re-render on a manual `workflow_dispatch`, and the Eyes
dashboard's freshness column drifts behind every release.

## Plan

In PyAutoHands `release.yml`, after the libraries publish to PyPI, add a step that
sends:

- `pyautolens-release` to `PyAutoLabs/autolens_visualization`, and
- `pyautogalaxy-release` to `PyAutoLabs/autogalaxy_visualization`,

each with `client_payload.version` set to the released version, via
`gh api repos/<owner>/<repo>/dispatches -f event_type=<event> -f client_payload[version]=<v>`
using a `pyautolabs-bot` App token minted just before the step (a `GITHUB_TOKEN`
dispatch never triggers downstream workflows), as `release.yml` already does for
its other cross-repo steps: `actions/create-github-app-token@v3` with
`client-id: ${{ vars.APP_CLIENT_ID }}`, `private-key: ${{ secrets.APP_PRIVATE_KEY }}`,
`owner: PyAutoLabs`, `repositories: autolens_visualization,autogalaxy_visualization`,
`permission-contents: write`. The mint is the credential guard (a missing
credential fails it; no silent skip), but a failed dispatch must not fail the
release. Keep the event names in step with PyAutoEyes `registry.yaml`
`dispatch_event`.

Candidates for the same step: `autofit_visualization` and `autocti_visualization`
`render.yml` also listen for `pyautofit-release` / `pyautocti-release`.
