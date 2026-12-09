"""Physiology-life p7a (PyAutoBrain#847): `lifecycle.py check` reads the
human's intervention rulings in a batch record.

A ruling that is not right, wrong or asked, a ruling for a row the record's
Interventions table does not have, or a malformed `attention-regrant:` is
drift. A closed record whose Interventions rows are not each ruled only
warns. The parse is a twin of PyAutoBrain `agents/physiology/_rulings.py`.
Fictional fixtures only.
"""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import lifecycle  # noqa: E402


def _table(rows, *, multi=False, more=0):
    cols = ["row"] + (["process"] if multi else []) + ["reflex", "action", "outcome",
                                                        "draft", "ruling"]
    out = ["### Interventions", "| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for n in rows:
        out.append(f"| {n} | " + ("growth | " if multi else "")
                   + "worker-blocked | pause, drop | done | draft/bug/x/a.md |  |")
    if more:
        out.append(f"- +{more} more in `interventions.jsonl`")
    return "\n".join(out)


def _record(root: Path, name="2026-01-01-pm", rows=("1", "2", "3"), *, rulings=None,
            regrant=None, closed=True, multi=False, more=0, tail="") -> Path:
    d = root / "batches"
    d.mkdir(parents=True, exist_ok=True)
    head = ["# Batch " + name, "- dispatched: 2026-01-01T17:40Z",
            "- review-at: 2026-01-02T08:00Z"]
    if closed:
        head += ["- reviewed-at: 2026-01-02T09:00Z", "- review-minutes-actual: 12"]
    if rulings is not None:
        head.append("- intervention-rulings:     # human, in the review chat")
        head += [f"  - {k}: {v}" for k, v in rulings.items()]
    if regrant:
        head.append(f"- attention-regrant: {regrant}")
    text = "\n".join(head) + "\n\n## Digest\n\n### Review table\n- none\n"
    if rows:
        text += "\n" + _table(rows, multi=multi, more=more) + "\n"
    text += "\n### Counters\n- merges: 0\n" + tail
    f = d / f"{name}.md"
    f.write_text(text)
    return f


@pytest.mark.parametrize("multi", [False, True])
def test_rulings_are_read_back(tmp_path, multi):
    f = _record(tmp_path, multi=multi, more=5,
                rulings={"1": "right", "2": "asked — should have paused first",
                         "3": "wrong — dropped the human's named task"})
    text = f.read_text()
    assert lifecycle.intervention_rows(text) == ["1", "2", "3"]
    assert lifecycle.intervention_rulings(text) == (
        {"1": "right", "2": "asked", "3": "wrong"}, [])
    assert lifecycle.batch_ruling_findings(tmp_path) == []
    assert lifecycle.batch_ruling_warning_findings(tmp_path) == []


def test_a_bad_ruling_value_is_drift(tmp_path):
    _record(tmp_path, rulings={"1": "right", "2": "fine", "3": "wrong"})
    found = [f.msg for f in lifecycle.batch_ruling_findings(tmp_path)]
    assert len(found) == 1 and "row 2 is `fine` — one of right, wrong, asked" in found[0]


def test_a_ruling_for_an_unknown_row_is_drift(tmp_path):
    _record(tmp_path, rulings={"1": "right", "2": "right", "3": "right", "7": "wrong"})
    found = [f.msg for f in lifecycle.batch_ruling_findings(tmp_path)]
    assert len(found) == 1 and "row 7, which is not in the record's" in found[0]
    # No table at all: every ruled row is unknown.
    _record(tmp_path, "2026-01-02-am", rows=(), rulings={"1": "right"})
    assert len(lifecycle.batch_ruling_findings(tmp_path)) == 2


def test_a_malformed_regrant_is_drift(tmp_path):
    _record(tmp_path, rulings={"1": "right", "2": "right", "3": "right"},
            regrant="2026-01-03 — attention back on")
    assert lifecycle.batch_ruling_findings(tmp_path) == []
    _record(tmp_path, "2026-01-02-am", rows=(), regrant="soon")
    found = [f.msg for f in lifecycle.batch_ruling_findings(tmp_path)]
    assert len(found) == 1 and "attention-regrant: soon" in found[0]


def test_a_closed_record_with_unruled_rows_warns(tmp_path):
    _record(tmp_path, rulings={"1": "right"})
    found = [f.msg for f in lifecycle.batch_ruling_warning_findings(tmp_path)]
    assert len(found) == 1
    assert "the review has landed but 2 intervention row(s) are unruled (2, 3)" in found[0]


def test_an_open_record_and_a_record_without_rows_do_not_warn(tmp_path):
    _record(tmp_path, closed=False)
    _record(tmp_path, "2026-01-02-am", rows=())
    assert lifecycle.batch_ruling_warning_findings(tmp_path) == []


def test_rulings_in_the_digest_are_not_read(tmp_path):
    """The digest quotes workers' proof packets: they never rule."""
    _record(tmp_path, tail="\n### Proof packets\n- intervention-rulings:\n  - 1: bogus\n")
    assert lifecycle.batch_ruling_findings(tmp_path) == []
    assert len(lifecycle.batch_ruling_warning_findings(tmp_path)) == 1


def test_check_fails_on_a_bad_ruling_and_warns_on_unruled_rows(tmp_path, monkeypatch,
                                                                 capsys):
    import test_lifecycle_check as t
    _record(tmp_path, rulings={"1": "maybe"})
    t._as_root(monkeypatch, tmp_path)
    assert lifecycle.cmd_check(None) == 1
    out = capsys.readouterr().out
    assert "row 1 is `maybe`" in out
    assert "warning" in out and "intervention row(s) are unruled" in out
