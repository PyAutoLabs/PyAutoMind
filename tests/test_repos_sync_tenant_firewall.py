"""The tenant-firewall leg scans an organ's TRACKED code, not its working tree.

A session that parks a nested worktree under `<organ>/.worktrees/<x>` (or
leaves any untracked file in the organ) must not turn the leg red: those files
are not the organ's code. A new instance fact in a tracked organ file must
still be caught.

Fictional fixtures only (`tests/**` is KEEP-copied into the public template):
the organ list and allowlist are monkeypatched to invented names.
"""

import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import repos_sync  # noqa: E402

ORGAN = "ExampleOrgan"
REPOS = {
    ORGAN: {"category": "organ", "github": "ExampleOrg/ExampleOrgan"},
    "example_workspace": {
        "category": "workspace",
        "github": "ExampleOrg/example_workspace",
    },
}


def _git(cwd, *args):
    subprocess.run(
        ["git", "-C", str(cwd), *args],
        check=True,
        capture_output=True,
        text=True,
    )


def _organ(tmp_path, monkeypatch):
    monkeypatch.setattr(repos_sync, "FIREWALL_ORGANS", (ORGAN,))
    monkeypatch.setattr(repos_sync, "FIREWALL_ALLOWLIST", {})
    organ = tmp_path / ORGAN
    (organ / "agents").mkdir(parents=True)
    (organ / "agents" / "clean.py").write_text("print('generic')\n")
    _git(organ, "init", "-q")
    _git(organ, "add", "-A")
    _git(
        organ,
        "-c",
        "user.email=t@example.com",
        "-c",
        "user.name=t",
        "commit",
        "-qm",
        "init",
    )
    return organ


def test_nested_worktree_and_untracked_files_are_not_scanned(tmp_path, monkeypatch):
    organ = _organ(tmp_path, monkeypatch)
    nested = organ / ".worktrees" / "some-branch" / "agents"
    nested.mkdir(parents=True)
    (nested / "leak.py").write_text("REPO = 'example_workspace'\n")
    (organ / "scratch.py").write_text("OWNER = 'ExampleOrg'\n")  # untracked

    assert repos_sync.check_tenant_firewall(tmp_path, REPOS) == []


def test_new_instance_fact_in_tracked_file_is_caught(tmp_path, monkeypatch):
    organ = _organ(tmp_path, monkeypatch)
    (organ / "agents" / "leak.py").write_text("REPO = 'example_workspace'\n")
    _git(organ, "add", "agents/leak.py")

    problems = repos_sync.check_tenant_firewall(tmp_path, REPOS)

    assert len(problems) == 1
    assert problems[0].startswith(f"{ORGAN}/agents/leak.py: new instance fact")
    assert "'example_workspace'" in problems[0]


def test_non_git_organ_falls_back_to_walk_but_skips_worktrees(tmp_path, monkeypatch):
    monkeypatch.setattr(repos_sync, "FIREWALL_ORGANS", (ORGAN,))
    monkeypatch.setattr(repos_sync, "FIREWALL_ALLOWLIST", {})
    organ = tmp_path / ORGAN
    (organ / "agents").mkdir(parents=True)
    (organ / "agents" / "leak.sh").write_text("echo ExampleOrg\n")
    nested = organ / ".worktrees" / "x"
    nested.mkdir(parents=True)
    (nested / "leak.py").write_text("REPO = 'example_workspace'\n")

    problems = repos_sync.check_tenant_firewall(tmp_path, REPOS)

    assert [p.split(":")[0] for p in problems] == [f"{ORGAN}/agents/leak.sh"]
