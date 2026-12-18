## GitHub tokens and CI secrets

Read this before touching any CI credential. Cross-repo work in Actions uses one
credential: the org-owned GitHub App `pyautolabs-bot`, minted per job or step
into a short-lived token scoped to the narrowest `repositories:` and
`permission-*:` the step needs. Own-repo work stays on `github.token`. No PATs
in CI, no shared long-lived tokens. Never put credentials in URL userinfo
(`https://x:$TOKEN@github.com/...`), never use `extraheader` env tricks, never
fall back with `|| github.token`, and never warn-and-skip when a credential is
missing: fail loudly. The token lives 1 h, so mint it right before a long loop,
not at the top of the job.

### The mechanism

```yaml
- uses: actions/create-github-app-token@v3
  id: app
  with:
    client-id: ${{ vars.APP_CLIENT_ID }}
    private-key: ${{ secrets.APP_PRIVATE_KEY }}
    owner: PyAutoLabs
    repositories: PyAutoMemory        # omit only for genuinely owner-wide work
    permission-contents: write
- env:
    GH_TOKEN: ${{ steps.app.outputs.token }}
  run: gh auth setup-git && git push   # or actions/checkout with token:
```

Commits made with it are authored as `pyautolabs-bot[bot]` /
`346909844+pyautolabs-bot[bot]@users.noreply.github.com`.

### Inventory (live state, 2026-10-23)

