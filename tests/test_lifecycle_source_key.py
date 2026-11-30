"""A generated prompt's `Source-key:` header and its writer's `maint-key` mark
survive into the completion record (PyAutoMind#615).

Brain's Homeostasis board (`board/_homeostasis.py` `mind_marks`) shows a
maintenance finding "done" only when a `complete/` record carries the key, and
it reads the key through `_maintain_write.generated_keys`: the header AND the
mark for the same key, together. Both live in the prompt, so they reach the
record only through its `## Original prompt` fold. `record --prompt` used to
look in active/ only and skip the fold in silence for a draft prompt (a
maintenance task often ships straight off its draft), and it replaced an
existing record without a word.

Fictional fixtures only (`tests/**` is KEEP-copied into the public template).
"""

import re
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import lifecycle  # noqa: E402

# --------------------------------------------------------------------------- #
# the reader — the same logic as PyAutoBrain `_maintain_write.generated_keys`
# --------------------------------------------------------------------------- #
_SOURCE_KEY_RX = re.compile(r"^Source-key:\s*(.+?)\s*$", re.M)
_MAINT_MARK_RX = re.compile(re.escape("<!-- maint-key: {} -->").replace(r"\{\}", "(.+?)"))


def generated_keys(text: str) -> set:
    header = {k.strip() for k in _SOURCE_KEY_RX.findall(text)}
    maint = {k.strip() for k in _MAINT_MARK_RX.findall(text)}
    return {k for k in header & maint if k and k != "…"}


KEY = "lint:Flywheel:sprocket.py:unused-import"
SLUG = "maint-lint-sprocket"
NAME = "maint_lint_sprocket.md"
DRAFT_REL = f"draft/maintenance/flywheel/{NAME}"
RECORD = f"complete/2026/09/{SLUG}.md"

KEYED = f"""\
# Maintenance: unused import in Flywheel/sprocket.py

Type: maintenance
Target: flywheel
Consequence: glance
Source-key: {KEY}

Finding (`hygiene:lint`, key `{KEY}`):
> unused import in Flywheel/sprocket.py

<!-- maint-key: {KEY} -->
"""

PLAIN = "# Sprocket tidy\n\nRemove the unused import by hand.\n"


def _mind(tmp_path: Path, prompt_text: str, *, where: str) -> Path:
    root = tmp_path
    for d in ("active", "complete", "draft/maintenance/flywheel"):
        (root / d).mkdir(parents=True)
    rel = f"active/{NAME}" if where == "active" else DRAFT_REL
    (root / rel).write_text(prompt_text)
    (root / "active.md").write_text("# Active\n")
    (root / "body.md").write_text(
        f"## {SLUG}\n- completed: 2026-09-17\n- summary: removed the import\n")
    return root


def _at(monkeypatch, root: Path) -> None:
    monkeypatch.setattr(lifecycle, "ROOT", root)
    monkeypatch.setattr(lifecycle, "ACTIVE_DIR", root / "active")
    monkeypatch.setattr(lifecycle, "ACTIVE_MD", root / "active.md")
    monkeypatch.setattr(lifecycle, "DRAFT_DIR", root / "draft")
    monkeypatch.setattr(lifecycle, "COMPLETE_DIR", root / "complete")
    monkeypatch.setattr(lifecycle, "ARCHIVE_DIR", root / "complete" / "archive")
    monkeypatch.setattr(lifecycle, "INDEX_MD", root / "complete" / "index.md")
    monkeypatch.setattr(lifecycle, "AUTONOMY_LOG", root / "autonomy_log.md")


def _record(root: Path, prompt=None):
    return lifecycle.cmd_record(SimpleNamespace(
        slug=SLUG, date="2026-09-17", from_file=str(root / "body.md"),
        prompt=prompt, apply=True))


def _close(root: Path, prompt=None):
    return lifecycle.cmd_close(SimpleNamespace(
        slug=SLUG, date="2026-09-17", from_file=str(root / "body.md"),
        prompt=prompt, pr=[], tier=None, gate=None, action=None, stage="1",
        no_shadow_row=True, log=None, apply=True))


# every way a shipped task reaches complete/: (verb, prompt location, --prompt)
PATHS = [
    ("close", "active", None),
    ("close", "draft", None),
    ("close", "draft", NAME),
    ("close", "draft", DRAFT_REL),
    ("record", "active", None),
    ("record", "active", NAME),
    ("record", "draft", None),
    ("record", "draft", NAME),
    ("record", "draft", DRAFT_REL),
]


