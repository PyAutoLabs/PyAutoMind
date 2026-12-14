PyAutoHands `release.yml` now has a `dispatch_visualization_renders` job after `wait_for_released_stack` (skipped on rehearsals). It mints a pyautolabs-bot App token for the four `*_visualization` repos and sends `pyautolens-release`, `pyautogalaxy-release`, `pyautofit-release` and `pyautocti-release`, each with `client_payload.version`. Event names match PyAutoEyes `registry.yaml`, and every `render.yml` reads that payload. The send step is `continue-on-error`, so a failed dispatch only warns; the mint stays fatal.

Root cause, found 2026-12-14 while re-rendering for the north-up release: nothing had ever sent these events, so `render.yml` only ever ran by hand (last run 2026-10-23).

`tests/test_release_visualization_dispatch.py` checks the job's needs, guard, token scope and the pairs by shape (repo names stay out of organ code for the tenant firewall). Not yet seen live: verify at the next release (`gh run list -R PyAutoLabs/autolens_visualization -w render.yml` shows a `repository_dispatch` run). It also assumes the App is installed on the four visualization repos. Leftover: autocti_visualization's `render.yml` header comment still says the sender is not wired.

## Original prompt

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