| Credential | Where | Consumers | Owner | Rotation |
|---|---|---|---|---|
| `APP_PRIVATE_KEY` | org secret (PyAutoMind excluded; Mind reads it from its `mind-main` environment) | every App mint (table below) | org owner | App key rotation (below) |
| `APP_CLIENT_ID` | org variable, visibility `all` | every App mint | org owner | changes only if the App is recreated |
| `PYPI`, `TEST_PYPI` | PyAutoHands repo secrets | Hands `release`, `publish_tombstone` (twine) | maintainer | regenerate on PyPI; trusted publishing (commented OIDC steps in Hands `release.yml`) would retire them, not scheduled |
| `CLAUDE_CODE_OAUTH_TOKEN` | PyAutoMind `mind-main` environment (main only), PyAutoMemory repo secret | Mind `arxiv_papers`, `arxiv_interests`, `morning_status`; Memory `queue_filing` | maintainer | `claude setup-token`, update both repos |
| `PYAUTO_PAPERS_WEBHOOK_URL` | PyAutoMind repo secret | Mind `arxiv_papers` | maintainer | webhook rotation (below) |
| `PYAUTO_UPDATE_WEBHOOK_URL` | PyAutoMind repo secret | Mind `morning_health`, `morning_status` | maintainer | webhook rotation |
| `PYAUTO_RELEASE_WEBHOOK_URL` | PyAutoBrain, PyAutoHands repo secrets | Brain `nightly-release`; Hands `release` | maintainer | webhook rotation, update both repos |
| `HEART_NTFY_URL` | PyAutoHeart repo secret | Heart `heart-health` | maintainer | new ntfy topic, update secret |
| `SLACK_WEBHOOK_URL` | org secret, visibility `all` (Slack `#builds`, channel `C03S98FEDK2`) | Heart reusable `lib-tests` / `smoke-tests` failure notify, via the caller's `secrets: inherit` | maintainer | webhook rotation (below) |
| `GITHUB_TOKEN` (fine-grained PAT `nightly-release-timer`: PyAutoBrain only, Actions read and write) | Cloudflare secret on the Worker `nightly-release-timer`; not in GitHub | the 02:00 UTC start of Brain `nightly-release` (`nightly_timer/`, PyAutoBrain#860) | maintainer | expires about 2027-12-17; timer token rotation (below) |
| `github.token` | per run | own-repo work: boards, Heart `url-check` and own-repo `heart-health` steps, Pulse/Insight `lint`, viz `render` and profiling `profile` checkouts | GitHub | automatic |

`NIGHTLY_RELEASES` / `NIGHTLY_LAST_WINDOW_END` are PyAutoBrain repo variables
(nightly-release switch and cursor), not credentials.

Local: the laptop `gh` uses OAuth (`~/.config/gh/hosts.yml`); git goes over SSH
or gh's credential helper. Headless hosts need no token (checked 2026-10-23):
RAL has no GitHub credential and its checkouts are anonymous HTTPS clones of
public repos (results come back by the laptop's pull, never a git push), and the
Colab bootstrap (`autonerves/setup_colab.py`) clones only public workspaces. If
one ever needs a private repo or a push, it gets one fine-grained PAT, owned by
the maintainer, kept in the password manager and recorded here.

Org PAT policy (set 2026-10-28): classic PATs are restricted; fine-grained
PATs need org-owner approval.

### App mints

| Workflow | `repositories:` | Permissions |
|---|---|---|
| Brain `nightly-release` | owner-wide | actions write, actions-variables write, contents read, issues read |
| Brain `branch_sweep_all` | owner-wide | contents write, pull-requests read |
| Brain `branch_archive` | PyAutoGut + the source repo | contents write, workflows write |
| Gut `void` (2 mints) | owner-wide | contents write |
| Hands `release` (11 mints) | per matrix library / workspace; PyAutoLens; Mind + the five libraries; Mind alone (dispatch `release_clear.yml`); three assistants | contents read/write, issues write, pull-requests read/write, actions write on Mind only (each mint only what its step uses) |
| Heart `heart-health` | owner-wide | actions, contents, pull-requests read |
| Heart `token_push_check` | the library repos | contents write (`git push --dry-run` proof) |
| Memory `queue_filing` | PyAutoMemory | contents write, pull-requests write |
| Mind `arxiv_papers`, `arxiv_interests` | PyAutoMemory | contents write |
| Mind `session_hook_propagate`, `smoke_bootstrap_propagate` | owner-wide | contents write |
| Mind `spawn_drift` | PyAutoMind-template, PyAutoMemory-template | contents write, pull-requests write |
| Mind `registry_reconcile` | owner-wide | issues read, pull-requests read (registry rows point at private repos) |
| Scientist `organism_board` | owner-wide | issues, pull-requests, metadata read |
| four `*_visualization` `render` | PyAutoEyes | contents write (`repository_dispatch`) |
| `autolens_profiling`, `autofit_profiling` `pages_dashboard` | PyAutoPulse | contents write (`repository_dispatch`) |
| `autolens_inference` `inference-summary` | PyAutoInsight | contents write (`repository_dispatch`) |

### The App

`pyautolabs-bot`, org-owned, installed on all repositories. Granted: actions
write, actions_variables write, contents write, issues write, metadata read,
organization_personal_access_tokens read, pull_requests write, workflows write.
A mint can only narrow these. The org owner administers the App (settings,
keys, permission changes); widening a permission needs the org owner to accept
it on the installation.

### Rotation

- **App private key:** App settings → generate a new private key → update the
  org secret `APP_PRIVATE_KEY` → verify with a dry-run dispatch (Heart
  `token_push_check`, or Brain `branch_sweep_all` in audit mode) → delete the
  old key in App settings.
- **Webhook URLs** (`PYAUTO_*_WEBHOOK_URL`, `SLACK_WEBHOOK_URL`, `HEART_NTFY_URL`):
  regenerate at the provider, update the secret where the inventory row says
  it lives (org or repo), delete the old hook.
- **Timer token:** regenerate `nightly-release-timer` in GitHub's fine-grained
  token settings, then run `npx wrangler@4 secret put GITHUB_TOKEN` in Brain's
  `nightly_timer/` and paste the value when asked. If it lapses, the backup
  starts the nightly late and says so on Slack. It can start any PyAutoBrain
  workflow at any ref, so revoke it at once if it is exposed.
- **PyPI** (`PYPI`, `TEST_PYPI`): new project-scoped token on PyPI / TestPyPI,
  update the Hands secret, revoke the old one. Until trusted publishing lands.

### New repo born

Nothing to do: the App is installed on all repos and `APP_PRIVATE_KEY` /
`APP_CLIENT_ID` have visibility `all`. Only if the repo needs a repo-level
secret, add it here in the same PR.

### Dispatchable workflows (PyAutoMind#565)

**Dispatchable workflows** are the reach of anything holding Actions write
on Mind (the org App, or any future token), at any ref. The 14 below are safe
**on `main`** as of 2026-11-13. (The browser token and issue door of
PyAutoMind#565, "design C", were removed on 2026-11-16, PyAutoBrain#640:
`queue.md` and `goals.md` are written by the human, by hand or in a `/queue`
chat, and the dashboard holds no token.) **Old branches
still carry the pre-hardening, injectable copies** of `branch_sweep`,
`mind_ledger_merge` and both arXiv digests, and a dispatch can name any ref,
so those stay exposed to any Actions-write holder until fixed — filed as
`draft/maintenance/pyautomind/old_branch_workflow_secret_exposure.md`, not
part of PyAutoMind#565.

| Workflow | Inputs | With attacker-chosen inputs |
|---|---|---|
| `branch_sweep` | `mode` (choice), `limit` (string) | Safe: both through `env:`; `mode` must be `audit`/`delete`, `limit` must match `^[0-9]{1,4}$` and be 0–1000, else `::error`. `mode: delete` removes only branches the sweep proves contained, as designed |
| `mind_ledger_merge` | `branch` (string), `mode` (choice), `delete_branch` | Safe: through `env:`; `branch` must be under `claude/`, `codex/` or `chatgpt/`, match `[A-Za-z0-9._/-]`, be at most 200 characters and pass `git check-ref-format --branch`; `mode` must be `audit`/`merge`. It can only merge an existing ledger-only session branch, which a token without Contents cannot create |
| `arxiv_papers` | `lookback_hours` (string), `memory_only`, `dry_run` (booleans) | Safe: `lookback_hours` through `env:`, validated in its own step (`^[0-9]{1,4}$`, 1–2160) before any secret is used. A dispatch costs Claude usage and may post to Slack |
| `arxiv_interests` | `lookback_hours` (string), `dry_run` | Safe, as `arxiv_papers` |
| `spawn_drift`, `session_hook_propagate`, `smoke_bootstrap_propagate` | `dry_run` (boolean) | Safe: a boolean, read through `env:`; a non-dry run regenerates and pushes what it pushes on its own trigger |
| `dashboard_refresh`, `lifecycle_drift`, `looks_shipped`, `registry_reconcile`, `pages_dashboard`, `firewall_gate`, `morning_health`, `morning_status` | none | Safe: idempotent re-runs of existing automation. `morning_status` spends Claude usage and posts to Slack, so repeated dispatch is a cost and noise nuisance |

All 14 were made safe on `main` on 2026-11-13 (PyAutoMind#565): until then
`branch_sweep`, `mind_ledger_merge` and both arXiv digests pasted string
inputs into `run:`. `tests/test_workflow_input_injection.py` fails on any
`${{ inputs.… }}`, `github.event.inputs` or `client_payload` expression inside
a `run:` or `github-script` block, and runs each validating step with hostile
values. A new string input follows the same pattern (`env:`, then validate)
and gets a row here.

**Old refs.** "Safe on `main`" is not safe everywhere. A dispatch runs the
workflow file *at the chosen ref*, and Mind keeps about 244 old heads from before
the hardening, whose copies still paste inputs into `run:`. So the secrets those
jobs read live in the **`mind-main` environment**, deployable from `main` only.
Every job that reads `CLAUDE_CODE_OAUTH_TOKEN` or `APP_PRIVATE_KEY` declares
`environment: mind-main` (2026-11-16). That closes the hole only once the
secrets are **environment-only**:
- `CLAUDE_CODE_OAUTH_TOKEN` is set in `mind-main` and deleted as a repo secret;
- PyAutoMind is removed from the org secret `APP_PRIVATE_KEY`'s repository list,
  and the key is set in `mind-main`.

Until then, old refs stay exposed. **The move alone is not enough while Mind
`main` is unprotected.** A pre-hardening `mind_ledger_merge.yml` on an old head
has `contents: write` and an injectable `inputs.branch`, so a dispatch at that
ref can push to `main`, for example a changed `scripts/lifecycle.py` that a
`mind-main` job then runs with the secrets. Close that as well: prune the old
heads that predate the hardening (`5a5d9dd80`), or protect `main`. Protecting
`main` would mean moving `mind_ledger_merge` and the sessions' direct ledger
pushes to a bypass actor first. The webhook secrets (`PYAUTO_*_WEBHOOK_URL`,
org `SLACK_WEBHOOK_URL`) can only post to Slack and stay outside the
environment for now. `tests/test_workflow_environment.py` fails on a job that reads
either secret without the environment.

**Rotation:** make a new token, paste it on each device (🔑 on the page),
revoke the old one. If a device is lost: revoke first.

### Adding a credential

Prefer an App permission (or a wider `repositories:` on one mint) over a new
secret. A new secret or permission updates this page in the same PR.

History: the GitHub token and secret setup review epic
(`github_token_and_secret_setup_full_review`), phases
[1](../complete/2026/10/github-token-p1-hands-app.md),
[2a](../complete/2026/10/github-token-p2a-readers-app.md),
[2b](../complete/2026/10/github-token-p2b-writers-app.md),
[3](../complete/2026/10/github-token-p3-dispatchers-app.md),
[4](../complete/2026/10/github-token-p4-retire-pat-mentions.md).