@pytest.mark.parametrize("verb,where,prompt", PATHS)
def test_the_record_carries_the_source_key_and_mark(verb, where, prompt,
                                                    tmp_path, monkeypatch):
    root = _mind(tmp_path, KEYED, where=where)
    _at(monkeypatch, root)
    rc = (_close if verb == "close" else _record)(root, prompt)
    assert rc == 0
    record = (root / RECORD).read_text()
    assert generated_keys(record) == {KEY}
    assert not (root / (f"active/{NAME}" if where == "active" else DRAFT_REL)).exists()


@pytest.mark.parametrize("verb,where,prompt", PATHS)
def test_a_prompt_without_a_source_key_is_folded_unchanged(verb, where, prompt,
                                                           tmp_path, monkeypatch):
    root = _mind(tmp_path, PLAIN, where=where)
    _at(monkeypatch, root)
    rc = (_close if verb == "close" else _record)(root, prompt)
    assert rc == 0
    record = (root / RECORD).read_text()
    body = (root / "body.md").read_text().rstrip() + "\n"
    assert record == body + "\n## Original prompt\n\n" + PLAIN
    assert generated_keys(record) == set()


def test_record_refuses_an_explicit_prompt_it_cannot_find(tmp_path, monkeypatch,
                                                          capsys):
    """It once wrote the record anyway, foldless — the silent key loss."""
    root = _mind(tmp_path, KEYED, where="draft")
    _at(monkeypatch, root)
    assert _record(root, "maint_no_such_prompt.md") == 1
    assert "found nothing" in capsys.readouterr().err
    assert not (root / RECORD).exists()
    assert (root / DRAFT_REL).exists()


@pytest.mark.parametrize("verb", ["close", "record"])
def test_neither_verb_overwrites_an_existing_record(verb, tmp_path, monkeypatch,
                                                    capsys):
    root = _mind(tmp_path, KEYED, where="draft")
    rec = root / RECORD
    rec.parent.mkdir(parents=True)
    rec.write_text(f"## {SLUG}\n- completed: 2026-09-17\n- summary: the first close\n")
    keep = rec.read_bytes()
    _at(monkeypatch, root)
    rc = (_close if verb == "close" else _record)(root, NAME)
    assert rc == 1
    assert "already exists" in capsys.readouterr().err
    assert rec.read_bytes() == keep
    assert (root / DRAFT_REL).exists()                     # nothing else moved


def test_record_drops_a_planned_row_pointing_at_the_folded_prompt(
        tmp_path, monkeypatch, capsys):
    """`record` resolves a draft prompt a planned.md row names; removing the
    prompt without the row would leave a dangling `prompt:` that `check`
    reports as drift."""
    root = _mind(tmp_path, KEYED, where="draft")
    (root / "planned.md").write_text(
        "# Planned\n\n"
        "## sprocket-lint\n"
        f"- prompt: {DRAFT_REL}\n"
        "\n"
        "## widget-alignment\n"
        "- prompt: draft/maintenance/flywheel/widget_alignment.md\n"
    )
    (root / "draft/maintenance/flywheel/widget_alignment.md").write_text("# W\n")
    _at(monkeypatch, root)
    assert _record(root) == 0
    out = capsys.readouterr().out
    assert "planned.md: removed section 'sprocket-lint'" in out
    planned = (root / "planned.md").read_text()
    assert "sprocket-lint" not in planned
    assert "widget-alignment" in planned                  # bystander kept
    assert generated_keys((root / RECORD).read_text()) == {KEY}
    assert lifecycle.cmd_check(SimpleNamespace(paths=[], base=None)) == 0


def test_record_refuses_a_second_record_under_another_month(tmp_path,
                                                            monkeypatch, capsys):
    """The slug is the identity, not the bucket — the same check `close` makes."""
    root = _mind(tmp_path, KEYED, where="draft")
    old = root / "complete" / "2026" / "08" / f"{SLUG}.md"
    old.parent.mkdir(parents=True)
    old.write_text(f"## {SLUG}\n- completed: 2026-08-02\n")
    keep = old.read_bytes()
    _at(monkeypatch, root)
    assert _record(root, NAME) == 1
    assert "2026/08" in capsys.readouterr().err
    assert not (root / RECORD).exists()
    assert old.read_bytes() == keep
    assert (root / DRAFT_REL).exists()
