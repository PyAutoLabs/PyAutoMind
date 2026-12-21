#!/usr/bin/env python3
"""PyAutoMind prompt-file lifecycle engine.

The Mind runs the prompt file through three states that mirror the task ledger:

    draft/<work-type>/<target>/<name>.md   intaken, not started   (backlog)
    active/<name>.md                        issued, in flight      (active.md)
    complete/<YYYY>/<MM>/<slug>.md          shipped                (the record IS the ledger)

Completion state lives ONLY in the dated records plus the generated
`complete/index.md`. The monolithic `complete.md` ledger was retired on
2026-07-16 (issue #81) — its history is in git, and the one-time split/backfill
tooling (`split-complete`, `migrate`) was deleted with it.

Subcommands
-----------
  move <name> [--date YYYY-MM-DD]
        Advance one file active/<name>.md -> complete/<YYYY>/<MM>/<name>.md.
        Date from --date, else inferred from an existing dated record with the
        same slug. For a shipped task prefer `record`, which writes the rich
        record and folds the prompt in one step.

  record <slug> --date YYYY-MM-DD --from-file <path> [--prompt <name>]
        The ship_* hook: write complete/<YYYY>/<MM>/<slug>.md from the rich
        completion body in <path> (drafted by the ship skill), folding and
        removing the active/ prompt. Run `index --apply` afterwards.

  close <slug> --date YYYY-MM-DD --from-file <path> [--prompt <path|name>]
        [--pr Repo#N ...] [--tier glance --gate "<cell>" --action <what>
        --actor <who merged, required>] [--no-shadow-row] [--apply]
        The /prm hook: the whole Mind-side close-out as one verb — `record`
        (which folds the prompt, refreshes the index and prunes active.md),
        plus the parked.md/planned.md pointer, plus the tier-`glance` shadow
        row, plus the sweep for references the merge falsified (printed, never
        rewritten). Dry run by default. Like `record` it resolves a draft/
        prompt too, and it stages nothing. It does NOT render the
        dashboard — `main` heals the render — and it refuses when the record
        already exists or the slug names no prompt.

  shadow-recount [-v]
        The glance window by merge actor (the count leaves out `human-/prm`
        and `in-turn-human-commanded`), then the historical rows classified
        from their completion records by a printed keyword rule. Writes
        nothing: re-marking a historical row is the human's question.

  audit-sample --seed N [--rate 0.2] [--since DATE]
        The seeded 1-in-5 audit draw over the counted glance rows (stage 2
        too, when it has rows): the same seed and ledger give the same sample.

  index [--apply | --check]
        Generate complete/index.md (token-light navigation over the records);
        --check fails if it is stale (CI).

  dates [--write | --check]
        The date on every active/issued task: report what carries none, or
        --write to backfill it from git history (the commit that introduced
        the entry / moved the prompt into active/). See "task dates" below.

  check [--paths PATH ...] [--base REF]
        Drift guard (mirrors repos_sync.py --check; non-zero exit on drift):
          * no active.md slug has a complete/ record (finished but still active)
          * no file lives in two states at once
          * every registry `prompt:` path resolves, exactly rather than by
            fallback, and into the state folder its registry implies
          * no slug is listed in two registries at once
          * no active/ prompt is left unclaimed by every registry
          * nothing lives under active/ except top-level prompt .md files
            (subdirectories and scripts are invisible to every other guard)
          * every live queue.md ref resolves, and no prompt is queued twice
          * goals.md parses: numbered 1..n, at most 10 goals of at most 200
            characters, known fields only (an unknown epic only warns)
          * questions.md parses: ids unique, required keys present, and
            every Open or Deferred entry's task: a draft/ or active/ prompt
        Wire into /health and CI. `--paths` scopes the EXIT CODE to the
        findings about those paths (a branch can only be held to its own
        diff — see REFERENCE.md "Scoping a drift check to one branch");
        everything else prints as `~ out of scope`. With a registry file in
        --paths, `--base <ref>` narrows it to the entries that ref's diff
        touched.

  orphans
        The focused view of `check`'s last leg: active/ prompts that no registry
        entry claims. `check` grades this too — this lists only them.

  issues
        The ONLINE leg (needs network — `gh` when installed, else plain HTTPS
        with an optional GITHUB_TOKEN; deliberately not part of `check`, which
        stays hermetic): every registry entry's tracking issue AND every
        `status: pr-open` PR cross-checked against GitHub. Catches finished
        work still listed as pending — including the crashed-ship case where
        the PR merged but the session died before closing the issue, so the
        issue leg alone stays green. Run daily by registry_reconcile.yml
        (instance automation — deliberately not part of the shipped
        lifecycle_drift.yml, which must stay schedule-free per spawn rule 9).

This file is intentionally stdlib-only (no PyAuto imports) so it runs in any
environment, including a bare template checkout.
"""

from __future__ import annotations

import argparse
import datetime as _dt
import os
import re
import sys
from pathlib import Path
from typing import NamedTuple

ROOT = Path(__file__).resolve().parent.parent
ACTIVE_DIR = ROOT / "active"
COMPLETE_DIR = ROOT / "complete"
# complete/archive/ holds non-record material (retired epic trackers, shelved
# prompts) — NOT dated task records, so check/index skip it.
ARCHIVE_DIR = COMPLETE_DIR / "archive"
DRAFT_DIR = ROOT / "draft"
ACTIVE_MD = ROOT / "active.md"
AUTONOMY_LOG = ROOT / "autonomy_log.md"

# --- the tier-`glance` shadow window ---------------------------------------
# The window ran over tier-`notify` candidates (protocol prompt:
# batch_notify_tier_merge, 40 rows) until 2026-10-02, when the human granted
# `notify` auto-merge early at 13/40, all clean, by dated doctrine edit
# (PyAutoBrain/AUTONOMY.md "Merge authority follows Consequence — 2026-10-02")
# and re-scoped the window to tier `glance`: each auto-merged `glance` PR
# appends one row, recorded `merged-unchanged` at merge and amended by the
# human if they find something substantive. `glance` is confirmed at 20 clean
# rows; any `reverted` row demotes the tier back to a human `/prm`. The
# `notify` rows stay listed as history and are named as uncounted.
SHADOW_HEADING = "## Shadow window"
SHADOW_TABLE_HEADER = "| date | task | tier | gate"
SHADOW_TIER = "glance"
SHADOW_ACTIONS = (
    "merged-unchanged",
    "merged-after-substantive-change",
    "not-merged",
    "reverted",
)
SHADOW_STAGES = ("1", "2")
SHADOW_TARGET = 20
SHADOW_REOPENED = "2026-10-02"
# Rows dated before this are the pre-`/prm` history: listed, never counted as
# "the first row `/prm` appended".
SHADOW_PRM_EPOCH = "2026-09-07"
# The human ruled on the full window (PyAutoBrain AUTONOMY.md "The `glance`
# Shadow-window ruling — 2026-11-04"); the count line cites it instead of
# calling the decision due.
SHADOW_RULED = "2026-11-04"
SHADOW_COUNT_PREFIX = f"Count toward {SHADOW_TARGET}:"
SHADOW_COUNT_ANCHOR = "One row per tier-`glance` candidate"
# The unattended (watcher-started) sub-window the 2026-11-04 ruling opened. Its
# rows are written by the shift watcher through the one Mind writer; this
# heading is the anchor both it and `shadow-row --stage2` insert under.
STAGE2_HEADING = "## Unattended `glance` sub-window (stage 2)"
# --- who merged (PyAutoBrain AUTONOMY.md "Merge actor and random audit —
# 2026-11-12") ---------------------------------------------------------------
# Both tables end in two columns the tool writes: `merge actor` and `read by
# human`. Rows written before 2026-11-12 stop at `stage` (stage 1) or `human
# action` (stage 2); a missing cell READS as `unknown` / empty — history is not
# rewritten to add it, so the count over those rows is unchanged.
MERGE_ACTORS = (
    "human-/prm",
    "in-turn-human-commanded",
    "in-turn-autonomous",
    "unattended-watcher",
    "unknown",
)
MERGE_ACTOR_UNKNOWN = "unknown"
#: The window counts only merges the organism made itself ("Ledger accuracy"):
#: a human typed the merge, or commanded it in-turn. `unknown` still counts.
SHADOW_UNCOUNTED_ACTORS = ("human-/prm", "in-turn-human-commanded")
SHADOW_ACTOR_COL, SHADOW_READ_COL = 6, 7
STAGE2_ACTOR_COL, STAGE2_READ_COL = 5, 6
#: The audit sample: a seeded 1-in-5 draw, audited within a week.
AUDIT_RATE = 0.2
AUDIT_DAYS = 7
#: Set (to anything) to keep `close`/`shadow-row` off GitHub — the tests do.
NO_GH_ENV = "LIFECYCLE_NO_GH"
#: Which class to pass — the line every refusal and doc repeats.
ACTOR_GUIDE = (
    "a human-typed /prm -> human-/prm; an in-turn merge on the human's explicit "
    "merge command -> in-turn-human-commanded; an in-turn tiered merge with no "
    "human command -> in-turn-autonomous; the shift watcher -> unattended-watcher; "
    "`unknown` only when passed explicitly"
)


def missing_actor_message(verb: str) -> str:
    """The refusal when a row would be written without --actor: who merged is
    never inferred, like the gate and the action."""
    return (
        f"{verb}: --actor is required for a shadow row — one of "
        f"{', '.join(MERGE_ACTORS)} ({ACTOR_GUIDE}); nothing written"
    )

H2_RE = re.compile(r"^##\s+(.+?)\s*$")


def _slugify_h2(heading: str) -> str:
    """First token of an H2 heading is the task slug: `## slug (parenthetical)`."""
    return heading.split("(")[0].strip()


def safe_name(slug: str) -> str:
    """Kebab-case filename stem safe for the filesystem (no spaces/slashes).

    Used for BOTH writing complete/ filenames and comparing them back in
    `check`, so the round-trip is consistent (a raw H2 slug may carry spaces,
    `/`, em-dashes, etc.)."""
    s = re.sub(r"[^a-z0-9]+", "-", slug.lower()).strip("-")
    return s or "untitled"


def ledger_slugs(path: Path) -> "set[str]":
    """H2 task slugs recorded in a ledger file (active.md)."""
    slugs = set()
    if not path.exists():
        return slugs
    for line in path.read_text(errors="replace").splitlines():
        m = H2_RE.match(line)
        if m:
            slugs.add(_slugify_h2(m.group(1)))
    return slugs


# --------------------------------------------------------------------------- #
# findings — a drift line plus WHICH FILES it is about
#
# `check` grades the whole repo, which is right on main and wrong on a branch.
# `mind_ledger_merge.yml` runs it over the merged tree, so a ledger branch that
# added three completion records was refused because an unrelated active.md row
# carried no `library-pr:` (run 34677840370, 2026-09-12) — drift the branch
# neither caused nor could fix. A branch can only be held to its own diff, so
# every finding carries the paths it is ABOUT and `check --paths` grades it
# against them; findings about anything else are printed as `~ out of scope`
# and leave the exit code alone.
# --------------------------------------------------------------------------- #
class Finding(NamedTuple):
    """One drift/warning line plus what it is about.

    `paths` are repo-relative posix paths the finding concerns. `entries` are
    the `(registry file, slug)` pairs it concerns, graded separately because a
    registry file holds many unrelated entries — naming `active.md` in a diff
    must not drag in every other row. So a finding about an entry keeps the
    registry file OUT of `paths`: the file reaches it only through `entries`,
    where `--base` can narrow it to the rows the diff touched."""

    msg: str
    paths: "tuple[str, ...]" = ()
    entries: "tuple[tuple[str, str], ...]" = ()


def _rel(root: Path, path: Path) -> str:
    """Repo-relative posix path, or the absolute one if it is outside root."""
    try:
        return path.resolve().relative_to(root.resolve()).as_posix()
    except ValueError:
        return path.as_posix()


def entry_files(root: Path, slug: str, raw: "str | None" = None) -> "list[str]":
    """The files a registry entry is about: its `prompt:` path, the active/
    prompt its slug names, and any complete/ record of the same slug.

    This is what makes `--paths <the record this branch wrote>` scope in the
    `active.md` row that should have been dropped with it — the row and the
    record are the same task under two names."""
    out: "list[str]" = []
    if raw:
        resolved, _ = resolve_prompt(root, raw.split()[0])
        if resolved is not None:
            out.append(_rel(root, resolved))
    want = safe_name(slug)
    active = root / "active"
    if active.is_dir():
        out += [
            _rel(root, f)
            for f in sorted(active.glob("*.md"))
            if safe_name(f.stem) == want
        ]
    complete = root / "complete"
    if complete.is_dir():
        archive = complete / "archive"
        out += [
            _rel(root, f)
            for f in sorted(complete.rglob("*.md"))
            if f.name != "index.md"
            and archive not in f.parents
            and safe_name(f.stem) == want
        ]
    return list(dict.fromkeys(out))


def scope_paths(root: Path, raw) -> "list[str]":
    """Normalise `--paths` values to repo-relative posix paths.

    Tolerant on purpose — the caller is usually a workflow pasting
    `git diff --name-only` output, which may arrive repeated, space-separated,
    absolute, or `./`-prefixed."""
    out: "list[str]" = []
    for item in raw or []:
        for part in str(item).split():
            p = part.strip().strip('"').rstrip("/")
            if not p:
                continue
            cand = Path(p)
            if cand.is_absolute():
                p = _rel(root, cand)
            elif p.startswith("./"):
                p = p[2:]
            if p and p not in out:
                out.append(p)
    return out


def _covered(path: str, wanted: "list[str]") -> bool:
    """Is `path` one of the wanted paths, or under a wanted directory?"""
    return any(path == w or path.startswith(w + "/") for w in wanted)


HUNK_RE = re.compile(r"^@@ -\d+(?:,\d+)? \+(\d+)(?:,(\d+))? @@")


def touched_entries(root: Path, registry: str, base: "str | None") -> "set[str] | None":
    """`safe_name` slugs of the registry entries the diff against `base` touched.

    None means "cannot tell" (no `--base`, no git, an unknown ref) — the caller
    then treats every entry in a listed registry file as in scope, which is the
    safe direction: it can only report more drift, never less."""
    if not base:
        return None
    path = root / registry
    if not path.is_file():
        return None
    if not _git(root, ["rev-parse", "--verify", "--quiet", f"{base}^{{commit}}"]):
        return None
    lines = path.read_text(errors="replace").splitlines()
    # line number (1-based) -> the entry heading it sits under
    owner: "list[str | None]" = []
    current: "str | None" = None
    for line in lines:
        m = H2_RE.match(line)
        if m:
            current = safe_name(_slugify_h2(m.group(1)))
        owner.append(current)

    touched: "set[str]" = set()
    for line in _git(root, ["diff", "--unified=0", base, "--", registry]):
        m = HUNK_RE.match(line)
        if not m:
            continue
        start = int(m.group(1))
        count = int(m.group(2)) if m.group(2) is not None else 1
        # A pure deletion (count 0) is anchored at the line BEFORE it in the
        # new file — that line's entry is the one that lost something.
        first = max(start, 1)
        for ln in range(first, first + max(count, 1)):
            if 1 <= ln <= len(owner) and owner[ln - 1]:
                touched.add(owner[ln - 1])
    return touched


def in_scope(
    root: Path,
    finding: Finding,
    wanted: "list[str]",
    base: "str | None" = None,
    _touched: "dict | None" = None,
) -> bool:
    """Is this finding about one of the wanted paths?

    A finding with neither paths nor entries is repo-wide (a shallow-clone
    note, say) and is always in scope — scoping narrows what a branch is
    ANSWERABLE for, and nothing is answerable for a fact about the checkout."""
    if not wanted:
        return True
    if not finding.paths and not finding.entries:
        return True
    if any(_covered(p, wanted) for p in finding.paths):
        return True
    cache = _touched if _touched is not None else {}
    for reg, slug in finding.entries:
        if any(_covered(p, wanted) for p in entry_files(root, slug)):
            return True
        if not _covered(reg, wanted):
            continue
        if reg not in cache:
            cache[reg] = touched_entries(root, reg, base)
        touched = cache[reg]
        if touched is None or safe_name(slug) in touched:
            return True
    return False


def scope_findings(
    root: Path,
    findings: "list[Finding]",
    wanted: "list[str]",
    base: "str | None" = None,
) -> "tuple[list[Finding], list[Finding]]":
    """Split findings into (in scope, out of scope) for `--paths`."""
    cache: "dict[str, set[str] | None]" = {}
    hits, misses = [], []
    for f in findings:
        (hits if in_scope(root, f, wanted, base, cache) else misses).append(f)
    return hits, misses


# --------------------------------------------------------------------------- #
# registry integrity
#
# The registry files are the first thing a task-selection pass reads, so a wrong
# entry costs a whole session before it is noticed. `check` used to ignore them
# entirely — it never opened planned.md or parked.md and never resolved a single
# `prompt:` path, so it printed OK over a planned.md in which 8 of 12 entries
# were wrong (2026-08-08 audit).
# --------------------------------------------------------------------------- #
REGISTRY_FILES = ("active.md", "planned.md", "parked.md")

# A field is a ZERO-INDENT `- key: value`. Nested two-space bullets are values
# of their parent key (`  - SomeRepo: some-branch` under `repos:`), NOT fields —
# reading them as fields would invent keys out of branch names.
FIELD_RE = re.compile(r"^-\s*([^:\s][^:]*?):\s*(.*)$")

# Which state folder(s) each registry's prompts may live in. parked.md takes
# BOTH: it holds tasks that were merely scoped (prompt still in draft/) and
# tasks that were started and then parked (prompt already advanced to active/).
EXPECTED_STATE = {
    "active.md": {"active"},
    "planned.md": {"draft"},
    "parked.md": {"draft", "active"},
}


def registry_entries(path: Path) -> "list[tuple[str, dict]]":
    """[(slug, {key: value})] for each `## slug` section of a registry file.

    First occurrence of a key wins, matching how a reader scans the block."""
    entries: "list[tuple[str, dict]]" = []
    if not path.exists():
        return entries
    fields: "dict[str, str]" = {}
    slug = None
    for line in path.read_text(errors="replace").splitlines():
        m = H2_RE.match(line)
        if m:
            if slug is not None:
                entries.append((slug, fields))
            slug, fields = _slugify_h2(m.group(1)), {}
            continue
        if slug is None:
            continue
        f = FIELD_RE.match(line)
        if f:
            fields.setdefault(f.group(1).strip(), f.group(2).strip())
    if slug is not None:
        entries.append((slug, fields))
    return entries


def resolve_prompt(root: Path, raw: str) -> "tuple[Path | None, str | None]":
    """(path, state) for a registry `prompt:` value, else (None, None).

    Mirrors the fallback chain AGENTS.md documents for `$start-dev`: the literal
    path, the pre-lifecycle `PyAutoMind/<work-type>/<target>/` and bare
    `<work-type>/<target>/` forms under draft/, and the bare filename in active/
    or as a complete/ record. `state` is the state folder the file ACTUALLY sits
    in, which is what makes a state contradiction visible — resolving is not the
    same as being in the right place."""
    rel = raw[len("PyAutoMind/") :] if raw.startswith("PyAutoMind/") else raw
    stripped = rel[len("draft/") :] if rel.startswith("draft/") else rel
    name = Path(rel).name

    candidates = [root / rel, root / "draft" / stripped, root / "active" / name]
    complete = root / "complete"
    if complete.is_dir():
        candidates += [
            f
            for f in sorted(complete.rglob(name))
            if (complete / "archive") not in f.parents
        ]

    for cand in candidates:
        if cand.is_file():
            try:
                top = cand.resolve().relative_to(root.resolve()).parts[0]
            except ValueError:
                return cand, "outside"
            return cand, top if top in ("draft", "active", "complete") else "other"
    return None, None


def registry_problems(root: Path) -> "list[str]":
    """Drift across active.md / planned.md / parked.md (message lines only)."""
    return [f.msg for f in registry_findings(root)]


def registry_findings(root: Path) -> "list[Finding]":
    """Drift across active.md / planned.md / parked.md, each attributed to the
    registry file, the entry and the prompt path it is about (`--paths`)."""
    problems: "list[Finding]" = []
    seen: "dict[str, str]" = {}

    for reg in REGISTRY_FILES:
        for slug, fields in registry_entries(root / reg):
            key = safe_name(slug)
            if key in seen and seen[key] != reg:
                problems.append(
                    Finding(
                        f"slug listed in two registries: {slug} ({seen[key]} + {reg})",
                        (),
                        ((seen[key], slug), (reg, slug)),
                    )
                )
            seen.setdefault(key, reg)

            raw = fields.get("prompt")
            if not raw:
                continue
            # Entries annotate the path with a trailing parenthetical
            # ("... .md (carries the phase-1 record)") — the path is the first
            # token, the rest is prose for a human.
            raw = raw.split()[0]
            entry = ((reg, slug),)
            resolved, state = resolve_prompt(root, raw)
            if resolved is None:
                problems.append(
                    Finding(
                        f"{reg}: {slug}: prompt path does not resolve: {raw}",
                        (raw,),
                        entry,
                    )
                )
                continue

            rel = resolved.relative_to(root).as_posix()
            where = (rel,)
            expected = EXPECTED_STATE[reg]
            if state == "complete":
                problems.append(
                    Finding(
                        f"{reg}: {slug}: prompt is a complete/ record (shipped but "
                        f"still listed): {rel}",
                        where,
                        entry,
                    )
                )
            elif state not in expected:
                want = "/ or ".join(sorted(expected))
                problems.append(
                    Finding(
                        f"{reg}: {slug}: prompt is in {state}/ but {reg} implies "
                        f"{want}/: {rel}",
                        where,
                        entry,
                    )
                )
            elif rel != raw:
                problems.append(
                    Finding(
                        f"{reg}: {slug}: legacy prompt path, resolves only via "
                        f"fallback: {raw} -> {rel}",
                        where,
                        entry,
                    )
                )
    return problems


# --------------------------------------------------------------------------- #
# task dates
#
# Until 2026-08-23 the Mind dated only what it FINISHED: every complete/ record
# carries `completed:`, but a task that had merely been picked up carried no
# date at all. active.md rows said it in prose when a session remembered to
# ("- issue: …/1501 (issued 2026-08-19)"), which nothing could read back — so
# the Mind could answer "what shipped in July?" and not "what did we start?".
#
# The convention: every registry entry carries ONE zero-indent date field, and
# every issued prompt an `Issued:` header line. The KEY names the event, so the
# date reads as something that happened rather than a bare timestamp:
#
#     active.md    - issued: YYYY-MM-DD    the day the task got its issue
#     planned.md   - filed:  YYYY-MM-DD    the day it was scoped
#     parked.md    - parked: YYYY-MM-DD    the day it stopped
#     active/*.md  Issued: YYYY-MM-DD      the prompt's own copy (survives a
#                                          registry row going missing)
#
# `dates` reports what carries none; `dates --write` backfills from git — the
# commit that first introduced the entry, or that moved the prompt into
# active/. Retroactive by construction: the history already knows the dates,
# they were simply never written down where a reader could see them.
# --------------------------------------------------------------------------- #
ISO_DATE_RE = re.compile(r"\b(\d{4}-\d{2}-\d{2})\b")

# Date keys a registry entry may carry, most task-authoritative first. The
# first one present wins, so an entry that was filed, then issued, dates from
# the issue — the later, more specific event.
DATE_KEYS = (
    "issued",
    "registered",
    "started",
    "planned",
    "filed",
    "parked",
    "found",
    "completed",
    "shipped",
)

# The key each registry's entries SHOULD carry — what `--write` inserts.
REGISTRY_DATE_KEY = {
    "active.md": "issued",
    "planned.md": "filed",
    "parked.md": "parked",
}

# The prompt-header form. These join the light header convention (REFERENCE.md
# "Prompt file format") — optional like every other key, and never YAML. The
# key names the state the prompt was in when the date happened, so the two
# never have to be told apart by which folder the file currently sits in:
#
#   draft/   Filed:  YYYY-MM-DD   the day the prompt was written
#   active/  Issued: YYYY-MM-DD   the day it got its GitHub issue
#
# The backlog is the LARGEST pool of tasks the Mind holds — 150 prompts against
# a handful of live rows — so leaving `draft/` undated left the recent feed
# unable to see most of the work (2026-08-23).
PROMPT_DATE_KEY = {"draft": "Filed", "active": "Issued"}
PROMPT_DATE_KEYS = tuple(PROMPT_DATE_KEY.values())
_HEADER_FIELD_RE = re.compile(
    r"^(Type|Target|Repos|Difficulty|Autonomy|Priority|Status|Issued|Filed|"
    r"Epic|Phase|Blocked-by|Closes-when):",
    re.IGNORECASE,
)


def entry_date(fields: "dict[str, str]") -> "tuple[str | None, str | None]":
    """(date, key) for a registry entry, or (None, None) when it carries none.

    Only a key from DATE_KEYS counts. A date sitting in some other field's
    prose is invisible on purpose — `- issue: …/1501 (issued 2026-08-19)` is
    exactly the un-machine-readable habit this convention replaces (backfill
    still mines it, see `_prose_date`)."""
    for key in DATE_KEYS:
        value = fields.get(key)
        if not value:
            continue
        m = ISO_DATE_RE.search(value)
        if m:
            return m.group(1), key
    return None, None


def prompt_date(text: str) -> "tuple[str | None, str | None]":
    """(date, key) from a prompt's `Filed:` / `Issued:` header, else (None, None).

    Header only (first 30 lines), matching how every other prompt field is
    read — a date deep in the prose is prose. `Issued:` wins when a prompt
    carries both: it is the later, more specific event, and an issued prompt
    keeps the `Filed:` it had as a draft."""
    found = {}
    for line in text.splitlines()[:30]:
        m = re.match(r"(Issued|Filed):\s*(\S.*)", line.strip(), re.IGNORECASE)
        if m:
            d = ISO_DATE_RE.search(m.group(2))
            if d:
                found.setdefault(m.group(1).capitalize(), d.group(1))
    for key in ("Issued", "Filed"):
        if key in found:
            return found[key], key
    return None, None


def prompt_issued_date(text: str) -> "str | None":
    """Back-compat shim: the prompt's header date, whichever key carries it."""
    return prompt_date(text)[0]


def _prose_date(fields: "dict[str, str]") -> "str | None":
    """Earliest ISO date anywhere in an entry's field values.

    The backfill's second source: entries that DID record when they started,
    just not where `entry_date` looks. Earliest wins because the later dates
    in an entry are progress notes, and the entry's own date is its first."""
    found = sorted(m for v in fields.values() for m in ISO_DATE_RE.findall(v))
    return found[0] if found else None


def _git(root: Path, args: "list[str]") -> "list[str]":
    """`git` output lines, or [] on any failure.

    Empty on no git, not a repo, a fresh template checkout — the backfill
    degrades to its other sources rather than dying."""
    import subprocess

    try:
        out = subprocess.run(
            ["git", "-C", str(root), *args], capture_output=True, text=True, timeout=30
        )
    except (OSError, subprocess.SubprocessError):
        return []
    if out.returncode != 0:
        return []
    return [ln.strip() for ln in out.stdout.splitlines() if ln.strip()]


def _shallow_boundary(root: Path) -> "str | None":
    """Date of the oldest commit a SHALLOW clone can see, else None.

    A shallow checkout (CI, a cloud session) has no history before its
    boundary, so `git log` reports the boundary commit as the day everything
    older was "introduced" — every backfill in one clone would come out the
    same wrong date. Anything at or before the boundary is therefore not
    evidence, and the caller falls through to a slower but honest source."""
    if _git(root, ["rev-parse", "--is-shallow-repository"])[:1] != ["true"]:
        return None
    dates = _git(root, ["log", "--format=%ad", "--date=short"])
    return dates[-1] if dates else None


def _git_dates(root: Path, args: "list[str]") -> "list[str]":
    """`git log` short author dates for a pathspec/pickaxe, newest first."""
    return _git(root, ["log", "--format=%ad", "--date=short", *args])


def _oldest(dates: "list[str]", boundary: "str | None") -> "str | None":
    """The oldest date in a `git log` answer, unless the clone truncates it."""
    if not dates:
        return None
    oldest = dates[-1]
    return None if boundary and oldest <= boundary else oldest


def git_entry_date(
    root: Path, registry: str, slug: str, boundary: "str | None" = None
) -> "str | None":
    """The day this entry's `## slug` heading first appeared in its registry."""
    return _oldest(_git_dates(root, [f"-S## {slug}", "--", registry]), boundary)


def git_prompt_date(
    root: Path, rel: str, state: str, boundary: "str | None" = None
) -> "str | None":
    """The day a prompt reached the state its folder says it is in.

    The two states want opposite readings of the same history, and the switch
    is `--follow`:

    * `active/` — the day it ARRIVED there, i.e. was issued. `git mv` from
      draft/ records as an add at the new path, which is exactly that event,
      so following the rename back would report the wrong day.
    * `draft/` — the day the prompt was WRITTEN, wherever it lived then. The
      2026-07-13 lifecycle migration `git mv`-ed 42 prompts in one commit;
      without `--follow` all 42 date from the migration rather than from
      themselves, which is a fact about the repo's plumbing, not the work.
    """
    args = ["--diff-filter=A", "--", rel]
    if state == "draft":
        args = ["--follow"] + args
    return _oldest(_git_dates(root, args), boundary)


def _insert_registry_date(
    lines: "list[str]", start: int, key: str, date: str
) -> "list[str]":
    """Insert `- key: date` into the entry whose `## ` heading is at `start`.

    Placed after the `- issue:` field (and its wrapped continuation lines) when
    there is one, so an entry reads identity-then-date; otherwise it becomes
    the entry's first field."""
    i = start + 1
    at = i
    while i < len(lines) and not H2_RE.match(lines[i]):
        f = FIELD_RE.match(lines[i])
        if f and f.group(1).strip() == "issue":
            i += 1
            while i < len(lines) and lines[i][:1].isspace() and lines[i].strip():
                i += 1
            at = i
            break
        if f:
            at = i
            break
        i += 1
    return lines[:at] + [f"- {key}: {date}"] + lines[at:]


def _insert_prompt_date(text: str, date: str, key: str = "Issued") -> str:
    """Insert `<key>: <date>` into a prompt's light metadata header.

    After the last header field (skipping the bullet list a `Repos:` field
    owns) when there is a header; else under the title heading; else at the
    very top. Every existing line survives verbatim, including line endings —
    the prompt body is the human's, not the tool's."""
    lines = text.splitlines()
    head = lines[:30]
    last = max(
        (i for i, ln in enumerate(head) if _HEADER_FIELD_RE.match(ln.strip())),
        default=None,
    )
    if last is not None:
        # A header field's value may run on: the bullet list a `Repos:` field
        # owns, an indented wrap, or a bare continuation line ("Status: issued
        # … / (do not start dev)"). The header block ends at the first blank
        # line, so append there rather than splitting somebody's value in two.
        at = last + 1
        while at < len(lines) and lines[at].strip():
            at += 1
        new = lines[:at] + [f"{key}: {date}"] + lines[at:]
    else:
        first = next((i for i, ln in enumerate(lines) if ln.strip()), 0)
        if lines and lines[first].lstrip().startswith("#"):
            new = lines[: first + 1] + ["", f"{key}: {date}"] + lines[first + 1 :]
        else:
            new = [f"{key}: {date}", ""] + lines
    nl = "\r\n" if "\r\n" in text else "\n"
    return nl.join(new) + (nl if text.endswith("\n") else "")


def undated_entries(root: Path) -> "list[dict]":
    """Registry entries carrying no DATE_KEYS date."""
    out = []
    for reg in REGISTRY_FILES:
        for slug, fields in registry_entries(root / reg):
            date, _ = entry_date(fields)
            if date is None:
                out.append({"registry": reg, "slug": slug, "fields": fields})
    return out


def state_prompts(root: Path) -> "list[tuple[Path, str]]":
    """Every prompt the Mind holds as (path, state) — `draft/` and `active/`.

    `complete/` is excluded: a record is already dated by definition, and its
    date is the ledger's job, not this one's."""
    out = []
    active = root / "active"
    if active.is_dir():
        out += [(f, "active") for f in sorted(active.glob("*.md"))]
    drafts = root / "draft"
    if drafts.is_dir():
        out += [
            (f, "draft") for f in sorted(drafts.rglob("*.md")) if f.name != "README.md"
        ]
    return out


def undated_prompts(root: Path) -> "list[Path]":
    """Prompts carrying no date header, in either state folder."""
    return [
        f
        for f, _state in state_prompts(root)
        if prompt_date(f.read_text(errors="replace"))[0] is None
    ]


# The Intake Agent stamps every prompt it files with a trailer naming the day
# ("<!-- formalised by the Intake (Conception) Agent on 2026-07-09 from … -->").
# 53 of the backlog's 150 prompts carry one — the prompt's own claim about when
# it was conceived, and the fallback when git cannot see far enough back.
_INTAKE_TRAILER = re.compile(r"Intake \(Conception\) Agent on\s+(\d{4}-\d{2}-\d{2})")


def intake_trailer_date(text: str) -> "str | None":
    m = _INTAKE_TRAILER.search(text)
    return m.group(1) if m else None


# A backfilled date is INFERRED, and says so in the file. A writer that knows
# the date (create_issue, at the moment it opens the issue) writes a bare
# `Issued: 2026-08-19`; anything reconstructed afterwards carries its source,
# so a reader can tell "this is when it happened" from "this is our best
# reconstruction of when it happened" without going back to git.
BACKFILL_NOTE = "(backfilled from {source})"


def _registry_claim(root: Path) -> "dict[str, tuple[str, str, str]]":
    """{prompt path -> (date, key, registry)} for every dated registry entry.

    The Mind's own record of when a task changed state — the best evidence
    left for a prompt whose issue date pre-dates what this clone can see."""
    out = {}
    for reg in REGISTRY_FILES:
        for _slug, fields in registry_entries(root / reg):
            raw = (fields.get("prompt") or "").split()
            date, key = entry_date(fields)
            if raw and date:
                out.setdefault(raw[0], (date, key, reg))
    return out


def backfill_dates(root: Path, apply: bool = False) -> "list[dict]":
    """Date every undated registry entry and issued prompt, retroactively.

    Read-only unless `apply`. Each result records where the date came from, so
    a backfill is auditable rather than anonymous, and every inferred date is
    annotated in the file it lands in:

      `git`         the commit that introduced the entry / the active/ prompt
      `<registry>`  the dated registry entry that claims this prompt
      `prose`       a date the entry or prompt already stated in its own text
      `unknown`     nothing to go on — reported, never guessed

    A shallow clone cannot see far enough back for the `git` source (see
    `_shallow_boundary`); the chain then falls through to the Mind's own
    records, which is why they are consulted at all.
    """
    results = []
    boundary = _shallow_boundary(root)

    for reg in REGISTRY_FILES:
        path = root / reg
        if not path.exists():
            continue
        key = REGISTRY_DATE_KEY[reg]
        pending = []
        for slug, fields in registry_entries(path):
            if entry_date(fields)[0] is not None:
                continue
            date, source = git_entry_date(root, reg, slug, boundary), "git"
            if date is None:
                date, source = _prose_date(fields), "prose"
            if date is None:
                source = "unknown"
            results.append(
                {"what": f"{reg}: {slug}", "key": key, "date": date, "source": source}
            )
            if date:
                pending.append((slug, date, source))
        if not (apply and pending):
            continue
        lines = path.read_text(errors="replace").splitlines()
        # Bottom-up: inserting into a later entry cannot shift an earlier
        # entry's heading index out from under the next insert.
        by_slug = {s: (d, src) for s, d, src in pending}
        heads = [
            (i, _slugify_h2(m.group(1)))
            for i, ln in enumerate(lines)
            if (m := H2_RE.match(ln))
        ]
        for i, slug in reversed(heads):
            if slug in by_slug:
                date, source = by_slug[slug]
                value = f"{date} {BACKFILL_NOTE.format(source=source)}"
                lines = _insert_registry_date(lines, i, key, value)
        path.write_text("\n".join(lines) + "\n")

    claims = _registry_claim(root)
    for f, state in state_prompts(root):
        text = f.read_text(errors="replace")
        if prompt_date(text)[0] is not None:
            continue
        rel = f.relative_to(root).as_posix()
        key = PROMPT_DATE_KEY[state]
        date, source = git_prompt_date(root, rel, state, boundary), "git"
        if date is None:
            trailer = intake_trailer_date(text)
            if trailer:
                date, source = trailer, "the prompt's intake trailer"
        if date is None and rel in claims:
            claimed, claim_key, claim_reg = claims[rel]
            date, source = claimed, f"{claim_reg} `{claim_key}:`"
        if date is None:
            m = ISO_DATE_RE.search(text)
            date, source = (m.group(1), "prose") if m else (None, "unknown")
        results.append({"what": rel, "key": key, "date": date, "source": source})
        if date and apply:
            value = f"{date} {BACKFILL_NOTE.format(source=source)}"
            f.write_text(_insert_prompt_date(text, value, key))

    return results


# --------------------------------------------------------------------------- #
# the online leg — tracking-issue state
#
# The offline checks catch STRUCTURAL rot (bad paths, state contradictions).
# They cannot catch the class that costs most: an entry describing work that is
# finished. The 2026-08-08 audit found six such entries, including the whole
# M0-M3 release-validation chain, and not one was locally detectable — every one
# had correct upstream state (a closed issue, a merged PR, a capability live on
# main) that the Mind simply never read back. This is that read-back.
#
# Deliberately NOT part of `check`: it needs the network and `gh` credentials,
# and `check` is wired into CI where it must stay hermetic.
# --------------------------------------------------------------------------- #
# Only TRACKING refs. A task's `library-pr:`/`workspace-pr:` are merged by
# definition once it ships, so reporting those as closed would be pure noise.
ISSUE_FIELDS = ("issue", "epic")
ISSUE_URL_RE = re.compile(r"https://github\.com/([\w.-]+)/([\w.-]+)/issues/(\d+)")

# The one PR reference that IS tracking state: a `status:` field declaring the
# task is waiting on an open PR. When that PR merges, the ship bookkeeping
# (record + retire + issue close) is owed — and if the shipping session dies
# first, the entry goes stale with its tracking ISSUE still open, which is
# exactly the case the issue leg above cannot see. (version-stamp-sync-guards,
# 2026-08-17: six PRs merged, session died after the "Shipped" comment; found
# two days later only by a manual sweep.)
PR_URL_RE = re.compile(r"https://github\.com/([\w.-]+)/([\w.-]+)/pull/(\d+)")
PR_OPEN_TOKEN = "pr-open"


class GhUnavailable(RuntimeError):
    """`gh` is not installed. Distinct from "gh ran and said no" so the command
    can report "could not run" instead of the far worse "nothing to report"."""


def registry_issue_refs(root: Path) -> "list[tuple[str, str, str]]":
    """(registry, slug, issue_url) for every entry carrying a tracking issue.

    Entries legitimately carry prose instead of a URL ("(no issue — a
    human-authorized release drive)", "NEEDS A FRESH ISSUE — ..."); those have
    nothing to query and are skipped rather than reported."""
    refs = []
    for reg in REGISTRY_FILES:
        for slug, fields in registry_entries(root / reg):
            for key in ISSUE_FIELDS:
                m = ISSUE_URL_RE.search(fields.get(key, ""))
                if m:
                    refs.append((reg, slug, m.group(0)))
    return refs


def _http_api_state(owner: str, repo: str, kind: str, num: str) -> str:
    """One GitHub REST read via stdlib urllib — the gh-free fallback path.

    `kind` is "issues" or "pulls". Sends `GITHUB_TOKEN`/`GH_TOKEN` when set
    (CI runners always have one; anonymous works for public repos, rate-limited).
    Returns "merged" for a merged PR, else the API `state`, else "unreadable: …"
    — never raises, so one dead URL cannot sink the whole report."""
    import json
    import os
    import urllib.error
    import urllib.request

    req = urllib.request.Request(
        f"https://api.github.com/repos/{owner}/{repo}/{kind}/{num}",
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "pyautomind-lifecycle",
        },
    )
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.load(resp)
    except urllib.error.HTTPError as e:
        return f"unreadable: HTTP {e.code}"
    except Exception as e:  # URLError, timeout, bad JSON — report, don't crash
        return f"unreadable: {e.__class__.__name__}"
    if kind == "pulls" and data.get("merged_at"):
        return "merged"
    return data.get("state", "unknown")


def _states_via_gh_or_http(
    urls: "list[str]", url_re: "re.Pattern", kind: str, jq: str
) -> "dict[str, str]":
    """{url: state} via the `gh` CLI, falling back to plain HTTPS when gh is
    not installed (cloud/web sessions, bare CI images). Online leg only."""
    import subprocess

    states: "dict[str, str]" = {}
    gh_missing = False
    for url in urls:
        m = url_re.match(url)
        if not m:
            continue
        owner, repo, num = m.groups()
        if gh_missing:
            states[url] = _http_api_state(owner, repo, kind, num)
            continue
        try:
            r = subprocess.run(
                ["gh", "api", f"repos/{owner}/{repo}/{kind}/{num}", "--jq", jq],
                capture_output=True,
                text=True,
            )
        except FileNotFoundError:
            gh_missing = True
            states[url] = _http_api_state(owner, repo, kind, num)
            continue
        if r.returncode != 0:
            tail = (r.stderr.strip().splitlines() or ["error"])[-1]
            states[url] = f"unreadable: {tail}"
            continue
        states[url] = r.stdout.strip()
    return states


def _gh_issue_states(urls: "list[str]") -> "dict[str, str]":
    return _states_via_gh_or_http(urls, ISSUE_URL_RE, "issues", ".state")


def _gh_pr_states(urls: "list[str]") -> "dict[str, str]":
    return _states_via_gh_or_http(
        urls, PR_URL_RE, "pulls", 'if .merged_at then "merged" else .state end'
    )


def issue_problems(root: Path, fetch=None) -> "list[str]":
    """Registry entries whose tracking issue is CLOSED — i.e. finished work
    still listed as pending.

    `fetch` maps urls -> {url: state}; injectable so the logic is testable
    without a network."""
    refs = registry_issue_refs(root)
    if not refs:
        return []
    fetch = fetch or _gh_issue_states
    states = fetch([url for _, _, url in refs])

    problems = []
    for reg, slug, url in refs:
        state = states.get(url, "unknown")
        if state == "closed":
            problems.append(
                f"{reg}: {slug}: tracking issue is CLOSED but the entry is still "
                f"listed as pending: {url}"
            )
        elif state != "open":
            problems.append(
                f"{reg}: {slug}: could not read issue state ({state}): {url}"
            )
    return problems


def registry_pr_refs(root: Path) -> "list[tuple[str, str, str]]":
    """(registry, slug, pr_url) for every entry whose `status:` declares an
    open PR. Only the `status:` field is read — a PR URL anywhere else in the
    entry (prose, `library-pr:` history) is not a claim of in-flight state."""
    refs = []
    for reg in REGISTRY_FILES:
        for slug, fields in registry_entries(root / reg):
            status = fields.get("status", "")
            if PR_OPEN_TOKEN not in status:
                continue
            for m in PR_URL_RE.finditer(status):
                refs.append((reg, slug, m.group(0)))
    return refs


def pr_problems(root: Path, fetch=None) -> "list[str]":
    """Registry entries whose `status: pr-open` PR is no longer open.

    The complement of `issue_problems`: when a shipping session dies between
    the merge and the bookkeeping, the tracking issue is never closed — so the
    issue leg stays green while the entry rots. The merged PR is the one
    signal that survives the crash. `fetch` is injectable for tests."""
    refs = registry_pr_refs(root)
    if not refs:
        return []
    fetch = fetch or _gh_pr_states
    states = fetch([url for _, _, url in refs])

    problems = []
    for reg, slug, url in refs:
        state = states.get(url, "unknown")
        if state == "merged":
            problems.append(
                f"{reg}: {slug}: status says pr-open but the PR is MERGED — "
                f"the ship bookkeeping (record + retire + issue close) was "
                f"never done: {url}"
            )
        elif state == "closed":
            problems.append(
                f"{reg}: {slug}: status says pr-open but the PR was CLOSED "
                f"without merging: {url}"
            )
        elif state != "open":
            problems.append(f"{reg}: {slug}: could not read PR state ({state}): {url}")
    return problems


# --------------------------------------------------------------------------- #
# the PR ledger
#
# `library-pr:` / `workspace-pr:` were written by ship_library and read by /prm
# for months before anything validated them: they were absent from the
# `active.md` schema, so a row could declare `status: awaiting-merge` and name
# no PR at all, and /prm would have nothing to merge. The keys are REPEATABLE —
# one task may open several PRs of a kind — which is why they need their own
# parse: `registry_entries` keeps the first occurrence of a key, matching how a
# reader scans a block, and would silently drop the rest.
#
# The chain these keys carry is documented once in REFERENCE.md ("The PR keys"
# and "The pending-release chain"); this module only enforces it.
# --------------------------------------------------------------------------- #
PR_KEYS = ("library-pr", "workspace-pr")

# A `status:` containing any of these declares the PRs exist, so the row must
# say where they are. Matched case-insensitively against the status line only.
SHIP_STATUS_TOKENS = ("awaiting-merge", "pr open", "pr-open", "shipped")

# How long a `complete/` record may keep an uncleared `pending-release:` before
# the check mentions it. A warning, never an error: the library may simply not
# have been released yet, which is the normal state of the key. Releases ship
# every few days, so two weeks uncleared already means a missed sweep (the
# 2026-09-27 .. 2026-10-04 releases went unswept for 10 days under a 30-day
# window that never fired).
PENDING_RELEASE_STALE_DAYS = 14

# The PUBLISHED SET — the only repos a `pending-release:` link may name, and the
# only repos whose PRs carry the `pending-release` label. Defined once, here.
# It mirrors the `release` job matrix of PyAutoHands/.github/workflows/release.yml
# (the job that twine-uploads to PyPI and pushes the bare `<version>` tag); a
# repo outside it is never published, so no release could ever clear a link to
# it. Workspaces are tagged by `release_workspaces` but never uploaded to PyPI,
# and organs ship on merge: neither belongs here. Change it only together with
# that matrix (and PyAutoBrain/bin/ensure_workspace_labels.sh).
PUBLISHED_REPOS = (
    "PyAutoNerves",
    "PyAutoFit",
    "PyAutoArray",
    "PyAutoGalaxy",
    "PyAutoLens",
    "PyAutoReduce",
)
# The GitHub owner the published set lives under, and the repo whose latest
# GitHub release names the current version (`--version latest`).
PUBLISHED_OWNER = "PyAutoLabs"
RELEASE_VERSION_REPO = "PyAutoLens"

# A well-formed value: `<repo>@https://github.com/<owner>/<repo>/pull/<n>`,
# nothing else on the line, and the two repo names agree.
PENDING_RELEASE_RE = re.compile(
    r"^([\w.-]+)@https://github\.com/([\w.-]+)/([\w.-]+)/pull/(\d+)$"
)


def registry_multi(path: Path) -> "list[tuple[str, dict[str, list[str]]]]":
    """[(slug, {key: [value, ...]})] — every occurrence of every key.

    The repeat-tolerant twin of `registry_entries`. Used only where a key is
    legitimately repeatable (the PR keys, `pending-release:`, `release-gate:`);
    everything else should keep reading `registry_entries`, whose first-wins
    rule matches how a human scans the block."""
    entries: "list[tuple[str, dict[str, list[str]]]]" = []
    if not path.exists():
        return entries
    fields: "dict[str, list[str]]" = {}
    slug = None
    for line in path.read_text(errors="replace").splitlines():
        m = H2_RE.match(line)
        if m:
            if slug is not None:
                entries.append((slug, fields))
            slug, fields = _slugify_h2(m.group(1)), {}
            continue
        if slug is None:
            continue
        f = FIELD_RE.match(line)
        if f:
            fields.setdefault(f.group(1).strip(), []).append(f.group(2).strip())
    if slug is not None:
        entries.append((slug, fields))
    return entries


def pr_urls(values: "list[str]") -> "list[str]":
    """Every PR URL across a repeated key's values.

    Both written forms collapse here: one line per URL (the schema's preferred
    shape) and the older single line of `<url>, <url>`. Trailing prose is
    ignored — the URLs are matched, not the field."""
    out: "list[str]" = []
    for value in values:
        for m in PR_URL_RE.finditer(value):
            if m.group(0) not in out:
                out.append(m.group(0))
    return out


def pr_key_problems(root: Path) -> "list[str]":
    """`active.md` rows that declare open/shipped PRs and name none."""
    return [f.msg for f in pr_key_findings(root)]


def pr_key_findings(root: Path) -> "list[Finding]":
    """The same rule, attributed to the row it is about.

    The row says `/prm` has work to do and then withholds the only thing it
    needs — a contradiction inside one entry, which is exactly what this check
    is for, so it is drift and not a warning."""
    problems: "list[Finding]" = []
    for slug, multi in registry_multi(root / "active.md"):
        status = " ".join(multi.get("status", [])).lower()
        if not any(tok in status for tok in SHIP_STATUS_TOKENS):
            continue
        if any(pr_urls(multi.get(key, [])) for key in PR_KEYS):
            continue
        prompt = (multi.get("prompt") or [None])[0]
        paths: "list[str]" = []
        if prompt:
            resolved, _ = resolve_prompt(root, prompt.split()[0])
            if resolved is not None:
                paths.append(_rel(root, resolved))
        problems.append(
            Finding(
                f"active.md: {slug}: status declares open/shipped PRs but the row "
                f"carries no `library-pr:`/`workspace-pr:` — /prm has nothing to "
                f'merge (REFERENCE.md "The PR keys")',
                tuple(paths),
                (("active.md", slug),),
            )
        )
    return problems


def _record_fields(path: Path) -> "dict[str, list[str]]":
    """The record's own fields — everything above `## Original prompt`.

    `lifecycle.py record` appends the task's starting prompt verbatim, and that
    prompt may itself quote `library-pr:` lines from some other task. Reading
    past the boundary would attribute them to this record."""
    text = path.read_text(errors="replace")
    head = re.split(r"^##\s+Original prompt\s*$", text, maxsplit=1, flags=re.M | re.I)[
        0
    ]
    fields: "dict[str, list[str]]" = {}
    for line in head.splitlines():
        f = FIELD_RE.match(line)
        if f:
            fields.setdefault(f.group(1).strip(), []).append(f.group(2).strip())
    return fields


def pending_release_problems(root: Path, today: "str | None" = None) -> "list[str]":
    """`complete/` records whose `pending-release:` is long uncleared."""
    return [f.msg for f in pending_release_findings(root, today)]


def pending_release_findings(root: Path, today: "str | None" = None) -> "list[Finding]":
    """The same warnings, each attributed to the record it is about.

    A warning by construction: the key means "merged, not yet on PyPI", which
    is a legitimate state for as long as the release takes. What it stops being
    legitimate at is a month — by then either the release happened and
    `/review_release` never swept the ledger, or the release is itself the
    problem."""
    complete = root / "complete"
    archive = complete / "archive"
    if not complete.is_dir():
        return []
    now = _dt.date.fromisoformat(today) if today else _dt.date.today()
    problems: "list[Finding]" = []
    for f in sorted(complete.rglob("*.md")):
        if archive in f.parents or f.name == "index.md":
            continue
        fields = _record_fields(f)
        links = fields.get("pending-release") or []
        if not links:
            continue
        dates = fields.get("completed") or []
        m = ISO_DATE_RE.search(dates[0]) if dates else None
        if not m:
            continue
        age = (now - _dt.date.fromisoformat(m.group(1))).days
        if age < PENDING_RELEASE_STALE_DAYS:
            continue
        problems.append(
            Finding(
                f"{f.relative_to(root)}: `pending-release:` still uncleared "
                f"{age}d after completion ({', '.join(links)}) — if the release "
                f"happened, /review_release never swept the ledger",
                (_rel(root, f),),
            )
        )
    return problems


# --------------------------------------------------------------------------- #
# the pending-release chain: format, and clearing it after a release
#
# REFERENCE.md "The pending-release chain" is the contract. Two leaks motivated
# this block: four releases published without the /review_release sweep, and
# ~90 links named repos that never publish (organs, workspaces, profiling), so
# no release could ever clear them. The format check stops the second; the
# `clear-released` verb makes the first a single command.
# --------------------------------------------------------------------------- #
class PendingLink(NamedTuple):
    """One `- pending-release:` line where the dashboard reads it."""

    path: str  # repo-relative file
    lineno: int  # 1-based
    slug: str  # the active.md row / record the line belongs to
    value: str  # the raw value after the key


def pending_release_lines(root: Path) -> "list[PendingLink]":
    """Every `pending-release:` field the ledger holds.

    `active.md` is read whole; a `complete/` record only above its
    `## Original prompt` boundary (the same head `_record_fields` reads), and
    `complete/archive/` not at all — exactly what the dashboard renders."""
    out: "list[PendingLink]" = []
    files: "list[Path]" = []
    if (root / "active.md").is_file():
        files.append(root / "active.md")
    complete = root / "complete"
    archive = complete / "archive"
    if complete.is_dir():
        files += [
            f
            for f in sorted(complete.rglob("*.md"))
            if archive not in f.parents and f.name != "index.md"
        ]
    for f in files:
        is_record = f.name != "active.md"
        slug = f.stem
        for i, line in enumerate(f.read_text(errors="replace").splitlines(), 1):
            if is_record and re.match(r"^##\s+Original prompt\s*$", line, re.I):
                break
            h = H2_RE.match(line)
            if h:
                slug = _slugify_h2(h.group(1))
                continue
            m = FIELD_RE.match(line)
            if m and m.group(1).strip() == "pending-release":
                out.append(PendingLink(_rel(root, f), i, slug, m.group(2).strip()))
    return out


def parse_pending_value(value: str, published=None):
    """`(repo, owner, number, url)` for a well-formed value, else a reason str."""
    published = PUBLISHED_REPOS if published is None else published
    m = PENDING_RELEASE_RE.match(value)
    if not m:
        return (
            "not `<repo>@https://github.com/<owner>/<repo>/pull/<n>` "
            "(one link per line, no placeholder such as `none`)"
        )
    lib, owner, repo, num = m.groups()
    if lib != repo:
        return f"names {lib} but links a {repo} PR"
    if lib not in published:
        return (
            f"{lib} is not in the published set "
            f"({', '.join(published)}) — no release can ever clear it"
        )
    url = value.split("@", 1)[1]
    return (lib, owner, int(num), url)


def pending_release_format_findings(root: Path, published=None) -> "list[Finding]":
    """Malformed or unpublishable `pending-release:` lines — drift.

    Unlike staleness this is an error: a link that names an unpublished repo,
    or a placeholder like `none — workspace task`, is not "not released yet",
    it is a line that can never be cleared."""
    problems: "list[Finding]" = []
    for link in pending_release_lines(root):
        parsed = parse_pending_value(link.value, published)
        if isinstance(parsed, tuple):
            continue
        where = f"{link.path}:{link.lineno}"
        msg = (
            f"{where}: `pending-release: {link.value}` — {parsed} "
            f'(REFERENCE.md "The pending-release chain")'
        )
        if link.path == "active.md":
            problems.append(Finding(msg, (), (("active.md", link.slug),)))
        else:
            problems.append(Finding(msg, (link.path,)))
    return problems


# -- the network half (opt-in): which links does a release contain? ---------- #
def _gh(args: "list[str]") -> "tuple[int, str, str]":
    import subprocess

    try:
        r = subprocess.run(["gh", *args], capture_output=True, text=True)
    except FileNotFoundError:
        return 127, "", "gh not installed"
    return r.returncode, r.stdout, r.stderr


def resolve_release_version(version: str, owner: str = PUBLISHED_OWNER) -> str:
    """`latest` -> the tag of the latest GitHub release; anything else as given.

    The published tag is the bare version (`2026.10.4.1`); the GitHub release
    is named `v<version>`, so a leading `v` is dropped either way."""
    if version != "latest":
        return version[1:] if version.startswith("v") else version
    code, out, err = _gh(
        [
            "api",
            f"repos/{owner}/{RELEASE_VERSION_REPO}/releases/latest",
            "--jq",
            ".tag_name",
        ]
    )
    if code != 0 or not out.strip():
        raise RuntimeError(f"cannot resolve the latest release: {err.strip()}")
    tag = out.strip()
    return tag[1:] if tag.startswith("v") else tag


def gh_pr_contained(owner: str, repo: str, number: int, tag: str) -> "bool | None":
    """True when the PR's merge commit is in `tag`; False when it is not (or
    the PR never merged); None when GitHub could not say.

    Containment, not dates: `compare/<tag>...<sha>` reports `behind` (or
    `identical`) exactly when the merge commit is an ancestor of the tag — the
    same question as `git merge-base --is-ancestor`, with no clone needed."""
    code, out, _ = _gh(
        [
            "api",
            f"repos/{owner}/{repo}/pulls/{number}",
            "--jq",
            '[.merged_at // "", .merge_commit_sha // ""] | @tsv',
        ]
    )
    if code != 0:
        return None
    merged_at, _, sha = out.strip().partition("\t")
    if not merged_at or not sha:
        return False
    code, out, _ = _gh(
        ["api", f"repos/{owner}/{repo}/compare/{tag}...{sha}", "--jq", ".status"]
    )
    if code != 0:
        return None
    return out.strip() in ("behind", "identical")


def gh_labelled_merged(owner: str, repo: str) -> "list[int]":
    """Merged PRs in `repo` still carrying the `pending-release` label."""
    code, out, _ = _gh(
        [
            "pr",
            "list",
            "--repo",
            f"{owner}/{repo}",
            "--label",
            "pending-release",
            "--state",
            "merged",
            "--limit",
            "500",
            "--json",
            "number",
            "--jq",
            ".[].number",
        ]
    )
    if code != 0:
        return []
    return [int(x) for x in out.split()]


class ReleasePlan(NamedTuple):
    version: str
    released: "list[PendingLink]"  # Mind lines to delete
    gates: (
        "list[tuple[str, int, str]]"  # (path, lineno, lib) release-gate lines to delete
    )
    labels: "list[tuple[str, str, int]]"  # (owner, repo, number) labels to drop
    unknown: "list[str]"  # links GitHub could not answer for


def plan_clear_released(
    root: Path,
    version: str,
    *,
    contained=None,
    labelled=None,
    published=None,
    owner: str = PUBLISHED_OWNER,
) -> ReleasePlan:
    """What a published `version` clears: Mind lines, release-gates, labels.

    `contained(owner, repo, number, tag)` and `labelled(owner, repo)` default
    to the GitHub calls above and are injectable so the logic is testable
    offline. A malformed or unpublishable line is NOT planned for deletion
    here — `check` reports it; this verb only clears what a release cleared."""
    contained = gh_pr_contained if contained is None else contained
    labelled = gh_labelled_merged if labelled is None else labelled
    published = PUBLISHED_REPOS if published is None else published
    cache: "dict[tuple[str, str, int], bool | None]" = {}

    def _is_in(o: str, repo: str, num: int):
        key = (o, repo, num)
        if key not in cache:
            cache[key] = contained(o, repo, num, version)
        return cache[key]

    released: "list[PendingLink]" = []
    unknown: "list[str]" = []
    labels: "list[tuple[str, str, int]]" = []
    for link in pending_release_lines(root):
        parsed = parse_pending_value(link.value, published)
        if not isinstance(parsed, tuple):
            continue
        lib, o, num, url = parsed
        state = _is_in(o, lib, num)
        if state is None:
            unknown.append(url)
        elif state:
            released.append(link)
            if (o, lib, num) not in labels:
                labels.append((o, lib, num))
    for repo in published:
        for num in labelled(owner, repo):
            if (owner, repo, num) in labels:
                continue
            if _is_in(owner, repo, num):
                labels.append((owner, repo, num))

    # A `release-gate: <lib>` on a complete/ record exists for the record's own
    # pending links; once none of that library's remain, the gate is spent.
    gates: "list[tuple[str, int, str]]" = []
    by_path: "dict[str, list[PendingLink]]" = {}
    for link in pending_release_lines(root):
        by_path.setdefault(link.path, []).append(link)
    gone = {(l.path, l.lineno) for l in released}
    for path, links in by_path.items():
        if path == "active.md":
            continue
        remaining = set()
        for l in links:
            if (l.path, l.lineno) in gone:
                continue
            p = parse_pending_value(l.value, published)
            remaining.add(p[0] if isinstance(p, tuple) else l.value.split("@", 1)[0])
        if not any((l.path, l.lineno) in gone for l in links):
            continue
        for i, line in enumerate(
            (root / path).read_text(errors="replace").splitlines(), 1
        ):
            m = FIELD_RE.match(line)
            if m and m.group(1).strip() == "release-gate":
                lib = m.group(2).strip().strip("`")
                if lib not in remaining:
                    gates.append((path, i, lib))
    return ReleasePlan(version, released, gates, labels, unknown)


def apply_release_plan(root: Path, plan: ReleasePlan) -> "list[str]":
    """Delete the planned lines in place; returns the files touched."""
    drop: "dict[str, set[int]]" = {}
    for l in plan.released:
        drop.setdefault(l.path, set()).add(l.lineno)
    for path, lineno, _ in plan.gates:
        drop.setdefault(path, set()).add(lineno)
    for path, numbers in drop.items():
        f = root / path
        text = f.read_text()
        lines = text.split("\n")
        kept = [ln for i, ln in enumerate(lines, 1) if i not in numbers]
        f.write_text("\n".join(kept))
    return sorted(drop)


def release_plan_warnings(plan: ReleasePlan) -> "list[Finding]":
    """The plan as `check --network` warnings: lines a release already cleared."""
    return [
        Finding(
            f"{l.path}:{l.lineno}: `pending-release: {l.value}` is contained in "
            f"release {plan.version} — run `lifecycle.py clear-released --version "
            f"{plan.version} --apply`",
            (l.path,),
        )
        for l in plan.released
    ]


def _regenerate_dashboard(root: Path) -> bool:
    """Run the Brain's dashboard generator against THIS Mind checkout."""
    import os
    import shutil
    import subprocess

    candidates = []
    if os.environ.get("PYAUTO_BRAIN"):
        candidates.append(Path(os.environ["PYAUTO_BRAIN"]) / "bin" / "pyauto-brain")
    candidates.append(root.parent / "PyAutoBrain" / "bin" / "pyauto-brain")
    exe = next((str(c) for c in candidates if c.is_file()), None) or shutil.which(
        "pyauto-brain"
    )
    if not exe:
        return False
    env = dict(os.environ, PYAUTO_MIND=str(root))
    r = subprocess.run([exe, "intake", "--apply", "dashboard"], env=env, cwd=str(root))
    return r.returncode == 0


def cmd_clear_released(args) -> int:
    """The /review_release step-6 sweep as one verb (dry run by default)."""
    root = ROOT
    try:
        version = resolve_release_version(args.version)
    except RuntimeError as e:
        print(f"clear-released: {e}", file=sys.stderr)
        return 2
    plan = plan_clear_released(root, version)
    print(f"clear-released: release {version}")
    print(f"  Mind lines contained in the release: {len(plan.released)}")
    for l in plan.released:
        print(f"    - {l.path}:{l.lineno}  {l.value}")
    print(f"  spent release-gate lines: {len(plan.gates)}")
    for path, lineno, lib in plan.gates:
        print(f"    - {path}:{lineno}  release-gate: {lib}")
    for url in plan.unknown:
        print(f"  ? GitHub could not say whether {url} is released — left in place")
    # REST, not `gh pr edit`: the GraphQL path queries `login`, which needs
    # read:org — a scope the release workflow's PAT lacks (0/28 dropped on
    # 2026.10.16.1).
    cmds = [
        [
            "gh",
            "api",
            "-X",
            "DELETE",
            f"repos/{o}/{r}/issues/{n}/labels/pending-release",
        ]
        for o, r, n in plan.labels
    ]
    print(f"  labels to drop: {len(cmds)}")
    if args.apply:
        touched = apply_release_plan(root, plan)
        print(f"  wrote {len(touched)} file(s)")
        if touched and not args.no_dashboard:
            if _regenerate_dashboard(root):
                print("  dashboard regenerated")
            else:
                print(
                    "  ! dashboard NOT regenerated — run "
                    "`pyauto-brain intake --apply dashboard`"
                )
    if args.remove_labels:
        failed = 0
        for c in cmds:
            code, out, err = _gh(c[1:])
            # 404 = the label is already gone, so a rerun stays green
            if code != 0 and "HTTP 404" not in out + err:
                failed += 1
                print(f"  ! {' '.join(c)}: {err.strip()}")
        print(f"  labels dropped: {len(cmds) - failed}/{len(cmds)}")
        if failed:
            return 1
    else:
        for c in cmds:
            print("    " + " ".join(c))
    if not args.apply:
        print(
            "  (dry run — pass --apply to delete the Mind lines, "
            "--remove-labels to drop the GitHub labels)"
        )
    return 0


# --------------------------------------------------------------------------- #
# the batch records
#
# `batches/<date>-<slot>.md` is the ledger of one unattended shift — the same
# genre as `complete/`, and the evidence base the review-minute budget is
# calibrated from (`batches/AGENTS.md`). Nothing checked it. The 2026-08-31-pm
# record cites a member prompt at a path that had already been deleted, and its
# `review-minutes-actual:` reads `(not given)` — "the only calibration there
# is", missing, in the only real dev slot ever run.
#
# Only the member GRAMMAR is checked here: `  - <slug>: <path> — <tier> —
# <minutes> — <outcome>`, and only where the path field looks like a prompt
# path at all. A member with a sentence where the path goes (a hand submission,
# a science wave) is not this grammar and is not drift — the batch conductor
# reports those as notes and so does this.
# --------------------------------------------------------------------------- #
BATCH_MEMBER_RE = re.compile(r"^  - (?P<slug>[^:]+): (?P<rest>.+)$")

#: A member path worth resolving: a real prompt path, not a sentence.
BATCH_PATH_RE = re.compile(r"^[\w./-]+\.md$")

#: A record is CLOSED once its review has landed — `review:` names the file,
#: `reviewed-at:` says when they sat down. Either is enough.
BATCH_CLOSED_KEYS = ("review", "reviewed-at")


def batch_records(root: Path) -> "list[Path]":
    """The dispatch records themselves — not the packets or the reviews, which
    live in their own folders and have their own shapes."""
    batches = root / "batches"
    if not batches.is_dir():
        return []
    return sorted(f for f in batches.glob("*.md") if f.name != "AGENTS.md")


def batch_members(path: Path) -> "list[tuple[str, str]]":
    """[(slug, prompt path)] for the member lines that carry a prompt path."""
    out: "list[tuple[str, str]]" = []
    inside = False
    for line in path.read_text(errors="replace").splitlines():
        if FIELD_RE.match(line):
            inside = line.strip().startswith("- members:")
            continue
        if not inside:
            continue
        m = BATCH_MEMBER_RE.match(line)
        if not m:
            continue
        fields = [f.strip() for f in m.group("rest").split(" — ", 3)]
        if len(fields) != 4 or not BATCH_PATH_RE.match(fields[0]):
            continue
        out.append((m.group("slug").strip(), fields[0]))
    return out


def _prompt_ever_existed(root: Path, rel: str) -> bool:
    """Has this path ever been in the repo?

    A member prompt is written under `draft/`, issued into `active/` and then
    ABSORBED into its completion record, which is filed under the task's name —
    so eight of the nine 2026-08-31-pm members name a path that resolves
    nowhere on disk and is not drift. Git is the only thing that can tell that
    apart from a path nobody ever wrote. Where there is no git (a bare template
    checkout, a tarball) this answers False and the disk is the whole test."""
    return bool(_git(root, ["log", "--oneline", "-1", "--", rel]))


def unresolved_batch_members(root: Path) -> "list[tuple[Path, str, str]]":
    """(record, slug, path) for members whose prompt is in no state folder.

    Not yet drift: a prompt absorbed into its completion record is gone from
    every folder and is nobody's mistake. `batch_member_problems` decides."""
    out: "list[tuple[Path, str, str]]" = []
    for record in batch_records(root):
        for slug, rel in batch_members(record):
            if (root / rel).exists():
                continue
            name = Path(rel).name
            if (root / "active" / name).exists():
                continue
            if next(iter(sorted((root / "complete").glob(f"**/{name}"))), None):
                continue
            out.append((record, slug, rel))
    return out


def batch_member_problems(root: Path) -> "list[str]":
    """Batch members whose prompt path resolves nowhere and never did.

    Silent in a SHALLOW clone, which cannot answer the question: CI checks out
    at depth 1 and `git log -- <path>` there reports nothing for every prompt
    written before the boundary — all seven absorbed 2026-08-31-pm members read
    as fabricated. `batch_member_notes` says so once instead of failing seven
    times on a measurement the checkout cannot make."""
    return [f.msg for f in batch_member_findings(root)]


def batch_member_findings(root: Path) -> "list[Finding]":
    """The same drift, attributed to the batch record and the cited prompt."""
    if _shallow_boundary(root) is not None:
        return []
    return [
        Finding(
            f"{record.relative_to(root)}: member `{slug}` cites `{rel}`, which is "
            f"in no state folder and has never been in this repo — the member's "
            f"question and witness cannot be read",
            (_rel(root, record), rel),
        )
        for record, slug, rel in unresolved_batch_members(root)
        if not _prompt_ever_existed(root, rel)
    ]


def batch_member_notes(root: Path) -> "list[str]":
    """The one line a shallow checkout can honestly say about the above."""
    return [f.msg for f in batch_member_notes_findings(root)]


def batch_member_notes_findings(root: Path) -> "list[Finding]":
    """A fact about the CHECKOUT, not about any path — so it carries none, and
    `--paths` keeps it in scope wherever it is run."""
    if _shallow_boundary(root) is None:
        return []
    rows = unresolved_batch_members(root)
    if not rows:
        return []
    return [
        Finding(
            f"{len(rows)} batch member prompt(s) resolve in no state folder and "
            f"could not be checked against history — this is a shallow clone "
            f"(checkout with fetch-depth: 0 to verify them)"
        )
    ]


def batch_record_warnings(root: Path) -> "list[str]":
    """Closed batch records with no measured review cost.

    A warning, not drift: the number is the human's to write after the fact,
    and a record is not wrong for being written before they did. But
    `batches/AGENTS.md` calls `review-minutes-actual:` "the only calibration
    there is" — without it the review-minute budget every batch is planned
    against never improves."""
    return [f.msg for f in batch_record_warning_findings(root)]


def batch_record_warning_findings(root: Path) -> "list[Finding]":
    """The same warnings, attributed to the batch record they are about."""
    warnings: "list[Finding]" = []
    for record in batch_records(root):
        fields = _record_fields(record)
        if not any(fields.get(k) for k in BATCH_CLOSED_KEYS):
            continue
        actual = [
            v
            for v in fields.get("review-minutes-actual", [])
            if v and v != "(not given)"
        ]
        if actual:
            continue
        warnings.append(
            Finding(
                f"{record.relative_to(root)}: the review has landed but "
                f"`review-minutes-actual:` is empty — the only calibration the "
                f"review-minute budget has (batches/AGENTS.md)",
                (_rel(root, record),),
            )
        )
    return warnings


# --------------------------------------------------------------------------- #
# intervention rulings (physiology-life p7a, PyAutoBrain#847)
#
# At review the human rules each row of the digest's `### Interventions` table
# (right, wrong, or `asked`: should have asked) in the record's header:
#
#   - intervention-rulings:
#     - 1: right
#     - 2: asked — should have paused first
#   - attention-regrant: 2026-12-12 — <the human's words>
#
# A `wrong` ruling holds Autonomic to report-only until a later re-grant;
# PyAutoBrain enforces that in `batch brief --check`. This is a small TWIN of
# PyAutoBrain `agents/physiology/_rulings.py` (Mind cannot import Brain): the
# table, rulings and re-grant parse. Change both together.
# --------------------------------------------------------------------------- #
INTERVENTION_RULINGS = ("right", "wrong", "asked")
INTERVENTIONS_HEADING = "### Interventions"
_RULINGS_TOP_RE = re.compile(r"^- ([a-z][a-z0-9-]*):\s*(.*)$")
_RULINGS_CHILD_RE = re.compile(r"^[ \t]+- (\S+?):\s*(.*)$")
_RULING_VALUE_RE = re.compile(r"^([a-z]+)(?:\s+[—–-]\s+(.*))?$")
_REGRANT_VALUE_RE = re.compile(r"^(\d{4}-\d{2}-\d{2})\s+[—–-]\s+\S")
_RULING_COMMENT_RE = re.compile(r"\s+#\s.*$")


def _record_header(text: str) -> "list[str]":
    """The record's own lines, before its first `## ` heading: rulings are
    never read from the digest, which quotes workers' text."""
    out = []
    for line in text.splitlines():
        if line.startswith("## "):
            break
        out.append(line)
    return out


def intervention_rows(text: str) -> "list[str]":
    """The `row` keys of the record's digest Interventions table (the
    optional `process` column is read by the header like any other)."""
    lines = text.splitlines()
    try:
        at = next(i for i, ln in enumerate(lines) if ln.rstrip() == "## Digest")
        at = next(i for i in range(at + 1, len(lines))
                  if lines[i].rstrip() == INTERVENTIONS_HEADING)
    except StopIteration:
        return []
    columns, rows = None, []
    for ln in lines[at + 1:]:
        if ln.startswith("#"):
            break
        s = ln.strip()
        if not s.startswith("|"):
            continue
        cells = [c.strip() for c in re.split(r"(?<!\\)\|", s.strip("|"))]
        if columns is None:
            columns = cells
        elif not all(re.fullmatch(r":?-+:?", c) for c in cells if c):
            rows.append(dict(zip(columns, cells)).get("row", ""))
    return rows


def intervention_rulings(text: str) -> "tuple[dict[str, str], list[str]]":
    """({row: ruling}, errors) from the header's `intervention-rulings:`
    block(s), and errors for malformed `attention-regrant:` lines."""
    out: "dict[str, str]" = {}
    errors: "list[str]" = []
    inside = False
    for line in _record_header(text):
        top = _RULINGS_TOP_RE.match(line)
        if top:
            inside = top.group(1) == "intervention-rulings"
            if top.group(1) == "attention-regrant":
                raw = top.group(2).strip()
                m = _REGRANT_VALUE_RE.match(raw)
                try:
                    ok = bool(m) and bool(_dt.date.fromisoformat(m.group(1)))
                except ValueError:
                    ok = False
                if not ok:
                    errors.append(f"`attention-regrant: {raw}` is not "
                                  "`YYYY-MM-DD — <the human's words>`")
            continue
        if not inside or not line.strip():
            continue
        child = _RULINGS_CHILD_RE.match(line)
        if not child:
            inside = False
            continue
        key = child.group(1)
        raw = _RULING_COMMENT_RE.sub("", child.group(2)).strip()
        m = _RULING_VALUE_RE.match(raw)
        if not m or m.group(1) not in INTERVENTION_RULINGS:
            errors.append(f"intervention ruling for row {key} is `{raw}` — one of "
                          + ", ".join(INTERVENTION_RULINGS))
        elif key in out:
            errors.append(f"intervention row {key} is ruled twice")
        else:
            out[key] = m.group(1)
    return out, errors


def batch_ruling_findings(root: Path) -> "list[Finding]":
    """Drift: a ruling that is not right, wrong or asked, a ruling for a row
    the record's Interventions table does not have, or a malformed re-grant."""
    out: "list[Finding]" = []
    for record in batch_records(root):
        text = record.read_text(errors="replace")
        ruled, errors = intervention_rulings(text)
        rows = set(intervention_rows(text))
        errors += [f"intervention ruling for row {k}, which is not in the record's "
                   "Interventions table" for k in ruled if k not in rows]
        out += [Finding(f"{record.relative_to(root)}: {e}", (_rel(root, record),))
                for e in errors]
    return out


def batch_ruling_warning_findings(root: Path) -> "list[Finding]":
    """A warning: a closed record whose Interventions rows are not each ruled.
    An unruled row is `unjudged` in the window phase 7 is ruled on."""
    out: "list[Finding]" = []
    for record in batch_records(root):
        fields = _record_fields(record)
        if not any(fields.get(k) for k in BATCH_CLOSED_KEYS):
            continue
        text = record.read_text(errors="replace")
        ruled, _errors = intervention_rulings(text)
        unruled = [r for r in intervention_rows(text) if r not in ruled]
        if unruled:
            out.append(Finding(
                f"{record.relative_to(root)}: the review has landed but "
                f"{len(unruled)} intervention row(s) are unruled "
                f"({', '.join(unruled)}) — rule each right, wrong or asked "
                "(batches/AGENTS.md)",
                (_rel(root, record),),
            ))
    return out


def draft_issue_refs(root: Path) -> "list[tuple[str, str]]":
    """(draft_path, issue_url) for draft prompts citing a GitHub issue.

    Only a handful do — drafts are pre-issue by definition — but `draft/` is
    backlog no check grades, and it carries shipped work too (the 2026-08-08
    sweep found `minimum_library_version_adoption` fully delivered across all
    seven repos while still sitting in draft/)."""
    draft = root / "draft"
    if not draft.is_dir():
        return []
    refs = []
    for f in sorted(draft.rglob("*.md")):
        m = ISSUE_URL_RE.search(f.read_text(errors="replace"))
        if m:
            refs.append((str(f.relative_to(root)), m.group(0)))
    return refs


def draft_issue_notes(root: Path, fetch=None) -> "list[str]":
    """ADVISORY notes on drafts whose cited issue is closed.

    Deliberately weaker than `issue_problems`, and deliberately not drift. A
    registry entry's `issue:` is its OWN tracking issue, so closed means done. A
    draft usually cites an issue as CONTEXT — "Once #480 is fixed…", "Follow-up
    to #57" — so closed can mean the draft is newly UNBLOCKED rather than
    finished. Both readings are worth a human look; neither is a gate.

    For the drafts that DO state which reading applies, see `draft_gate_notes`:
    an explicit `Closes-when:` / `Blocked-by:` header removes exactly this
    ambiguity, and those drafts are reported there instead of here."""
    gated = {path for path, _, _ in draft_gate_refs(root)}
    refs = [(p, u) for p, u in draft_issue_refs(root) if p not in gated]
    if not refs:
        return []
    fetch = fetch or _gh_issue_states
    states = fetch([url for _, url in refs])
    return [
        f"{path}: cited issue is closed — shipped, or newly unblocked? {url}"
        for path, url in refs
        if states.get(url) == "closed"
    ]


# --------------------------------------------------------------------------- #
# draft gates
#
# The 2026-08-09 draft/ sweep found five prompts whose stated gate had since
# closed, and the two readings are OPPOSITE: `test_mode_representative_outputs`
# said "EPIC CLOSES when #70 ships its recipe leg" (gate closed => the prompt is
# DONE), while `unpark_imaging_scaling_relation_slam` said "BLOCKED until
# PyAutoArray PR#431 merges" (gate closed => the prompt is READY TO START).
# Prose cannot be graded, so `--drafts` had to lump both into one "shipped, or
# newly unblocked?" note. These keys let a prompt say which it means.
# --------------------------------------------------------------------------- #
GATE_FIELDS = ("closes-when", "blocked-by")
#: `Repo#123` shorthand as well as full URLs — prompts overwhelmingly write the
#: former, and a URL-only extractor found 2 refs across the backlog where the
#: shorthand form found 8 (2026-08-09 measurement).
GATE_REF_RE = re.compile(
    r"https://github\.com/([\w.-]+)/([\w.-]+)/(?:issues|pull)/(\d+)"
    r"|(?<![\w/])([A-Za-z_][\w.]*)#(\d+)\b"
)
_GATE_KEY_RE = re.compile(r"^\s*(closes-when|blocked-by)\s*:\s*(.+?)\s*$", re.I)
DEFAULT_GATE_OWNER = "PyAutoLabs"


def _gate_url(match: "re.Match") -> "str | None":
    """Normalise either GATE_REF_RE alternative to a canonical issues URL.

    `Repo#123` cannot say whether 123 is an issue or a PR, and the GitHub API
    resolves an issues URL for both (a PR *is* an issue), so the issues form is
    the safe canonical shape."""
    owner, repo, num, short_repo, short_num = match.groups()
    if owner:
        return f"https://github.com/{owner}/{repo}/issues/{num}"
    if short_repo:
        return (
            f"https://github.com/{DEFAULT_GATE_OWNER}/{short_repo}/issues/{short_num}"
        )
    return None


def draft_gate_refs(root: Path) -> "list[tuple[str, str, str]]":
    """(draft_path, gate_kind, url) for drafts carrying a gate header key.

    `gate_kind` is `closes-when` or `blocked-by` — the two opposite readings.
    A key may list several refs; each becomes its own entry, because a prompt
    blocked on three PRs is only unblocked when the last one lands."""
    draft = root / "draft"
    if not draft.is_dir():
        return []
    refs = []
    for f in sorted(draft.rglob("*.md")):
        rel = str(f.relative_to(root))
        in_fence = False
        for line in f.read_text(errors="replace").splitlines():
            # Fenced blocks are documentation, not declarations. Prompts that
            # *describe* these keys (this feature's own prompt does, in a
            # ```markdown example) must not be read as declaring them.
            if line.lstrip().startswith("```"):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            m = _GATE_KEY_RE.match(line)
            if not m:
                continue
            kind = m.group(1).lower()
            for ref in GATE_REF_RE.finditer(m.group(2)):
                url = _gate_url(ref)
                if url:
                    refs.append((rel, kind, url))
    return refs


def draft_gate_notes(root: Path, fetch=None) -> "dict[str, list[str]]":
    """Drafts whose declared gate has closed, split by what that MEANS.

    Returns `{"shipped": [...], "unblocked": [...], "partial": [...],
    "unreadable": [...]}`. Unlike `draft_issue_notes` these are unambiguous —
    the prompt author said which reading applies — so each line states the
    action rather than asking a question.

    Aggregated PER PROMPT, not per reference: a prompt blocked on three PRs is
    unblocked only when the last one lands, so reporting each ref separately
    would claim "ready to start" three times while it is still blocked. A
    partially-satisfied `Blocked-by:` is reported in its own weaker band, which
    is the real state of `ep_analytic_updates` (its WP1 gate merged; the WP3/WP4
    gates are open).

    Still advisory, and deliberately so: a satisfied `Closes-when:` is strong
    evidence the work is done, but retiring a prompt writes to `complete/` and
    stays a human act (the same contract `intake reconcile` keeps)."""
    refs = draft_gate_refs(root)
    out = {"shipped": [], "unblocked": [], "partial": [], "unreadable": []}
    if not refs:
        return out
    fetch = fetch or _gh_issue_states
    states = fetch(sorted({url for _, _, url in refs}))

    grouped: "dict[tuple[str, str], list[str]]" = {}
    for path, kind, url in refs:
        grouped.setdefault((path, kind), []).append(url)

    for (path, kind), urls in sorted(grouped.items()):
        got = [(u, states.get(u, "unknown")) for u in urls]
        bad = [f"{u} ({s})" for u, s in got if s not in ("open", "closed")]
        if bad:
            out["unreadable"].append(
                f"{path}: could not read {len(bad)} declared gate(s): " + ", ".join(bad)
            )
            continue
        closed = [u for u, s in got if s == "closed"]
        if not closed:
            continue
        joined = ", ".join(closed)
        if len(closed) < len(got):
            still = ", ".join(u for u, s in got if s == "open")
            out["partial"].append(
                f"{path}: {len(closed)} of {len(got)} `{kind}:` gates closed — "
                f"partly ready; still open: {still}"
            )
        elif kind == "closes-when":
            out["shipped"].append(
                f"{path}: every `Closes-when:` gate is CLOSED — the prompt's own "
                f"exit condition is met, so this is very likely shipped: {joined}"
            )
        else:
            out["unblocked"].append(
                f"{path}: every `Blocked-by:` gate is CLOSED — ready to start, "
                f"not blocked: {joined}"
            )
    return out


def cmd_issues(args) -> int:
    """Cross-check every registry entry's tracking issue AND every
    `status: pr-open` PR against GitHub."""
    try:
        problems = issue_problems(ROOT) + pr_problems(ROOT)
    except GhUnavailable:
        print(
            "lifecycle issues: cannot run — the `gh` CLI is not installed.\n"
            "  This leg needs GitHub; it is deliberately separate from `check`,\n"
            "  which stays hermetic for CI. Install gh, or run this from a\n"
            "  session that has it.",
            file=sys.stderr,
        )
        return 2
    n_refs = len(registry_issue_refs(ROOT)) + len(registry_pr_refs(ROOT))
    if (
        problems
        and n_refs
        and all("could not read" in p for p in problems)
        and len(problems) == n_refs
    ):
        print(
            "lifecycle issues: cannot run — GitHub is unreachable from here\n"
            "  (every state read failed). Run from a session with GitHub\n"
            "  access, or set GITHUB_TOKEN for the HTTPS fallback.",
            file=sys.stderr,
        )
        for line in problems[:3]:
            print(f"    e.g. {line}", file=sys.stderr)
        return 2
    notes = []
    gates = {"shipped": [], "unblocked": [], "partial": [], "unreadable": []}
    if getattr(args, "drafts", False):
        try:
            gates = draft_gate_notes(ROOT)
            notes = draft_issue_notes(ROOT)
        except GhUnavailable:
            pass  # unreachable: issue_problems above would already have raised

    if problems:
        print("lifecycle issues: DRIFT")
        for line in problems:
            print(f"  - {line}")
    else:
        print(
            f"lifecycle issues: OK ({len(registry_issue_refs(ROOT))} tracking "
            f"issue(s) open, {len(registry_pr_refs(ROOT))} pr-open PR(s) open)"
        )

    # Declared gates first: the prompt author said which reading applies, so
    # these are actionable rather than a question. Still advisory — retiring a
    # prompt writes to complete/ and stays human.
    if gates["shipped"]:
        print(
            f"\nGATE MET — {len(gates['shipped'])} draft(s) whose `Closes-when:` "
            f"has closed (likely shipped; verify, then retire):"
        )
        for line in gates["shipped"]:
            print(f"  ! {line}")
    if gates["unblocked"]:
        print(
            f"\nUNBLOCKED — {len(gates['unblocked'])} draft(s) whose `Blocked-by:` "
            f"has closed (ready to start):"
        )
        for line in gates["unblocked"]:
            print(f"  > {line}")
    if gates["partial"]:
        print(
            f"\npartly unblocked — {len(gates['partial'])} draft(s) with some "
            f"gates closed:"
        )
        for line in gates["partial"]:
            print(f"  ~ {line}")
    if gates["unreadable"]:
        print(f"\nunreadable — {len(gates['unreadable'])} declared gate(s):")
        for line in gates["unreadable"]:
            print(f"  ? {line}")

    # Advisory only — never affects the exit code. A draft citing a closed issue
    # with no declared gate may be shipped OR newly unblocked; that is a
    # judgement, not drift. Drafts that DO declare a gate are reported above
    # instead, so this list is the genuinely-ambiguous remainder.
    if notes:
        print(f"\nadvisory — {len(notes)} undeclared draft(s) citing a closed issue:")
        for line in notes:
            print(f"  ? {line}")

    return 1 if problems else 0


def active_strays(root: Path) -> "list[Path]":
    """Files under active/ the lifecycle tooling cannot see.

    `check`, `orphans` and the dashboard all scan `active/*.md` — top level
    only. Anything else under active/ (a pre-migration `active/<target>/`
    subdirectory, a stray script) is therefore invisible to every guard, which
    is how five completed leftovers sat there for a month+ until the
    2026-08-19 sweep: three prompts whose completion records had existed since
    May/July, and two retired ground-truth scripts. A prompt belongs at
    `active/<name>.md`; anything else belongs in another state folder or in
    `complete/archive/`."""
    active_dir = root / "active"
    if not active_dir.is_dir():
        return []
    strays = []
    for f in sorted(active_dir.rglob("*")):
        if f.is_dir():
            continue
        if f.parent == active_dir and f.suffix == ".md":
            continue
        strays.append(f)
    return strays


def orphan_prompts(root: Path) -> "list[Path]":
    """active/*.md that no registry entry claims — the mirror of registry_problems().

    `check` validates registry -> prompt. This is prompt -> registry: a prompt
    sitting in active/ that nothing lists is work whose state nobody is
    tracking, which is how the M0-M3 release-validation chain shipped without a
    single entry being retired.

    A prompt counts as claimed either by a registry `prompt:` path that resolves
    to it, or by an entry whose slug matches its filename stem — many entries
    predate the `prompt:` convention and identify their file by name alone.
    """
    active_dir = root / "active"
    if not active_dir.is_dir():
        return []

    claimed: "set[Path]" = set()
    slugs: "set[str]" = set()
    for reg in REGISTRY_FILES:
        for slug, fields in registry_entries(root / reg):
            slugs.add(safe_name(slug))
            raw = fields.get("prompt")
            if not raw:
                continue
            resolved, _ = resolve_prompt(root, raw.split()[0])
            if resolved is not None:
                claimed.add(resolved.resolve())

    orphans = []
    for f in sorted(active_dir.glob("*.md")):
        if f.resolve() in claimed or safe_name(f.stem) in slugs:
            continue
        orphans.append(f)
    return orphans


def cmd_orphans(args) -> int:
    """Report active/ prompts no registry claims.

    This condition is now part of `check` (it became a gate on 2026-08-08, once
    the 8-prompt backlog the audit found was triaged to zero). The subcommand
    stays as the focused view — `check` reports orphans alongside everything
    else, this lists only them.
    """
    orphans = orphan_prompts(ROOT)
    if not orphans:
        print("lifecycle orphans: none")
        return 0
    print(f"lifecycle orphans: {len(orphans)} active/ prompt(s) no registry claims")
    for f in orphans:
        print(f"  - {f.relative_to(ROOT)}")
    return 1


# --------------------------------------------------------------------------- #
# epics — retire shipped entries out of epics.md
#
# epics.md is a live board: the dashboard renders every entry under "Epics"
# with a resume prompt. Nothing ever took an entry off it, so a programme that
# had shipped months ago still invited a session to continue it. An entry whose
# `status:` OPENS with SHIPPED or COMPLETE is done (a status that merely
# MENTIONS a shipped phase — "phase 2 SHIPPED; phase 3 open" — is not), and its
# text is preserved under complete/archive/epics/ rather than deleted.
# --------------------------------------------------------------------------- #
# Anchored, deliberately: the whole point is that a status naming one shipped
# phase mid-sentence does not retire a still-running epic.
DONE_STATUS_RE = re.compile(r"^(shipped|complete)", re.IGNORECASE)


def epic_blocks(path: Path) -> "tuple[list[str], list[tuple[str, list[str]]]]":
    """(header lines, [(slug, block lines)]) for epics.md, verbatim.

    A block runs from its `## <slug>` heading to the line before the next `##`
    (or EOF); everything before the first heading is the file's header."""
    if not path.exists():
        return [], []
    header: "list[str]" = []
    blocks: "list[tuple[str, list[str]]]" = []
    slug: "str | None" = None
    cur: "list[str]" = []
    for line in path.read_text(errors="replace").splitlines():
        m = H2_RE.match(line)
        if m:
            if slug is not None:
                blocks.append((slug, cur))
            slug, cur = _slugify_h2(m.group(1)), [line]
            continue
        (cur if slug is not None else header).append(line)
    if slug is not None:
        blocks.append((slug, cur))
    return header, blocks


def epic_fields(block: "list[str]") -> "dict[str, str]":
    """`- key: value` fields of one epic block; first occurrence of a key wins."""
    fields: "dict[str, str]" = {}
    for line in block[1:]:
        f = FIELD_RE.match(line)
        if f:
            fields.setdefault(f.group(1).strip(), f.group(2).strip())
    return fields


def epic_is_done(fields: "dict[str, str]") -> bool:
    """True when `status:` OPENS with SHIPPED or COMPLETE (prefix, not search)."""
    return bool(DONE_STATUS_RE.match(fields.get("status", "").strip()))


def _git_ok(root: Path, args: "list[str]") -> bool:
    """True when `git <args>` succeeds. `_git` cannot say: it returns [] both
    for a failure and for a command with no output (`git mv`)."""
    import subprocess

    try:
        out = subprocess.run(
            ["git", "-C", str(root), *args], capture_output=True, text=True, timeout=30
        )
    except (OSError, subprocess.SubprocessError):
        return False
    return out.returncode == 0


def _epic_archive_dest(
    root: Path, slug: str, fields: "dict[str, str]"
) -> "tuple[Path, Path | None]":
    """(archive file the entry text is appended to, ledger file to move | None).

    A ledger still under `draft/` or `active/` follows its epic into
    `complete/archive/epics/`; one already archived there is left alone and
    receives the text; anything else (a dated `complete/YYYY/MM/` record, a file
    in another repo) is not ours to move, so the text lands in `<slug>.md`."""
    archive_dir = root / "complete" / "archive" / "epics"
    raw = fields.get("ledger", "").strip()
    if raw and not raw.startswith(("http://", "https://")):
        rel = raw.split("#", 1)[0].strip()
        cand = root / rel
        try:
            inside = cand.resolve().relative_to(root.resolve())
        except ValueError:
            inside = None
        if inside is not None:
            if inside.parts[:1] in (("draft",), ("active",)) and cand.is_file():
                return archive_dir / cand.name, cand
            if str(inside.parent).replace("\\", "/") == "complete/archive/epics":
                return archive_dir / cand.name, None
    return archive_dir / f"{safe_name(slug)}.md", None


def _append_retired(dest: Path, title: str, block: "list[str]", day: str) -> None:
    """Append one epics.md entry verbatim under a dated retirement heading."""
    dest.parent.mkdir(parents=True, exist_ok=True)
    body = "\n".join(block).rstrip("\n")
    if dest.exists():
        existing = dest.read_text(errors="replace")
        if existing and not existing.endswith("\n"):
            existing += "\n"
    else:
        existing = f"# {title}\n"
    dest.write_text(f"{existing}\n## Retired from epics.md ({day})\n\n{body}\n")


def retire_epics(
    root: Path, apply: bool = False, day: "str | None" = None
) -> "list[dict]":
    """Report (or, with apply, perform) the retirement of every done entry."""
    import datetime

    if day is None:
        day = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    path = root / "epics.md"
    header, blocks = epic_blocks(path)
    done: "list[dict]" = []
    keep: "list[tuple[str, list[str]]]" = []
    for slug, block in blocks:
        fields = epic_fields(block)
        if not epic_is_done(fields):
            keep.append((slug, block))
            continue
        dest, move = _epic_archive_dest(root, slug, fields)
        done.append(
            {
                "slug": slug,
                "ledger": fields.get("ledger", "").strip() or "(no ledger)",
                "archive": str(dest.relative_to(root)),
                "title": fields.get("title", "").strip() or slug,
                "move": move,
                "block": block,
            }
        )
    if not apply or not done:
        return done

    for item in done:
        dest = root / item["archive"]
        move = item["move"]
        if move is not None:
            dest.parent.mkdir(parents=True, exist_ok=True)
            src_rel = str(move.relative_to(root))
            dst_rel = str(dest.relative_to(root))
            if not (
                _git_ok(root, ["ls-files", "--error-unmatch", "--", src_rel])
                and _git_ok(root, ["mv", src_rel, dst_rel])
            ):
                move.replace(dest)
        _append_retired(dest, item["title"], item["block"], day)

    out = list(header)
    for _, block in keep:
        out.extend(block)
    path.write_text("\n".join(out).rstrip("\n") + "\n")
    return done


def cmd_epics(args) -> int:
    done = retire_epics(ROOT, apply=args.retire)
    if not done:
        print("epics: nothing to retire")
        return 0
    for item in done:
        if args.retire:
            print(f"retired {item['slug']}: ledger -> {item['archive']}")
        else:
            print(f"{item['slug']} \u2014 {item['ledger']}")
    return 0


def _prune_ledger_section(path: Path, slug: str) -> bool:
    """Drop the `## <slug>` H2 section (heading through the line before the
    next H2, or EOF) from a ledger file. Returns True if a section was removed."""
    if not path.exists():
        return False
    want = safe_name(slug)
    lines = path.read_text(errors="replace").splitlines()
    out: "list[str]" = []
    i = 0
    removed = False
    while i < len(lines):
        m = H2_RE.match(lines[i])
        if m and safe_name(_slugify_h2(m.group(1))) == want:
            removed = True
            i += 1
            while i < len(lines) and not H2_RE.match(lines[i]):
                i += 1
            while out and not out[-1].strip():
                out.pop()
            if i < len(lines):
                out.append("")
            continue
        out.append(lines[i])
        i += 1
    if removed:
        path.write_text("\n".join(out).rstrip("\n") + "\n")
    return removed


def complete_bucket(date: "tuple[str, str] | None") -> Path:
    if date is None:
        return COMPLETE_DIR / "unknown"
    return COMPLETE_DIR / date[0] / date[1]


def _parse_date(arg: str) -> "tuple[str, str] | None":
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})", arg)
    return (m.group(1), m.group(2)) if m else None


def _record_bucket_for(name: str) -> "Path | None":
    """Bucket of an existing dated record whose slug matches <name>, if any."""
    want = safe_name(name)
    for _, slug, path in _all_records():
        if safe_name(slug) == want:
            return path.parent
    return None


# --------------------------------------------------------------------------- #
# move
# --------------------------------------------------------------------------- #
def cmd_move(args) -> int:
    name = args.name
    if name.endswith(".md"):
        name = name[:-3]
    src = ACTIVE_DIR / f"{name}.md"
    if not src.exists():
        print(f"lifecycle move: not found in active/: {src.name}", file=sys.stderr)
        return 1

    if args.date:
        date = _parse_date(args.date)
        if date is None:
            print(f"lifecycle move: bad --date {args.date!r}", file=sys.stderr)
            return 1
        bucket = complete_bucket(date)
    else:
        bucket = _record_bucket_for(name)
        if bucket is None:
            print(
                f"lifecycle move: no --date and no existing record for {name!r}; "
                f"pass --date",
                file=sys.stderr,
            )
            return 1

    dest = bucket / src.name
    print(f"active/{src.name} -> {dest.relative_to(ROOT)}")
    if not args.apply:
        print("(dry run; pass --apply)")
        return 0
    dest.parent.mkdir(parents=True, exist_ok=True)
    # Prefer git mv to preserve history; fall back to a plain rename.
    import subprocess

    r = subprocess.run(
        ["git", "-C", str(ROOT), "mv", str(src), str(dest)],
        capture_output=True,
        text=True,
    )
    if r.returncode != 0:
        src.rename(dest)
    return 0


# --------------------------------------------------------------------------- #
# record  (single-entry: the go-forward ship_* hook)
# --------------------------------------------------------------------------- #
def cmd_record(args) -> int:
    """Write ONE dated record from the rich completion body the ship skill
    drafted (--from-file), folding + removing the active/ prompt. The record is
    the sole completion ledger — regenerate complete/index.md afterwards."""
    src = Path(args.from_file)
    if not src.is_file():
        print(f"lifecycle record: --from-file not found: {src}", file=sys.stderr)
        return 1
    date = _parse_date(args.date)
    if date is None:
        print(f"lifecycle record: bad --date {args.date!r}", file=sys.stderr)
        return 1

    dest = complete_bucket(date) / f"{safe_name(args.slug)}.md"
    # A completion record is the one file here that is not regenerable: never
    # replace one from a --from-file body. The slug is the identity, not the
    # bucket — a record filed under another month means the task is closed
    # out (the same check `close` makes first).
    want = safe_name(args.slug)
    existing = [p for _, s, p in _all_records() if safe_name(s) == want]
    if existing or dest.exists():
        where = existing[0] if existing else dest
        print(
            f"lifecycle record: a record for {want!r} already exists "
            f"({_rel(ROOT, where)}) — refusing to overwrite a completion "
            f"record; edit it by hand, or pass the right slug",
            file=sys.stderr,
        )
        return 1
    body = src.read_text(errors="replace").rstrip() + "\n"
    # fold the original prompt. `close` hands the resolved file over as
    # `prompt_path`; the CLI resolves it the way `close` does — active/, a
    # registry `prompt:`, and draft/ — because a task may ship straight off a
    # draft. The old active/-only lookup missed a draft prompt in silence, and
    # the record lost the prompt's `Source-key:` header and `maint-key` mark,
    # so Brain's Homeostasis board never read the task as done (PyAutoMind#615).
    prompt = getattr(args, "prompt_path", None)
    if prompt is None:
        prompt, _how = close_prompt(ROOT, args.slug, args.prompt)
        if prompt is None and args.prompt:
            print(
                f"lifecycle record: --prompt {args.prompt!r} found nothing in "
                f"active/ or draft/ — refusing to write a record without its "
                f"prompt (drop --prompt to record without one)",
                file=sys.stderr,
            )
            return 1
    # The registry rows pointing at the folded prompt go with it: resolving
    # draft/ and registry `prompt:` paths means a planned.md / parked.md row
    # may name the file this removes, and `check` reports a dangling `prompt:`
    # as drift. `close` prunes these itself (it prints each), so only the CLI
    # path does it here; read them now, while the prompt still resolves.
    from_close = getattr(args, "prompt_path", None) is not None
    registries = (
        close_registries(ROOT, args.slug, prompt)
        if prompt is not None and not from_close else []
    )
    if prompt is not None:
        body += "\n## Original prompt\n\n" + prompt.read_text(errors="replace")

    print(
        f"record: {dest.relative_to(ROOT)}"
        + (f"  (+folds {_rel(ROOT, prompt)})" if prompt else "")
    )
    slug_in_active_md = safe_name(args.slug) in {
        safe_name(s) for s in ledger_slugs(ACTIVE_MD)
    }
    if slug_in_active_md:
        print(f"active.md: will remove section for {safe_name(args.slug)!r}")
    for reg, heading in registries:
        if reg == "active.md" and safe_name(heading) == want:
            continue
        print(f"{reg}: will remove section {safe_name(heading)!r} (points at the folded prompt)")
    if not args.apply:
        print("(dry run; pass --apply)")
        return 0
    import subprocess

    # `close` passes stage=False: it leaves the index alone and the caller
    # stages what it changed (plain filesystem ops, nothing git-visible).
    stage = getattr(args, "stage", True)

    def _stage(path: Path) -> None:
        if stage:
            subprocess.run(
                ["git", "-C", str(ROOT), "add", str(path)],
                capture_output=True,
                text=True,
            )

    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(body)
    _stage(dest)
    if prompt is not None:
        removed = False
        if stage:
            r = subprocess.run(
                ["git", "-C", str(ROOT), "rm", "-q", str(prompt)],
                capture_output=True,
                text=True,
            )
            removed = r.returncode == 0
        if not removed:
            prompt.unlink(missing_ok=True)

    # Freshen complete/index.md in the same step so a shipped record never
    # leaves it stale — the Lifecycle Drift guard runs `index --check` on every
    # push to main touching complete/**, and the separate `index --apply` step
    # was easy to forget (failing runs + maintainer emails). Same effect as
    # cmd_index --apply, folded in so the two can't drift apart.
    INDEX_MD.write_text(_render_index(_existing_curated()))
    _stage(INDEX_MD)
    print(
        f"index: refreshed {INDEX_MD.relative_to(ROOT)} ({len(_all_records())} records)"
    )

    # Prune the task's `## <slug>` section from the active.md registry in the
    # same step — `check` fails ("finished but still active") on every later
    # push to main while a shipped slug lingers there, and the manual registry
    # edit in the ship skills was easy to forget (2026-07-30 email storm).
    if _prune_ledger_section(ACTIVE_MD, args.slug):
        _stage(ACTIVE_MD)
        print(f"active.md: removed shipped section {safe_name(args.slug)!r}")
    for reg, heading in registries:
        if _prune_ledger_section(ROOT / reg, heading):
            _stage(ROOT / reg)
            print(f"{reg}: removed section {safe_name(heading)!r}")
    return 0


# --------------------------------------------------------------------------- #
# index  (token-light navigation over the complete/ archive)
# --------------------------------------------------------------------------- #
INDEX_MD = COMPLETE_DIR / "index.md"
CURATED_START = "<!-- CURATED:START -->"
CURATED_END = "<!-- CURATED:END -->"
GEN_START = "<!-- GENERATED:START — edit records, not this block; regenerate with `lifecycle.py index --apply` -->"
GEN_END = "<!-- GENERATED:END -->"


def _record_hook(path: Path) -> str:
    """One-line hook for a record: the H2 parenthetical, else the summary snippet."""
    try:
        text = path.read_text(errors="replace")
    except OSError:
        return ""
    first = text.splitlines()[0] if text else ""
    m = re.search(r"\((.*)\)\s*$", first)
    hook = m.group(1).strip() if m else ""
    # a bare date / trivial paren is no hook — fall back to the summary line
    if not hook or re.fullmatch(r"[\d\-/ ]+|MERGED|complete|done", hook, re.I):
        sm = re.search(r"^-\s*summary:\s*(.+)$", text, re.MULTILINE)
        if sm:
            hook = sm.group(1)
    hook = re.sub(r"\s+", " ", hook).strip(" |")
    return (hook[:110] + "…") if len(hook) > 111 else hook


def _all_records() -> "list[tuple[str, str, Path]]":
    """(bucket, slug, path) for every complete/ record, newest bucket first."""
    if not COMPLETE_DIR.exists():
        return []
    recs = []
    for f in COMPLETE_DIR.rglob("*.md"):
        if f.name in ("index.md", "AGENTS.md") or ARCHIVE_DIR in f.parents:
            continue
        bucket = "/".join(f.relative_to(COMPLETE_DIR).parts[:-1]) or "unknown"
        recs.append((bucket, f.stem, f))

    def _key(r):
        b = r[0]
        if b == "unknown":
            return (1, 0, 0, r[1])  # unknown bucket sorts last
        parts = b.split("/")
        y = int(parts[0])
        m = int(parts[1]) if len(parts) > 1 else 0
        return (0, -y, -m, r[1])  # dated: reverse-chronological, then slug

    recs.sort(key=_key)
    return recs


def _render_index(curated: str) -> str:
    recs = _all_records()
    from collections import OrderedDict

    by_bucket: "OrderedDict[str, list]" = OrderedDict()
    for bucket, slug, path in recs:
        by_bucket.setdefault(bucket, []).append((slug, path))
    lines = [
        "# complete/ — finished-work archive index",
        "",
        "Token-light navigation over the finished-work records (schema:",
        "[`AGENTS.md`](AGENTS.md)). **Generated** from the records by",
        "`scripts/lifecycle.py index` — read this, follow one or two links, and",
        "only then grep a dated bucket. Curators: edit the band between the CURATED",
        "markers; everything below GENERATED is rebuilt.",
        "",
        f"{len(recs)} records across {len(by_bucket)} buckets.",
        "",
        CURATED_START,
        curated.strip()
        or "## Highlights\n\n_(curate hard-won records here — survives regeneration.)_",
        CURATED_END,
        "",
        GEN_START,
        "",
    ]
    for bucket, items in by_bucket.items():
        lines.append(f"## {bucket}")
        lines.append("")
        for slug, path in sorted(items):
            hook = _record_hook(path)
            rel = path.relative_to(COMPLETE_DIR).as_posix()
            lines.append(f"- [{slug}]({rel})" + (f" — {hook}" if hook else ""))
        lines.append("")
    lines.append(GEN_END)
    return "\n".join(lines).rstrip() + "\n"


def _existing_curated() -> str:
    if not INDEX_MD.exists():
        return ""
    text = INDEX_MD.read_text(errors="replace")
    if CURATED_START in text and CURATED_END in text:
        return text.split(CURATED_START, 1)[1].split(CURATED_END, 1)[0].strip()
    return ""


def cmd_index(args) -> int:
    rendered = _render_index(_existing_curated())
    if args.check:
        current = INDEX_MD.read_text(errors="replace") if INDEX_MD.exists() else ""
        if current != rendered:
            print(
                "lifecycle index: DRIFT — complete/index.md is stale; "
                "run `lifecycle.py index --apply`",
                file=sys.stderr,
            )
            return 1
        print("lifecycle index: OK")
        return 0
    if args.apply:
        INDEX_MD.write_text(rendered)
        print(f"wrote {INDEX_MD.relative_to(ROOT)} ({len(_all_records())} records)")
    else:
        print(rendered)
    return 0


# --------------------------------------------------------------------------- #
# check
# --------------------------------------------------------------------------- #
def cmd_dates(args) -> int:
    """Report — and with --write, backfill — the dates on active/issued tasks."""
    root = ROOT
    if args.write:
        results = backfill_dates(root, apply=True)
        wrote = [r for r in results if r["date"]]
        for r in wrote:
            print(f"  + {r['what']}: {r['key']}: {r['date']}  ({r['source']})")
        unknown = [r for r in results if not r["date"]]
        for r in unknown:
            print(f"  ? {r['what']}: no date in git history or prose — date it by hand")
        print(f"dates: wrote {len(wrote)}, undatable {len(unknown)}")
        return 0

    missing = undated_entries(root)
    prompts = [
        (f, s)
        for f, s in state_prompts(root)
        if prompt_date(f.read_text(errors="replace"))[0] is None
    ]
    for e in missing:
        key = REGISTRY_DATE_KEY[e["registry"]]
        print(f"  - {e['registry']}: {e['slug']}: no `{key}:` date")
    for f, state in prompts:
        print(f"  - {f.relative_to(root)}: no `{PROMPT_DATE_KEY[state]}:` header")
    if not (missing or prompts):
        print("dates: OK — every registry entry and prompt is dated")
        return 0
    print(
        f"dates: {len(missing) + len(prompts)} undated "
        f"(run `lifecycle.py dates --write` to backfill from git history)"
    )
    return 1 if args.check else 0


# --------------------------------------------------------------------------- #
# queue.md — the human's ranked list (M2.3, PyAutoBrain AUTONOMY.md
# "M2 rulings — 2026-11-12")
# --------------------------------------------------------------------------- #
#: A live entry's heading, `## <n>. <label>`. Any other heading ends an entry:
#: the `## Retired` footer's `### …` entries are history, not the list.
QUEUE_ENTRY_RE = re.compile(r"^##\s+\d+\.\s+(.+?)\s*$")
QUEUE_FIELD_RE = re.compile(r"^-\s+(kind|ref):\s*(.+?)\s*$")
QUEUE_KINDS = ("prompt", "retired")


def queue_entries(root: Path) -> "list[tuple[str, str, str]]":
    """(label, kind, ref) for each numbered entry of `queue.md`, in file order.

    Read exactly as PyAutoBrain's `_batch.read_queue` reads it: a fenced block
    is the schema's own example, and only fields under a numbered heading
    belong to an entry. An absent file is an empty list."""
    try:
        text = (root / "queue.md").read_text(encoding="utf-8", errors="replace")
    except OSError:
        return []
    out: "list[tuple[str, str, str]]" = []
    label, kind, ref, fenced = None, "", "", False
    for line in text.split("\n") + ["#"]:
        if line.lstrip().startswith("```"):
            fenced = not fenced
            continue
        if fenced:
            continue
        if line.startswith("#"):
            if label is not None:
                out.append((label, kind, ref))
            m = QUEUE_ENTRY_RE.match(line)
            label, kind, ref = (m.group(1) if m else None), "", ""
            continue
        m = QUEUE_FIELD_RE.match(line)
        if m and label is not None:
            value = m.group(2).split("#")[0].strip()
            if m.group(1) == "kind":
                kind = value
            else:
                ref = value
    return out


def _queue_ref_resolves(root: Path, ref: str) -> bool:
    """A live prompt: the `draft/` or `active/` file itself, or — because an
    entry keeps its place after its prompt is issued — `active/<name>`."""
    if not ref.startswith(("draft/", "active/")):
        return False
    if (root / ref).is_file():
        return True
    return (root / "active" / Path(ref).name).is_file()


def queue_findings(root: Path) -> "list[Finding]":
    """Every live `queue.md` entry must name a draft or active prompt.

    A dangling ref outranked nothing and said nothing: on 2026-11-12 the one
    live entry named a research prompt absorbed into its completion record ten
    weeks earlier, and no check had ever opened the file. An entry whose work
    has shipped moves to the `## Retired` footer with its `shipped-as:`."""
    out: "list[Finding]" = []
    seen: "dict[str, str]" = {}
    for label, kind, ref in queue_entries(root):
        # The same prompt twice is a double-tap race on the dashboard or a
        # hand edit that forgot the first entry: the lifecycle matches entries
        # by basename (a draft/ ref keeps its place once the prompt is in
        # active/), so two of them are one task ranked twice.
        if kind == "prompt" and ref:
            name = Path(ref).name
            if name in seen:
                out.append(Finding(
                    f"queue.md: entry `{label}` queues `{name}` again (first "
                    f"as `{seen[name]}`) — keep one", ("queue.md",)))
            else:
                seen[name] = label
        if kind not in QUEUE_KINDS:
            out.append(Finding(
                f"queue.md: entry `{label}` has kind `{kind or '(none)'}` — "
                f"one of {' | '.join(QUEUE_KINDS)}", ("queue.md",)))
        elif kind == "prompt" and not ref:
            out.append(Finding(
                f"queue.md: entry `{label}` is kind: prompt with no ref:",
                ("queue.md",)))
        elif kind == "prompt" and not _queue_ref_resolves(root, ref):
            # Attributed to every place the prompt could have been, so a
            # scoped check (`--paths` from the ledger-merge workflow) catches
            # the change that completed it: a close-out touches `active/<name>`
            # while the entry still names `draft/…`.
            name = Path(ref).name
            out.append(Finding(
                f"queue.md: entry `{label}` ref `{ref}` resolves to no draft/ or "
                f"active/ prompt — retire it to the footer (shipped-as:) or fix "
                f"the path",
                tuple(dict.fromkeys(("queue.md", ref, f"active/{name}")))))
    return out


def queue_retire_text(text: str, prompt_name: str, shipped_as: str, *,
                      key: str = "shipped-as",
                      by: str = "`lifecycle.py close`") -> "tuple[str, list[str]]":
    """(`queue.md` with every live entry naming `prompt_name` moved to the
    `## Retired` footer, the labels moved). Unchanged text and [] when none.

    `lifecycle.py close` calls this: an entry leaves the queue when its work
    reaches `complete/` (queue.md's own rule), and left in place its ref
    dangles and `check` fails every later push. `scripts/queue_edit.py
    remove` calls it too, with `key="shelved-as"` and its own `by`: an entry
    the human took off the queue in chat, its prompt still in `draft/`."""
    lines = text.split("\n")
    blocks: "list[tuple[int, int, str, list[str]]]" = []  # start, end, label, body
    fenced, start, label = False, None, None
    for i, line in enumerate(lines + ["#"]):
        if line.lstrip().startswith("```"):
            fenced = not fenced
            continue
        if fenced or not line.startswith("#"):
            continue
        if start is not None:
            blocks.append((start, i, label, lines[start + 1:i]))
        m = QUEUE_ENTRY_RE.match(line)
        start, label = (i, m.group(1)) if m else (None, None)
    moving = []
    for b_start, b_end, b_label, body in blocks:
        fields = {}
        for ln in body:
            m = re.match(r"^-\s+(kind|ref|note):\s*(.+?)\s*$", ln)
            if m and m.group(1) not in fields:
                fields[m.group(1)] = m.group(2).split("#")[0].strip() \
                    if m.group(1) != "note" else m.group(2)
        if fields.get("kind") == "prompt" and fields.get("ref") \
                and Path(fields["ref"]).name == prompt_name:
            moving.append((b_start, b_end, b_label, fields.get("note", "")))
    if not moving:
        return text, []
    for b_start, b_end, _l, _n in reversed(moving):
        del lines[b_start:b_end]
    retired = []
    for _s, _e, b_label, note in moving:
        retired += [f"### {b_label}", f"- {key}: {shipped_as}"]
        retired.append("- note: " + (f"{note} — " if note else "")
                       + f"retired by {by}")
        retired.append("")
    head = next((i for i, ln in enumerate(lines) if ln.strip() == "## Retired"), None)
    if head is None:
        while lines and not lines[-1].strip():
            lines.pop()
        lines += ["", "## Retired", ""] + retired
    else:
        first = next((i for i in range(head + 1, len(lines))
                      if lines[i].startswith("### ") or lines[i].startswith("## ")),
                     len(lines))
        if first == len(lines) and lines and lines[-1].strip():
            retired = [""] + retired
        lines[first:first] = retired
    out = "\n".join(lines)
    out = re.sub(r"\n{3,}", "\n\n", out)
    return out.rstrip("\n") + "\n", [m[2] for m in moving]


# --------------------------------------------------------------------------- #
# goals.md — the human's goals, in order (PyAutoMind#565)
# --------------------------------------------------------------------------- #
#: A goal's heading, `## <n>. <goal>`. As in queue.md, any other heading ends
#: the goal above it, and a fenced block is the schema's own example.
GOAL_ENTRY_RE = re.compile(r"^##\s+(\d+)\.\s+(.+?)\s*$")
GOAL_FIELD_RE = re.compile(r"^-\s+([a-z][a-z0-9-]*):\s*(.*?)\s*$")
GOAL_FIELDS = ("epics", "tags", "note")
GOALS_MAX = 10
GOAL_TEXT_MAX = 200


def goals_parse(text: str) -> "tuple[list[dict], list[str]]":
    """(goals in file order, parse errors) for the text of `goals.md`.

    Each goal is `{"n", "text", "epics", "tags", "note", "unknown"}`; `epics`
    and `tags` are lists. PyAutoBrain's `_batch.read_goals` reads the same
    grammar."""
    goals: "list[dict]" = []
    errors: "list[str]" = []
    cur: "dict | None" = None
    fenced = False
    for i, line in enumerate(text.split("\n"), 1):
        if line.lstrip().startswith("```"):
            fenced = not fenced
            continue
        if fenced:
            continue
        if line.startswith("#"):
            m = GOAL_ENTRY_RE.match(line)
            cur = None
            if m:
                cur = {"n": int(m.group(1)), "text": m.group(2), "epics": [],
                       "tags": [], "note": "", "unknown": []}
                goals.append(cur)
            continue
        if cur is None or not line.strip():
            continue
        m = GOAL_FIELD_RE.match(line)
        if not m:
            errors.append(f"line {i}: not a `- key: value` field of goal "
                          f"{cur['n']}: {line.strip()[:60]!r}")
            continue
        key, value = m.group(1), m.group(2).split(" #")[0].strip()
        if key in ("epics", "tags"):
            cur[key] = [v for v in re.split(r"[,\s]+", value) if v]
        elif key == "note":
            cur["note"] = value
        else:
            cur["unknown"].append(key)
    return goals, errors


def goals_entries(root: Path) -> "list[dict]":
    """The goals of `goals.md`, in order. An absent file is an empty list."""
    try:
        text = (root / "goals.md").read_text(encoding="utf-8", errors="replace")
    except OSError:
        return []
    return goals_parse(text)[0]


def goals_findings(root: Path) -> "tuple[list[Finding], list[Finding]]":
    """(problems, warnings) for `goals.md`. An absent or empty file is clean:
    a brief built from no goals is refused by its own check instead."""
    try:
        text = (root / "goals.md").read_text(encoding="utf-8", errors="replace")
    except OSError:
        return [], []
    goals, errors = goals_parse(text)
    at = ("goals.md",)
    problems = [Finding(f"goals.md: {e}", at) for e in errors]
    warnings: "list[Finding]" = []
    if len(goals) > GOALS_MAX:
        problems.append(Finding(
            f"goals.md: {len(goals)} goals — at most {GOALS_MAX}", at))
    numbers = [g["n"] for g in goals]
    if numbers != list(range(1, len(goals) + 1)):
        problems.append(Finding(
            f"goals.md: goals are numbered {numbers} — number them 1..{len(goals)} "
            f"in order", at))
    _h, blocks = epic_blocks(root / "epics.md")
    known = {slug.split()[0] for slug, _b in blocks if slug.split()}
    for g in goals:
        if len(g["text"]) > GOAL_TEXT_MAX:
            problems.append(Finding(
                f"goals.md: goal {g['n']} is {len(g['text'])} characters — at "
                f"most {GOAL_TEXT_MAX}", at))
        for key in g["unknown"]:
            problems.append(Finding(
                f"goals.md: goal {g['n']} has unknown field `{key}:` — one of "
                f"{', '.join(GOAL_FIELDS)}", at))
        for slug in g["epics"]:
            if slug not in known:
                warnings.append(Finding(
                    f"goals.md: goal {g['n']} names epic `{slug}`, which is "
                    f"not in epics.md", at))
    return problems, warnings


# --------------------------------------------------------------------------- #
# questions.md — parked questions waiting for the human (M3.5,
# PyAutoBrain#645). The shift watcher adds entries through its one Mind
# writer; a `/questions` chat answers, defers or drops them through
# `scripts/questions_edit.py`. The section an entry sits under is its state.
# --------------------------------------------------------------------------- #
#: The four states, in file order. `## <State>` may carry a trailing comment.
QUESTION_SECTIONS = ("Open", "Deferred", "Answered", "Dropped")
QUESTION_SECTION_RE = re.compile(r"^##\s+(Open|Deferred|Answered|Dropped)\b")
#: An entry's heading, `### Q<n>. <task> — <short ask>`.
QUESTION_HEAD_RE = re.compile(r"^###\s+Q(\d+)\.\s+(.+?)\s*$")
QUESTION_FIELD_RE = re.compile(r"^-\s+([a-z][a-z-]*):[ \t]*(.*?)\s*$")
QUESTION_REQUIRED = ("task", "issue", "kind", "ask", "shift", "asked", "worker")
QUESTION_KINDS = ("question", "blocked", "ruling")
#: A `ruling` (filed by PyAutoBrain's readiness pass, `batch ready`, M3.3) names
#: the gate it found on a queued task in `gate:` and may have no `issue:`.
QUESTION_RULING = "ruling"
QUESTION_GATE_RE = re.compile(r"^[a-z][a-z0-9-]*$")


def question_required(kind: "str | None") -> "tuple[str, ...]":
    """The keys an entry of `kind` must carry: a ruling needs `gate:`, not `issue:`."""
    if kind == QUESTION_RULING:
        return tuple(k for k in QUESTION_REQUIRED if k != "issue") + ("gate",)
    return QUESTION_REQUIRED


def question_gate_errors(kind: "str | None", gate) -> "list[str]":
    """What is wrong with an entry's `gate:` given its kind (missing is left
    to the required-key check)."""
    if kind == QUESTION_RULING:
        if gate and not QUESTION_GATE_RE.match(str(gate)):
            return [f"gate `{gate}` is not a kebab-case slug ([a-z][a-z0-9-]*)"]
        return []
    return ["gate: is for kind ruling only"] if gate else []
#: The keys each later state adds (and `reopen` strips).
QUESTION_STATE_KEYS = ("until", "deferred", "answered", "answer", "answer-comment",
                       "dropped")
QUESTION_STATE_REQUIRED = {"answered": ("answered", "answer"), "dropped": ("dropped",)}


def questions_parse(text: str) -> "tuple[list[dict], list[str]]":
    """(entries, errors) for the text of `questions.md`, in file order.

    Each entry: `{id: "Q17", n: 17, title, state: open|deferred|answered|
    dropped, fields: {key: value}, start, end}` — `[start, end)` is its line
    span, heading included, up to the next heading of any level. A fenced
    block is the schema's own example; any heading ends the entry above it.
    PyAutoBrain's `_questions.read` reads the same grammar (a parity test
    holds the two together)."""
    lines = text.split("\n")
    out: "list[dict]" = []
    errors: "list[str]" = []
    state, cur, fenced = None, None, False
    for i, line in enumerate(lines + ["#"]):
        if line.lstrip().startswith("```"):
            fenced = not fenced
            continue
        if fenced:
            continue
        if line.startswith("#"):
            if cur is not None:
                cur["end"] = i
                out.append(cur)
                cur = None
            if i == len(lines):
                break
            if line.startswith("## ") or line.startswith("# "):
                m = QUESTION_SECTION_RE.match(line)
                state = m.group(1).lower() if m else None
                continue
            if line.startswith("### "):
                m = QUESTION_HEAD_RE.match(line)
                if not m:
                    if state is not None:
                        errors.append(f"heading `{line.strip()[:80]}` under ## "
                                      f"{state.title()} is not `### Q<n>. <task> — <ask>`")
                    continue
                if state is None:
                    errors.append(f"Q{m.group(1)} sits outside the four sections "
                                  f"({', '.join(QUESTION_SECTIONS)})")
                    continue
                cur = {"id": f"Q{int(m.group(1))}", "n": int(m.group(1)),
                       "title": m.group(2), "state": state, "fields": {}, "start": i}
            continue
        if cur is not None:
            m = QUESTION_FIELD_RE.match(line)
            if m and m.group(1) not in cur["fields"]:
                cur["fields"][m.group(1)] = m.group(2)
    return out, errors


def questions_entries(root: Path) -> "list[dict]":
    """The entries of `questions.md`; an absent file is an empty list."""
    try:
        text = (root / "questions.md").read_text(encoding="utf-8", errors="replace")
    except OSError:
        return []
    return questions_parse(text)[0]


def questions_findings(root: Path) -> "list[Finding]":
    """Every entry well-formed, its id unique, and every Open or Deferred
    entry's `task:` a live prompt in `draft/` or `active/` (as a queue ref
    resolves: the path itself, or `active/<name>` once issued). An absent
    file is clean."""
    try:
        text = (root / "questions.md").read_text(encoding="utf-8", errors="replace")
    except OSError:
        return []
    entries, errors = questions_parse(text)
    at = ("questions.md",)
    out = [Finding(f"questions.md: {e}", at) for e in errors]
    seen: "dict[str, int]" = {}
    triples: "dict[tuple, str]" = {}
    rulings: "dict[tuple, str]" = {}
    for e in entries:
        qid, f = e["id"], e["fields"]
        seen[qid] = seen.get(qid, 0) + 1
        if seen[qid] == 2:
            out.append(Finding(f"questions.md: {qid} is used twice — ids are unique", at))
        kind = f.get("kind")
        missing = [k for k in question_required(kind)
                   + QUESTION_STATE_REQUIRED.get(e["state"], ()) if not f.get(k)]
        if missing:
            out.append(Finding(f"questions.md: {qid} has no {', '.join(k + ':' for k in missing)}",
                               at))
        if kind and kind not in QUESTION_KINDS:
            out.append(Finding(f"questions.md: {qid} has kind `{kind}` — one of "
                               f"{' | '.join(QUESTION_KINDS)}", at))
        for err in question_gate_errors(kind, f.get("gate")):
            out.append(Finding(f"questions.md: {qid} {err}", at))
        if kind == QUESTION_RULING and f.get("gate") and f.get("task") \
                and e["state"] in ("open", "deferred"):
            pair = (Path(f["task"]).name, f["gate"])
            if pair in rulings:
                out.append(Finding(f"questions.md: {qid} repeats {rulings[pair]} (an open "
                                   f"ruling on the same task and gate `{f['gate']}`) — "
                                   "keep one", at))
            rulings.setdefault(pair, qid)
        # Rulings are unique by (task, gate) below, not by this triple.
        triple = (f.get("shift"), f.get("task"), f.get("issue"))
        if kind != QUESTION_RULING and all(triple):
            if triple in triples:
                out.append(Finding(f"questions.md: {qid} repeats {triples[triple]} (same "
                                   "shift, task and issue) — keep one", at))
            triples.setdefault(triple, qid)
        task = f.get("task") or ""
        if e["state"] in ("open", "deferred") and task \
                and not _queue_ref_resolves(root, task):
            name = Path(task).name
            out.append(Finding(
                f"questions.md: {qid} ({e['state']}) task `{task}` resolves to no draft/ or "
                "active/ prompt — answer or drop it, or fix the path",
                tuple(dict.fromkeys(("questions.md", task, f"active/{name}")))))
    return out


def _question_block(lines: "list[str]", e: dict) -> "list[str]":
    block = lines[e["start"]:e["end"]]
    while block and not block[-1].strip():
        block.pop()
    return block


def question_set_fields(block: "list[str]", fields: "dict[str, str]",
                        drop: "tuple[str, ...]" = ()) -> "list[str]":
    """An entry's lines with each `fields` key set (its line replaced, else
    appended) and each `drop` key's line removed."""
    out = []
    done = set()
    for ln in block:
        m = QUESTION_FIELD_RE.match(ln)
        key = m.group(1) if m else None
        if key in drop and key not in fields:
            continue
        if key in fields:
            if key in done:
                continue
            out.append(f"- {key}: {fields[key]}")
            done.add(key)
            continue
        out.append(ln)
    out += [f"- {k}: {v}" for k, v in fields.items() if k not in done]
    return out


def question_insert(lines: "list[str]", state: str, block: "list[str]") -> "list[str]":
    """`lines` with `block` added at the end of the `## <State>` section."""
    fenced, head = False, None
    for i, ln in enumerate(lines):
        if ln.lstrip().startswith("```"):
            fenced = not fenced
            continue
        if not fenced and (m := QUESTION_SECTION_RE.match(ln)) and m.group(1).lower() == state:
            head = i
            break
    if head is None:
        raise ValueError(f"questions.md has no `## {state.title()}` section")
    end = next((j for j in range(head + 1, len(lines))
                if lines[j].startswith("## ") or lines[j].startswith("# ")), len(lines))
    last = end - 1
    while last > head and not lines[last].strip():
        last -= 1
    tail = lines[end:]
    return lines[:last + 1] + [""] + list(block) + ([""] if tail else []) + tail


def _questions_tidy(lines: "list[str]") -> str:
    return re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).rstrip("\n") + "\n"


def question_move_text(text: str, qid: str, state: str, fields: "dict[str, str]",
                       drop: "tuple[str, ...]" = ()) -> str:
    """`questions.md` with entry `qid` moved to the end of `## <state>`, its
    `fields` set and its `drop` keys removed. KeyError for an unknown id."""
    entries, _errs = questions_parse(text)
    e = next((x for x in entries if x["id"] == qid), None)
    if e is None:
        raise KeyError(qid)
    lines = text.split("\n")
    block = question_set_fields(_question_block(lines, e), fields, drop)
    rest = lines[:e["start"]] + lines[e["end"]:]
    return _questions_tidy(question_insert(rest, state, block))


def questions_close_text(text: str, prompt_name: str, day: str, *,
                         by: str = "`lifecycle.py close`") -> "tuple[str, list[str]]":
    """(`questions.md` with every Open or Deferred entry whose `task:` names
    `prompt_name` moved to Answered as `answer: (task completed)`, the ids
    moved). Unchanged text and [] when none — `lifecycle.py close` runs it as
    it retires queue entries."""
    entries, _errs = questions_parse(text)
    ids = [e["id"] for e in entries if e["state"] in ("open", "deferred")
           and Path(e["fields"].get("task", "")).name == prompt_name]
    for qid in ids:
        text = question_move_text(text, qid, "answered", {
            "answered": f"{day} by {by} (close)", "answer": "(task completed)"},
            drop=("until", "deferred"))
    return text, ids


def check_findings(root: Path) -> "tuple[list[Finding], list[Finding]]":
    """(problems, warnings) for the whole tree, each attributed to its paths.

    Split out of `cmd_check` so `--paths` has something to grade: the printing
    and the exit code are the command's, the rules are here."""
    problems: "list[Finding]" = []
    a_slugs = {safe_name(s) for s in ledger_slugs(ACTIVE_MD)}
    rec_by_slug: "dict[str, Path]" = {}
    for _, slug, path in _all_records():
        rec_by_slug.setdefault(safe_name(slug), path)

    for s in sorted(a_slugs & set(rec_by_slug)):
        rec = rec_by_slug[s]
        problems.append(
            Finding(
                f"active.md slug has a complete/ record (finished but still "
                f"active?): {s} -> {rec.relative_to(ROOT)}",
                (_rel(root, rec),),
                (("active.md", s),),
            )
        )

    # a file should not exist in two state dirs at once
    if ACTIVE_DIR.exists() and COMPLETE_DIR.exists():
        active_by_name = {f.name: f for f in ACTIVE_DIR.glob("*.md")}
        for f in COMPLETE_DIR.rglob("*.md"):
            if ARCHIVE_DIR in f.parents:
                continue
            if f.name in active_by_name:
                problems.append(
                    Finding(
                        f"file in both active/ and complete/: {f.name}",
                        (_rel(root, active_by_name[f.name]), _rel(root, f)),
                    )
                )

    problems.extend(registry_findings(root))
    problems.extend(
        Finding(
            f"active/ prompt no registry entry claims: {f.relative_to(ROOT)}",
            (_rel(root, f),),
        )
        for f in orphan_prompts(root)
    )
    problems.extend(
        Finding(
            f"active/ stray the lifecycle tooling cannot see (retire, or "
            f"re-home to a state folder): {f.relative_to(ROOT)}",
            (_rel(root, f),),
        )
        for f in active_strays(root)
    )

    # A row that declares its PRs are open and names none contradicts itself,
    # so it is drift like the rest. An uncleared `pending-release:` does not:
    # the key MEANS "not released yet", and a library can legitimately sit
    # unreleased for weeks — reported, exit code untouched.
    problems.extend(pr_key_findings(root))
    # A `pending-release:` line that is malformed, a placeholder, or names a
    # repo outside PUBLISHED_REPOS is different: no release can ever clear it.
    problems.extend(pending_release_format_findings(root))
    warnings: "list[Finding]" = list(pending_release_findings(root))

    # The batch ledger, on the same footing: a member citing a prompt that
    # never existed is drift (the record is wrong about what it dispatched); a
    # closed record with no measured review cost is a warning (the number is
    # the human's to write, and its absence costs the budget, not the ledger).
    problems.extend(batch_member_findings(root))
    # The human's ranked list: a dangling ref is drift (M2.3).
    problems.extend(queue_findings(root))
    # The human's goals (PyAutoMind#565): briefs copy them, so a malformed file
    # is drift; an epic it names that epics.md does not list only warns.
    g_problems, g_warnings = goals_findings(root)
    problems.extend(g_problems)
    warnings.extend(g_warnings)
    # Parked questions waiting for the human (M3.5, PyAutoBrain#645): a
    # malformed entry or an Open one whose task is gone is drift.
    problems.extend(questions_findings(root))
    warnings.extend(batch_member_notes_findings(root))
    warnings.extend(batch_record_warning_findings(root))
    # Intervention rulings (physiology-life p7a): a malformed ruling or
    # re-grant is drift; a closed record with unruled rows only warns.
    problems.extend(batch_ruling_findings(root))
    warnings.extend(batch_ruling_warning_findings(root))
    return problems, warnings


def cmd_check(args) -> int:
    """Report drift; exit 1 on any of it that is IN SCOPE.

    `args` may be None (a library call) — every flag is read defensively so the
    repo-wide behaviour is exactly what it was before `--paths` existed."""
    root = ROOT
    wanted = scope_paths(root, getattr(args, "paths", None))
    base = getattr(args, "base", None)

    problems, warnings = check_findings(root)
    # Opt-in network leg: links a published release already contains. Off by
    # default so the offline CI check stays offline.
    network = getattr(args, "network", None)
    if network:
        try:
            plan = plan_clear_released(root, resolve_release_version(network))
            warnings.extend(release_plan_warnings(plan))
        except RuntimeError as e:
            warnings.append(Finding(f"--network: {e}"))
    problems, out_problems = scope_findings(root, problems, wanted, base)
    warnings, out_warnings = scope_findings(root, warnings, wanted, base)

    scope = f" (scoped to {len(wanted)} path(s))" if wanted else ""

    def _out_of_scope() -> None:
        for f in out_problems + out_warnings:
            print(f"  ~ out of scope: {f.msg}")

    if problems:
        print(f"lifecycle check: DRIFT{scope}")
        for f in problems:
            print(f"  - {f.msg}")
        for f in warnings:
            print(f"  ! warning: {f.msg}")
        _out_of_scope()
        return 1
    if warnings:
        print(f"lifecycle check: OK{scope} ({len(warnings)} warning(s))")
        for f in warnings:
            print(f"  ! warning: {f.msg}")
        _out_of_scope()
        return 0
    print(f"lifecycle check: OK{scope}")
    _out_of_scope()
    return 0


# --------------------------------------------------------------------------- #
# the tier-`glance` shadow window (autonomy_log.md)
# --------------------------------------------------------------------------- #
def _md_cells(line: str) -> "list[str]":
    """The cells of one markdown table row, honouring escaped pipes.

    Rows in this ledger quote shell and Python (`\\|delta\\|`), so a plain
    `split("|")` invents columns. Splitting on an unescaped pipe is the whole
    difference between "six cells" and "eight cells" on those rows.
    """
    body = line.strip()
    if body.startswith("|"):
        body = body[1:]
    if body.endswith("|") and not body.endswith("\\|"):
        body = body[:-1]
    return [c.strip() for c in re.split(r"(?<!\\)\|", body)]


def shadow_section(text: str) -> "tuple[int, int]":
    """[start, end) line indices of the shadow-window section, or ValueError."""
    lines = text.splitlines()
    start = None
    for i, ln in enumerate(lines):
        if ln.startswith(SHADOW_HEADING):
            start = i
            break
    if start is None:
        raise ValueError(f"no {SHADOW_HEADING!r} heading in the ledger")
    end = len(lines)
    for j in range(start + 1, len(lines)):
        if lines[j].startswith("## "):
            end = j
            break
    return start, end


def shadow_table(text: str) -> "tuple[int, int]":
    """(header line index, index one past the last data row) of the shadow table."""
    lines = text.splitlines()
    start, end = shadow_section(text)
    header = None
    for i in range(start, end):
        if lines[i].startswith(SHADOW_TABLE_HEADER):
            header = i
            break
    if header is None:
        raise ValueError(
            f"no row starting {SHADOW_TABLE_HEADER!r} under {SHADOW_HEADING!r}"
        )
    last = header + 2  # header + separator
    while last < end and lines[last].startswith("|"):
        last += 1
    return header, last


def shadow_rows(text: str) -> "list[list[str]]":
    """Every data row of the shadow table, as cell lists."""
    header, last = shadow_table(text)
    lines = text.splitlines()
    return [_md_cells(ln) for ln in lines[header + 2 : last]]


def shadow_count_line(rows: "list[list[str]]") -> str:
    """The section's one-line state of the window, derived from the rows.

    Only tier-`glance` stage-1 and stage-2 rows dated from the re-scope count:
    the window's own rule forbids pooling the two stages, legacy rows carry
    neither (they predate the stage column's meaning), and every earlier row
    belongs to the tier-`notify` window that closed when `notify` was granted
    on 2026-10-02. They all stay listed — deleting history to make a counter
    tidy is how a pre-registered rule stops being pre-registered — and are
    named as uncounted so the number cannot be read as "the table has N rows".
    In-window rows a human merged (merge actor `human-/prm` or
    `in-turn-human-commanded`) are named apart, as left out by merge actor.
    """
    graded = [r for r in rows if shadow_counts(r)]
    uncounted = len(rows) - len(graded)
    one = sum(1 for r in graded if r[5] == "1")
    two = sum(1 for r in graded if r[5] == "2")
    firsts = sorted(r[0] for r in graded)
    first = firsts[0] if firsts else "none yet"
    line = (
        f"{SHADOW_COUNT_PREFIX} {len(graded)} (stage 1: {one}, stage 2: "
        f"{two}) — window re-scoped to tier `{SHADOW_TIER}` "
        f"{SHADOW_REOPENED}; first `{SHADOW_TIER}` row: {first}"
    )
    by_human = sum(1 for r in rows if shadow_in_window(r) and not shadow_counts(r))
    uncounted -= by_human
    if uncounted:
        line += (
            f"; earlier rows not counted (the tier-`notify` window, "
            f"closed {SHADOW_REOPENED}, and legacy): {uncounted}"
        )
    if by_human:
        line += (
            f"; left out by merge actor ({' / '.join(SHADOW_UNCOUNTED_ACTORS)}): "
            f"{by_human}"
        )
    if len(graded) >= SHADOW_TARGET:
        # Pre-registered size met: the line itself must say whether the human
        # decision is still due, so a full window is never read as quietly open.
        line += (
            f"; window reached — ruled {SHADOW_RULED}: `{SHADOW_TIER}` granted, "
            "narrowed (unattended merges count in the stage-2 sub-window below)"
        )
    return line


def shadow_in_window(row: "list[str]") -> bool:
    """Whether a row is a tier-`glance` stage-1/2 row of the re-scoped window —
    the count before the merge-actor rule is applied."""
    return (
        len(row) > 5
        and row[5] in SHADOW_STAGES
        and row[2] == SHADOW_TIER
        and row[0] >= SHADOW_REOPENED
    )


def row_actor(row: "list[str]", col: int = SHADOW_ACTOR_COL) -> str:
    """The merge-actor class of one row: the first token of its cell (the rest
    is `mergedBy` evidence); a row without the column reads `unknown`."""
    cell = row[col].strip() if len(row) > col else ""
    return cell.split()[0] if cell else MERGE_ACTOR_UNKNOWN


def shadow_counts(row: "list[str]") -> bool:
    """Whether one table row counts toward the current window: in the window,
    and not merged by a human (typed `/prm`, or commanded in-turn)."""
    return shadow_in_window(row) and row_actor(row) not in SHADOW_UNCOUNTED_ACTORS


def _shadow_cell(value: str) -> str:
    """A pipe inside a cell silently splits the row — trade it for a slash."""
    return " ".join(str(value).replace("|", "/").split())


def shadow_apply(text: str, row: str) -> str:
    """Append `row` under the shadow table and rewrite the count line."""
    lines = text.splitlines()
    header, last = shadow_table(text)
    lines.insert(last, row)

    rows = shadow_rows("\n".join(lines))
    count = shadow_count_line(rows)

    start, end = shadow_section("\n".join(lines))
    for i in range(start, end):
        if lines[i].startswith(SHADOW_COUNT_PREFIX):
            lines[i] = count
            break
    else:
        for i in range(start, end):
            if lines[i].startswith(SHADOW_COUNT_ANCHOR):
                lines.insert(i, "")
                lines.insert(i, count)
                break
        else:
            raise ValueError(
                f"no {SHADOW_COUNT_PREFIX!r} line and no "
                f"{SHADOW_COUNT_ANCHOR!r} paragraph to anchor it to"
            )
    return "\n".join(lines) + "\n"


def _stage2_span(lines: "list[str]") -> "tuple[int, int]":
    start = next((i for i, ln in enumerate(lines) if ln.startswith(STAGE2_HEADING)), None)
    if start is None:
        raise ValueError(f"no {STAGE2_HEADING!r} heading in the ledger")
    end = next((j for j in range(start + 1, len(lines)) if lines[j].startswith("## ")),
               len(lines))
    return start, end


def stage2_rows(text: str) -> "list[list[str]]":
    """The data rows of the stage-2 table (header and separator skipped)."""
    lines = text.splitlines()
    start, end = _stage2_span(lines)
    table = [ln for ln in lines[start:end] if ln.startswith("|")]
    return [_md_cells(ln) for ln in table[2:]]


def stage2_apply(text: str, row: str) -> str:
    """Append `row` under the stage-2 table, leaving whatever follows in place."""
    lines = text.splitlines()
    start, end = _stage2_span(lines)
    rows = [i for i in range(start, end) if lines[i].startswith("|")]
    if len(rows) < 2:
        raise ValueError(f"no table under {STAGE2_HEADING!r}")
    lines.insert(rows[-1] + 1, row)
    return "\n".join(lines) + "\n"


# --------------------------------------------------------------------------- #
# the merge actor — who merged, written by the tool
# --------------------------------------------------------------------------- #
#: `Repo#N` refs in a task cell (`PR#N` is a bare PR number, never a repo).
PR_REF_RE = re.compile(r"\b([A-Za-z][\w.-]*)#(\d+)\b")


def task_pr_refs(task: str) -> "list[tuple[str, int]]":
    """The (repo, number) pairs a task cell names, in order, deduplicated."""
    seen: "list[tuple[str, int]]" = []
    for repo, num in PR_REF_RE.findall(task):
        ref = (repo, int(num))
        if repo != "PR" and ref not in seen:
            seen.append(ref)
    return seen


def gh_pr_merge_info(
    repo: str, number: int, owner: str = PUBLISHED_OWNER, gh=None
) -> "dict | None":
    """`gh pr view --json mergedBy,mergedAt` for one PR, as
    {"mergedBy": login or "", "mergedAt": iso or ""}; None when GitHub could
    not say. `gh` is the seam: a callable taking gh's argv, returning
    (code, stdout, stderr) — `_gh` by default."""
    import json

    code, out, _ = (gh or _gh)(
        ["pr", "view", str(number), "-R", f"{owner}/{repo}",
         "--json", "mergedBy,mergedAt"]
    )
    if code != 0:
        return None
    try:
        data = json.loads(out or "{}")
    except ValueError:
        return None
    by = data.get("mergedBy") or {}
    return {"mergedBy": (by.get("login") if isinstance(by, dict) else str(by)) or "",
            "mergedAt": data.get("mergedAt") or ""}


def merge_actor_cell(
    actor: str, refs: "list[tuple[str, int]]", gh=None, lookup: bool = True
) -> "tuple[str, list[str]]":
    """(the `merge actor` cell, warnings).

    The class is the caller's explicit flag — how the merge was started is a
    fact only the session that started it knows: a human-typed `/prm`, an
    in-turn merge the human commanded, an in-turn autonomous merge, or the
    watcher. GitHub adds the evidence, never the class: `gh pr view --json
    mergedBy,mergedAt` on every PR the task names, appended as
    `(mergedBy <login>[, n/m PRs])`. A PR GitHub reports unmerged is a warning,
    not a guess. `NO_GH_ENV` turns the real lookup off (an injected `gh` still
    runs — that is the tests' seam)."""
    if actor not in MERGE_ACTORS:
        raise ValueError(f"merge actor {actor!r} is not one of {', '.join(MERGE_ACTORS)}")
    warnings: "list[str]" = []
    if not lookup or not refs or (gh is None and os.environ.get(NO_GH_ENV)):
        return actor, warnings
    logins: "list[str]" = []
    for repo, num in refs:
        info = gh_pr_merge_info(repo, num, gh=gh)
        if info is None:
            warnings.append(f"{repo}#{num}: GitHub could not say who merged it")
        elif not info["mergedBy"]:
            warnings.append(f"{repo}#{num}: GitHub reports it not merged")
        else:
            logins.append(info["mergedBy"])
    if not logins:
        return actor, warnings
    names = sorted(set(logins))
    ev = "mergedBy " + ", ".join(names)
    if len(logins) < len(refs):
        ev += f", {len(logins)}/{len(refs)} PRs"
    if actor in ("human-/prm", "in-turn-human-commanded") and all(
        n.endswith("[bot]") for n in names
    ):
        warnings.append(f"actor {actor} but every merge was by a bot ({ev})")
    return f"{actor} ({ev})", warnings


# --------------------------------------------------------------------------- #
# the historical recount — printed, never written back
# --------------------------------------------------------------------------- #
#: The transparent keyword rule over a completion record's own text (above
#: `## Original prompt`). Applied in this order; the first match wins.
RECOUNT_RULES = (
    ("human /prm", re.compile(
        r"(?i)(?:human|user)[^.\n]{0,40}(?:/|\$)?prm"
        r"|(?:/|\$)prm[^.\n]{0,40}(?:human|user)"
        r"|merged? (?:via|by) (?:human )?/prm|typed `?/prm|human merge")),
    ("automatic/in-turn", re.compile(
        r"(?i)auto-?merg|glance auto|merged by the shipping session"
        r"|in-turn merge|merged in-turn|tier.{0,12}glance.{0,60}merg")),
)
RECOUNT_NOT_STATED = "not stated"
RECOUNT_NO_RECORD = "no record"


def record_merge_class(text: str) -> str:
    """One completion record's merge class by RECOUNT_RULES."""
    head = text.split("## Original prompt", 1)[0]
    for name, rx in RECOUNT_RULES:
        if rx.search(head):
            return name
    return RECOUNT_NOT_STATED


def recount_rows(rows: "list[list[str]]", records: "dict[str, Path]") -> "list[tuple[list[str], str]]":
    """(row, record class) for every in-window row; `records` maps slug → path."""
    out = []
    for r in rows:
        if not shadow_in_window(r):
            continue
        slug = safe_name(re.split(r"[ (]", r[1].strip())[0])
        path = records.get(slug)
        if path is None:
            out.append((r, RECOUNT_NO_RECORD))
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            out.append((r, RECOUNT_NO_RECORD))
            continue
        out.append((r, record_merge_class(text)))
    return out


def _class_line(label: str, pairs: "list[tuple[list[str], str]]") -> str:
    order = [n for n, _ in RECOUNT_RULES] + [RECOUNT_NOT_STATED, RECOUNT_NO_RECORD]
    counts = {k: 0 for k in order}
    for _, k in pairs:
        counts[k] += 1
    cells = ", ".join(f"{k} {counts[k]}" for k in order if counts[k] or k != RECOUNT_NO_RECORD)
    return f"  {label} ({len(pairs)} rows): {cells}"


def cmd_shadow_recount(args) -> int:
    """Print the stage-1 window by merge actor, then the historical recount
    by completion record. Writes nothing: re-marking a historical row is the
    human's judge question, not this verb's."""
    log = Path(args.log) if args.log else AUTONOMY_LOG
    if not log.is_file():
        print(f"shadow-recount: no ledger at {log}", file=sys.stderr)
        return 2
    try:
        rows = shadow_rows(log.read_text(encoding="utf-8"))
    except ValueError as exc:
        print(f"shadow-recount: {exc}", file=sys.stderr)
        return 2
    window = [r for r in rows if shadow_in_window(r)]
    actors: "dict[str, int]" = {}
    for r in window:
        actors[row_actor(r)] = actors.get(row_actor(r), 0) + 1
    counted = sum(1 for r in window if shadow_counts(r))
    print(f"stage-1 table: {len(window)} tier-`{SHADOW_TIER}` rows in the window")
    print("  merge actor (column; a row without it reads `unknown`): "
          + ", ".join(f"{a} {actors[a]}" for a in MERGE_ACTORS if a in actors))
    print(f"  count rule leaves out {' / '.join(SHADOW_UNCOUNTED_ACTORS)}: "
          f"counted {counted}, left out {len(window) - counted}")

    records = {safe_name(s): p for _, s, p in _all_records()}
    pairs = recount_rows(rows, records)
    print("\nrecount by completion record (printed only — no row is re-marked):")
    print("  rule, first match wins, over the record text above `## Original prompt`:")
    for name, rx in RECOUNT_RULES:
        print(f"    {name}: /{rx.pattern}/")
    print(f"    otherwise: {RECOUNT_NOT_STATED} (no record found: {RECOUNT_NO_RECORD})")
    ruled = [p for p in pairs if p[0][0] < SHADOW_RULED]
    print(_class_line(f"the window the {SHADOW_RULED} ruling rested on, "
                      f"{SHADOW_REOPENED} to the day before", ruled))
    later = [p for p in pairs if p[0][0] >= SHADOW_RULED]
    print(_class_line(f"rows since the ruling, {SHADOW_RULED} on", later))
    print(_class_line("all", pairs))
    if args.verbose:
        for r, k in pairs:
            print(f"    {r[0]}  {k:<18}  {row_actor(r):<24}  {r[1][:70]}")
    return 0


# --------------------------------------------------------------------------- #
# the audit sample — seeded, 1 in 5, never hand-picked
# --------------------------------------------------------------------------- #
def audit_population(text: str, since: "str | None" = None) -> "list[tuple[str, list[str]]]":
    """(table, row) for every row an audit draws from: the counted stage-1
    rows, then the stage-2 rows when the sub-window has any — in table order."""
    pop = [("stage 1", r) for r in shadow_rows(text) if shadow_counts(r)]
    try:
        pop += [("stage 2", r) for r in stage2_rows(text)
                if r and r[0] and row_actor(r, STAGE2_ACTOR_COL) not in SHADOW_UNCOUNTED_ACTORS]
    except ValueError:
        pass  # a ledger without the stage-2 sub-window
    if since:
        pop = [(t, r) for t, r in pop if r[0] >= since]
    return pop


def audit_sample(
    population: "list[tuple[str, list[str]]]", seed: int, rate: float = AUDIT_RATE
) -> "list[tuple[str, list[str]]]":
    """A reproducible draw of ceil(rate × n) rows: the same population and seed
    give the same sample, in table order."""
    import math
    import random

    if not population:
        return []
    k = min(len(population), max(1, math.ceil(rate * len(population))))
    picked = sorted(random.Random(seed).sample(range(len(population)), k))
    return [population[i] for i in picked]


def cmd_audit_sample(args) -> int:
    """Print the seeded audit sample. Writes nothing."""
    log = Path(args.log) if args.log else AUTONOMY_LOG
    if not log.is_file():
        print(f"audit-sample: no ledger at {log}", file=sys.stderr)
        return 2
    if not 0 < args.rate <= 1:
        print(f"audit-sample: --rate {args.rate} must be in (0, 1]", file=sys.stderr)
        return 2
    try:
        pop = audit_population(log.read_text(encoding="utf-8"), args.since)
    except ValueError as exc:
        print(f"audit-sample: {exc}", file=sys.stderr)
        return 2
    sample = audit_sample(pop, args.seed, args.rate)
    today = _dt.datetime.now(_dt.timezone.utc).date()
    due = (today + _dt.timedelta(days=AUDIT_DAYS)).isoformat()
    print(f"audit sample: seed {args.seed}, rate {args.rate}, "
          f"{len(sample)} of {len(pop)} rows"
          + (f" since {args.since}" if args.since else "")
          + f" — audit by {due}")
    for table, r in sample:
        print(f"  [{table}] {r[0]}  {r[1]}")
    return 0


def cmd_shadow_row(args) -> int:
    """Append one tier-`glance` row to the shadow window (the close-out hook).

    Dry-run by default: the row and the count line it would produce are printed
    and nothing is written, because the caller is a skill reading a number back
    to a human before committing to it.
    """
    log = Path(args.log) if args.log else AUTONOMY_LOG
    if not log.is_file():
        print(f"shadow-row: no ledger at {log}", file=sys.stderr)
        return 2
    text = log.read_text(encoding="utf-8")

    date = args.date or _dt.datetime.now(_dt.timezone.utc).strftime("%Y-%m-%d")
    stage2 = getattr(args, "stage2", False)
    actor = getattr(args, "actor", None)
    if not actor:
        print(missing_actor_message("shadow-row"), file=sys.stderr)
        return 2
    try:
        actor_cell, warnings = merge_actor_cell(
            actor, task_pr_refs(args.task), lookup=not getattr(args, "no_gh", False)
        )
    except ValueError as exc:
        print(f"shadow-row: {exc}", file=sys.stderr)
        return 2
    for w in warnings:
        print(f"shadow-row: warning — {w}", file=sys.stderr)
    read = getattr(args, "read_by_human", None) or ""
    if stage2:
        if not getattr(args, "brief", None):
            print("shadow-row: --stage2 needs --brief <slot>", file=sys.stderr)
            return 2
        row = "| " + " | ".join(
            _shadow_cell(c)
            for c in (date, args.task, args.brief, args.gate, args.action, actor_cell, read)
        ) + " |"
        try:
            updated = stage2_apply(text, row)
        except ValueError as exc:
            print(f"shadow-row: {exc}", file=sys.stderr)
            return 2
        print(row)
        print(f"stage-2 rows: {len(stage2_rows(updated))} (the first 10 decide the sub-rule)")
        if not args.apply:
            print("shadow-row: dry run — nothing written (use --apply)")
            return 0
        log.write_text(updated, encoding="utf-8")
        print(f"shadow-row: appended to the stage-2 table in {log}")
        return 0
    row = (
        "| "
        + " | ".join(
            _shadow_cell(c)
            for c in (date, args.task, args.tier, args.gate, args.action, args.stage,
                      actor_cell, read)
        )
        + " |"
    )

    try:
        updated = shadow_apply(text, row)
    except ValueError as exc:
        print(f"shadow-row: {exc}", file=sys.stderr)
        return 2

    count = shadow_count_line(shadow_rows(updated))
    print(row)
    print(count)
    if not args.apply:
        print("shadow-row: dry run — nothing written (use --apply)")
        return 0
    log.write_text(updated, encoding="utf-8")
    print(f"shadow-row: appended to {log}")
    return 0


# --------------------------------------------------------------------------- #
# close — the Mind side of the close-out, as one verb
#
# Shipping a task ends with six chores in a fixed order, and `/prm` spends its
# prose telling a session to do each one: write the record, remove the prompt,
# drop the registry entry, append the tier-`glance` shadow row, regenerate
# complete/index.md, repoint what the merge falsified. Every one of them was a
# step a session could skip — two of them (the index and the `active.md` prune)
# were folded into `record` after exactly that, each following its own
# drift-alarm email storm. `close` is the composition of the rest: it CALLS the
# existing verbs, it does not reimplement them.
#
# Two things it deliberately does not do. It never rewrites a reference — it
# prints them under "repoint these", because which ones the merge falsified is
# a judgement. And it never renders the dashboard: the state is the Mind's and
# the renderer is the Brain's, so `main` heals the render
# (dashboard_refresh.yml) and the command to force it is printed as the
# optional next step.
#
# It also touches nothing in git: the record is written and the prompt removed
# with plain filesystem ops, and nothing is staged. Stage what it changed
# yourself, in the one commit the close-out makes.
# --------------------------------------------------------------------------- #
#: Where a closed task may still be named — /prm's step-4 sweep, minus the
#: registries `close` prunes itself.
CLOSE_GREP_TARGETS = ("draft", "active", "epics.md", "planned.md", "parked.md")
CLOSE_REF_LIMIT = 30
DASHBOARD_NEXT = "pyauto-brain intake --apply dashboard"


def close_prompt(
    root: Path, slug: str, explicit: "str | None" = None
) -> "tuple[Path | None, str]":
    """(the task's prompt file, how it was found), else (None, "").

    `record --prompt` once resolved under active/ ONLY and no-oped in silence
    when it missed — the trap that left a record with no `## Original prompt`
    (and so no `Source-key:` / `maint-key` mark, PyAutoMind#615) and an orphan
    behind. This looks everywhere the task can actually be: active/, the
    registries' own `prompt:` paths, and draft/ (a task may ship straight off a
    draft). `close` and `record` both resolve through it."""
    if explicit:
        for cand in (root / explicit, root / "active" / explicit):
            if cand.is_file():
                return cand, "--prompt"
        for state in ("draft", "active"):
            d = root / state
            if d.is_dir():
                for f in sorted(d.rglob("*.md")):
                    if f.name == Path(explicit).name:
                        return f, "--prompt"
        return None, ""

    want = safe_name(slug)
    names = {want + ".md", want.replace("-", "_") + ".md"}
    active = root / "active"
    for name in sorted(names):
        if (active / name).is_file():
            return active / name, "active/"

    for reg in REGISTRY_FILES:
        for entry, fields in registry_entries(root / reg):
            if safe_name(entry) != want:
                continue
            raw = fields.get("prompt")
            if not raw:
                continue
            resolved, state = resolve_prompt(root, raw.split()[0])
            if resolved is not None and state in ("draft", "active"):
                return resolved, f"{reg} `prompt:`"

    draft = root / "draft"
    if draft.is_dir():
        for f in sorted(draft.rglob("*.md")):
            if f.name in names:
                return f, "draft/"
    return None, ""


_ISSUE_HEADER_RE = re.compile(r"^Issue:\s*(\S+)", re.M)


def _issue_key(value: "str | None") -> str:
    """An issue URL as the registries compare it: first token, no trailing `/`."""
    words = (value or "").split()
    return words[0].rstrip("/") if words else ""


def prompt_issue(prompt: "Path | None") -> str:
    """The prompt's `Issue:` header, else ""."""
    if prompt is None:
        return ""
    try:
        m = _ISSUE_HEADER_RE.search(prompt.read_text(errors="replace"))
    except OSError:
        return ""
    return _issue_key(m.group(1)) if m else ""


def close_registries(
    root: Path,
    slug: str,
    prompt: "Path | None" = None,
    issue: "str | None" = None,
) -> "list[tuple[str, str]]":
    """(registry file, `## heading` slug) for each registry still carrying this
    task's section.

    Matched in order, per file: the heading by slug; else the one row whose
    `prompt:` resolves to the task's prompt file; else the one row whose
    `issue:` is the task's issue (`issue`, else the prompt's `Issue:` header).
    A `prompt:` or `issue:` match counts only when exactly one row matches —
    two candidates are a human's to tell apart (PyAutoBrain#661: after shift
    2026-11-16-pm, rows whose heading was not the slug were left behind)."""
    want = safe_name(slug)
    target = prompt.resolve() if prompt is not None else None
    issue_key = _issue_key(issue) or prompt_issue(prompt)

    def _other_prompt(fields: dict) -> bool:
        """The row's `prompt:` names a file other than this task's, whether
        that file still exists or not."""
        raw = (fields.get("prompt") or "").split()
        if not raw:
            return False
        resolved = _prompt_of(fields)
        if resolved is not None:
            return resolved != target
        return target is None or Path(raw[0]).name != target.name

    def _prompt_of(fields: dict) -> "Path | None":
        raw = (fields.get("prompt") or "").split()
        if not raw:
            return None
        resolved, _ = resolve_prompt(root, raw[0])
        return resolved.resolve() if resolved is not None else None

    out: "list[tuple[str, str]]" = []
    unmatched: "list[tuple[str, list]]" = []
    for reg in REGISTRY_FILES:
        entries = registry_entries(root / reg)
        by_slug = [h for h, _ in entries if safe_name(h) == want]
        if by_slug:
            out.append((reg, by_slug[0]))
            continue
        if target is not None:
            by_prompt = [h for h, f in entries if _prompt_of(f) == target]
            if len(by_prompt) == 1:
                out.append((reg, by_prompt[0]))
                continue
            if by_prompt:
                continue   # ambiguous: never guess
        unmatched.append((reg, entries))
    # The issue is the last resort (#661 review): issues are shared (an epic's
    # phases, a follow-up), so it is used only when the task's own row matched
    # by slug or prompt in no registry, and never takes a row whose `prompt:`
    # resolves to another prompt file.
    if issue_key and not out:
        for reg, entries in unmatched:
            by_issue = [
                h for h, f in entries
                if _issue_key(f.get("issue")) == issue_key
                and not _other_prompt(f)
            ]
            if len(by_issue) == 1:
                out.append((reg, by_issue[0]))
    return out


def close_references(root: Path, slug: str, rel: str) -> "list[str]":
    """`<file>:<line>: <text>` for every remaining mention of the closed task.

    This is /prm's sweep: a `blocked-by:` the merge cleared, an epic phase now
    done, a `superseded-by:` chain that now ends in a record. Reported for a
    human to repoint — never rewritten here, because only the session that read
    the diff knows which mentions the merge actually falsified."""
    name = Path(rel).name
    needles = {
        n for n in (rel, name, Path(name).stem, safe_name(slug), slug) if len(n) > 3
    }
    hits: "list[str]" = []
    for target in CLOSE_GREP_TARGETS:
        path = root / target
        if path.is_dir():
            files = sorted(path.rglob("*.md"))
        elif path.is_file():
            files = [path]
        else:
            continue
        for f in files:
            if _rel(root, f) == rel:
                continue
            try:
                text = f.read_text(errors="replace")
            except OSError:
                continue
            for i, line in enumerate(text.splitlines(), 1):
                if any(n in line for n in needles):
                    hits.append(f"{_rel(root, f)}:{i}: {line.strip()[:120]}")
    return hits


def close_shadow_task(args) -> "tuple[str | None, str]":
    """(the shadow row's task cell, why there is no row).

    The tier-`glance` auto-merge confirmation is counted over 20 rows and the
    close-out is what feeds the window — but only for tier `glance`, and only
    with the gate that actually ran and the action that actually happened (an
    auto-merge records `merged-unchanged` at merge; the human amends the row
    if they later find something substantive). Neither is ever inferred here:
    a missing cell yields no row and a line saying so."""
    if getattr(args, "no_shadow_row", False):
        return None, "suppressed (--no-shadow-row)"
    tier = (getattr(args, "tier", None) or "").strip().lower()
    if not tier:
        return None, (
            f"skipped — no --tier given (pass `--tier {SHADOW_TIER}` "
            "with --gate/--action to feed the shadow window)"
        )
    if tier != SHADOW_TIER:
        return None, f"skipped — tier `{tier}` is not `{SHADOW_TIER}`"
    if not (args.gate and args.action):
        return None, (
            f"tier {SHADOW_TIER}, but --gate/--action are missing — "
            "the row records the gate that RAN and what happened to "
            "the PR, and neither is ever invented; run "
            "`lifecycle.py shadow-row … --apply` once you have them"
        )
    task = args.slug
    if getattr(args, "pr", None):
        task += " (" + " / ".join(args.pr) + ")"
    return task, ""


def cmd_close(args) -> int:
    """Run the Mind-side close-out for one shipped task."""
    root = ROOT
    slug = safe_name(args.slug)

    date = _parse_date(args.date)
    if date is None:
        print(f"lifecycle close: bad --date {args.date!r}", file=sys.stderr)
        return 1
    body = Path(args.from_file)
    if not body.is_file():
        print(f"lifecycle close: --from-file not found: {body}", file=sys.stderr)
        return 1

    # refusal 1 — the record is already written. Re-running `close` would
    # overwrite a completion record from its --from-file body, which is the one
    # thing in this repo that is not regenerable.
    existing = [p for _, s, p in _all_records() if safe_name(s) == slug]
    dest = complete_bucket(date) / f"{slug}.md"
    if existing or dest.exists():
        where = existing[0] if existing else dest
        print(
            f"lifecycle close: a record for {slug!r} already exists "
            f"({_rel(root, where)}) — this task is closed out; edit the "
            f"record by hand, or pass the right slug",
            file=sys.stderr,
        )
        return 1

    # refusal 2 — nothing to close out.
    prompt, how = close_prompt(root, args.slug, args.prompt)
    if prompt is None:
        extra = f" (--prompt {args.prompt!r} found nothing)" if args.prompt else ""
        print(
            f"lifecycle close: {args.slug!r} resolves to no prompt in "
            f"active/, draft/ or a registry `prompt:`{extra} — nothing to "
            f"close out",
            file=sys.stderr,
        )
        return 1

    rel = _rel(root, prompt)
    registries = close_registries(root, args.slug, prompt, getattr(args, "issue", None))
    task_cell, why = close_shadow_task(args)
    row = None
    actor_cell = None
    if task_cell is not None:
        actor = getattr(args, "actor", None)
        if not actor:
            print(missing_actor_message("lifecycle close"), file=sys.stderr)
            return 1
        try:
            actor_cell, warnings = merge_actor_cell(
                actor, task_pr_refs(task_cell),
                lookup=not getattr(args, "no_gh", False),
            )
        except ValueError as exc:
            print(f"lifecycle close: {exc}", file=sys.stderr)
            return 1
        for w in warnings:
            print(f"lifecycle close: warning — {w}", file=sys.stderr)
        row = (
            "| "
            + " | ".join(
                _shadow_cell(c)
                for c in (
                    args.date,
                    task_cell,
                    SHADOW_TIER,
                    args.gate,
                    args.action,
                    args.stage,
                    actor_cell,
                    getattr(args, "read_by_human", None) or "",
                )
            )
            + " |"
        )

    print(f"close: {args.slug}")
    print(f"  record:   {dest.relative_to(root)}  (folds {rel}, found via {how})")
    print(f"  remove:   {rel}")
    for reg, heading in registries:
        found = "" if safe_name(heading) == slug else " (matched by prompt path or issue)"
        print(f"  registry: {reg} — drop the `## {heading}` entry{found}")
    if not registries:
        print(
            "  registry: no entry in " + "/".join(REGISTRY_FILES) + " — nothing to drop"
        )
    print(f"  index:    {INDEX_MD.relative_to(root)} — regenerated")
    print(f"  shadow:   {row}" if row else f"  shadow:   {why}")
    # queue.md (M2.3): the entry leaves the queue when its work reaches
    # complete/, so its ref never dangles past this close-out.
    queue_md = root / "queue.md"
    queue_new, queue_moved = (None, [])
    if queue_md.is_file():
        queue_new, queue_moved = queue_retire_text(
            queue_md.read_text(encoding="utf-8"), prompt.name,
            f"{dest.relative_to(root).as_posix()} ({args.date})")
    for label in queue_moved:
        print(f"  queue:    queue.md — retire `{label}` to the footer (shipped-as:)")
    # questions.md (M3.5): the task's Open or Deferred questions are moot once
    # its work reaches complete/, and left Open their task: would dangle.
    questions_md = root / "questions.md"
    questions_new, questions_moved = (None, [])
    if questions_md.is_file():
        questions_new, questions_moved = questions_close_text(
            questions_md.read_text(encoding="utf-8"), prompt.name, args.date)
    for qid in questions_moved:
        print(f"  question: questions.md — {qid} to Answered (answer: (task completed))")

    # Every path this close-out writes, in the order above — the explicit list
    # `prompt_sync_push` needs (it commits only the paths it is given).
    log = Path(args.log) if getattr(args, "log", None) else AUTONOMY_LOG
    touched = [
        dest.relative_to(root).as_posix(),
        rel,
        INDEX_MD.relative_to(root).as_posix(),
        *(reg for reg, _ in registries),
        *([_rel(root, log)] if row is not None else []),
        *(["queue.md"] if queue_moved else []),
        *(["questions.md"] if questions_moved else []),
    ]

    if not args.apply:
        print("  (dry run; nothing written — pass --apply)")
        _close_tail(root, args, rel, touched)
        return 0

    rec = _CloseArgs(
        slug=args.slug,
        date=args.date,
        from_file=args.from_file,
        prompt=None,
        prompt_path=prompt,
        apply=True,
        stage=False,
    )
    rc = cmd_record(rec)
    if rc != 0:
        return rc
    # `record` prunes active.md by slug; a row matched by prompt path or
    # issue (#661), and the pointers a task may also hold elsewhere, are this
    # verb's to drop — each by the heading it matched.
    for reg, heading in registries:
        if reg == "active.md" and safe_name(heading) == slug:
            continue
        if _prune_ledger_section(root / reg, heading):
            print(f"{reg}: removed section {safe_name(heading)!r}")

    if queue_moved:
        queue_md.write_text(queue_new, encoding="utf-8")
        print(f"queue.md: retired {', '.join(queue_moved)}")

    if questions_moved:
        questions_md.write_text(questions_new, encoding="utf-8")
        print(f"questions.md: answered {', '.join(questions_moved)} (task completed)")

    if row is not None:
        # The row close printed in its dry run, verbatim — `mergedBy` evidence
        # included — through the same append `shadow-row` uses.
        try:
            updated = shadow_apply(log.read_text(encoding="utf-8"), row)
        except (OSError, ValueError) as exc:
            print(f"shadow-row: {exc}", file=sys.stderr)
        else:
            log.write_text(updated, encoding="utf-8")
            print(row)
            print(shadow_count_line(shadow_rows(updated)))
            print(f"shadow-row: appended to {log}")

    _close_tail(root, args, rel, touched)
    return 0


class _CloseArgs:
    """A stand-in argparse namespace for the verbs `close` composes."""

    def __init__(self, **kw):
        self.__dict__.update(kw)


# What `pyauto-brain intake --apply dashboard` writes (the render rides the
# close-out commit).
DASHBOARD_PAGES = ("dashboard.md", "dashboard.html", "state.json")


def _close_tail(root: Path, args, rel: str, touched: "list[str]") -> None:
    """What `close` will not do for you: repoint the references, render the page,
    commit exactly the paths it touched."""
    refs = close_references(root, args.slug, rel)
    if refs:
        print(
            f"\nrepoint these — {len(refs)} remaining reference(s) to the "
            f"closed task (never rewritten here):"
        )
        for line in refs[:CLOSE_REF_LIMIT]:
            print(f"  - {line}")
        if len(refs) > CLOSE_REF_LIMIT:
            print(f"  … and {len(refs) - CLOSE_REF_LIMIT} more")
    print(f"\nnext (optional): {DASHBOARD_NEXT}")
    print(
        "  close does not render the dashboard — the renderer is the Brain's "
        "and `main` heals the render (dashboard_refresh.yml)."
    )
    print(
        "\ncommit: nothing is staged. Run `lifecycle.py check --paths …`, then "
        "commit exactly these paths (the render's three files included), plus "
        "any file the sweep changed:"
    )
    print(
        f'  prompt_sync_push "complete: {args.slug}" '
        + " ".join(touched + list(DASHBOARD_PAGES))
    )


def main() -> int:
    p = argparse.ArgumentParser(description="PyAutoMind prompt-file lifecycle engine")
    sub = p.add_subparsers(dest="cmd", required=True)

    m = sub.add_parser("move", help="advance active/<name> -> complete/YYYY/MM/")
    m.add_argument("name")
    m.add_argument(
        "--date", help="completion date YYYY-MM-DD (else from the matching record)"
    )
    m.add_argument("--apply", action="store_true")
    m.set_defaults(func=cmd_move)

    r = sub.add_parser(
        "record", help="write one dated record from a completion body (ship_* hook)"
    )
    r.add_argument("slug", help="the task slug for the shipped task")
    r.add_argument("--date", required=True, help="completion date YYYY-MM-DD")
    r.add_argument(
        "--from-file",
        required=True,
        dest="from_file",
        help="path to the rich completion body drafted by the ship skill",
    )
    r.add_argument(
        "--prompt",
        help="the prompt to fold + remove: a repo-relative path or a bare "
        "filename, in active/ or draft/ (default: found from the slug)",
    )
    r.add_argument("--apply", action="store_true")
    r.set_defaults(func=cmd_record)

    cl = sub.add_parser(
        "close",
        help="the Mind-side close-out for one shipped task, as one verb: "
        "record + remove the prompt + drop the registry entry + index "
        "(+ the tier-`glance` shadow row)",
    )
    cl.add_argument("slug", help="the task slug being closed out")
    cl.add_argument("--date", required=True, help="completion date YYYY-MM-DD")
    cl.add_argument(
        "--from-file",
        required=True,
        dest="from_file",
        help="the rich completion body (the record's text above `## Original prompt`)",
    )
    cl.add_argument(
        "--prompt",
        help="the prompt file, when the slug does not name it: a "
        "repo-relative path OR a bare filename (draft/ prompts resolve "
        "too)",
    )
    cl.add_argument(
        "--issue",
        help="the task's issue URL: finds its registry row when the row's "
        "heading is not the slug and its `prompt:` does not name the prompt "
        "(default: the prompt's `Issue:` header)",
    )
    cl.add_argument(
        "--pr",
        nargs="+",
        action="extend",
        default=[],
        metavar="REF",
        help="the PR(s) this task shipped (`Repo#N`), named in the "
        "shadow row's task cell",
    )
    cl.add_argument(
        "--tier",
        help="the task's declared Consequence tier; "
        "only `glance` feeds the shadow window",
    )
    cl.add_argument(
        "--gate",
        help="with --tier glance: the gate cell copied "
        "from the task's ship calibration row",
    )
    cl.add_argument(
        "--action",
        choices=list(SHADOW_ACTIONS),
        help="with --tier glance: what happened to the PR "
        "(`merged-unchanged` at an auto-merge)",
    )
    cl.add_argument(
        "--stage",
        default="1",
        choices=list(SHADOW_STAGES),
        help="the shadow row's protocol stage (default: 1)",
    )
    cl.add_argument(
        "--actor",
        choices=list(MERGE_ACTORS),
        help="REQUIRED with --tier glance (never inferred): who merged — "
        + ACTOR_GUIDE + ". `gh pr view --json mergedBy,mergedAt` adds the evidence",
    )
    cl.add_argument(
        "--read-by-human",
        dest="read_by_human",
        metavar="DATE",
        help="the date the human read the post-merge summary (default: empty)",
    )
    cl.add_argument(
        "--no-gh",
        action="store_true",
        dest="no_gh",
        help=f"skip the mergedBy lookup (also: {NO_GH_ENV}=1)",
    )
    cl.add_argument(
        "--no-shadow-row",
        action="store_true",
        dest="no_shadow_row",
        help="never append a shadow row, whatever the tier",
    )
    cl.add_argument("--log", help="path to autonomy_log.md (default: this repo's)")
    cl.add_argument(
        "--apply",
        action="store_true",
        help="do it (default: dry run — print every step and write nothing)",
    )
    cl.set_defaults(func=cmd_close)

    sr = sub.add_parser(
        "shadow-row",
        help="append one tier-`glance` row to the shadow window in "
        "autonomy_log.md (the /prm close-out hook)",
    )
    sr.add_argument("--date", help="merge date YYYY-MM-DD (default: today, UTC)")
    sr.add_argument(
        "--task",
        required=True,
        help="task slug plus the PR refs, e.g. 'my-task (PyAutoBrain#1 / PR#2)'",
    )
    sr.add_argument(
        "--tier",
        default=SHADOW_TIER,
        help=f"the declared Consequence tier (default: {SHADOW_TIER})",
    )
    sr.add_argument(
        "--gate",
        required=True,
        help="the gate cell, copied from the task's ship "
        "calibration row (tests/smoke/review/heart/witness"
        "[/adversary])",
    )
    sr.add_argument(
        "--action",
        required=True,
        choices=list(SHADOW_ACTIONS),
        help="what happened to the PR",
    )
    sr.add_argument(
        "--stage",
        default="1",
        choices=list(SHADOW_STAGES),
        help="1 = four-leg gate + witness; 2 = plus the "
        "independent-model adversary leg",
    )
    sr.add_argument(
        "--stage2",
        action="store_true",
        help="write to the unattended stage-2 sub-window table instead "
        "(columns: date, task, brief, gate, human action); --tier and --stage "
        "are ignored",
    )
    sr.add_argument("--brief", help="--stage2: the shift's brief slot")
    sr.add_argument(
        "--actor",
        choices=list(MERGE_ACTORS),
        help="REQUIRED (never inferred): who merged — " + ACTOR_GUIDE,
    )
    sr.add_argument(
        "--read-by-human",
        dest="read_by_human",
        metavar="DATE",
        help="the date the human read the post-merge summary (default: empty)",
    )
    sr.add_argument(
        "--no-gh",
        action="store_true",
        dest="no_gh",
        help=f"skip the mergedBy lookup (also: {NO_GH_ENV}=1)",
    )
    sr.add_argument(
        "--apply", action="store_true", help="write the row (default: dry run)"
    )
    sr.add_argument("--log", help="path to autonomy_log.md (default: this repo's)")
    sr.set_defaults(func=cmd_shadow_row)

    rc_ = sub.add_parser(
        "shadow-recount",
        help="print the stage-1 window by merge actor and the historical "
        "recount by completion record (writes nothing)",
    )
    rc_.add_argument("--log", help="path to autonomy_log.md (default: this repo's)")
    rc_.add_argument("-v", "--verbose", action="store_true", help="one line per row")
    rc_.set_defaults(func=cmd_shadow_recount)

    au = sub.add_parser(
        "audit-sample",
        help="draw the seeded 1-in-5 audit sample of the glance window "
        "(counted stage-1 rows, plus stage 2 when present); writes nothing",
    )
    au.add_argument("--seed", type=int, required=True, help="the draw's seed")
    au.add_argument("--rate", type=float, default=AUDIT_RATE,
                    help=f"fraction drawn (default {AUDIT_RATE}: 1 in 5)")
    au.add_argument("--since", metavar="DATE",
                    help="only rows dated on or after DATE (e.g. the last audit)")
    au.add_argument("--log", help="path to autonomy_log.md (default: this repo's)")
    au.set_defaults(func=cmd_audit_sample)

    ix = sub.add_parser(
        "index", help="generate complete/index.md (token-light archive navigation)"
    )
    ix.add_argument("--apply", action="store_true", help="write complete/index.md")
    ix.add_argument(
        "--check", action="store_true", help="fail if index.md is stale (CI)"
    )
    ix.set_defaults(func=cmd_index)

    c = sub.add_parser(
        "check",
        help="drift guard (non-zero exit on drift); --paths scopes it to one "
        "branch's diff",
    )
    c.add_argument(
        "--paths",
        nargs="+",
        action="extend",
        default=[],
        metavar="PATH",
        help="grade only the findings ABOUT these repo-relative paths "
        "(repeatable, or space-separated; a directory covers what is "
        "under it). Everything else is printed as `~ out of scope` and "
        "leaves the exit code alone — this is what lets a ledger branch "
        "be held to its own diff. Without it, nothing changes.",
    )
    c.add_argument(
        "--base",
        metavar="REF",
        help="with --paths: when a registry file (active.md/planned.md/"
        "parked.md) is itself listed, count only the entries this ref's "
        "diff touched. Without it, a listed registry file puts ALL its "
        "entries in scope.",
    )
    c.add_argument(
        "--network",
        nargs="?",
        const="latest",
        metavar="VERSION",
        help="also ask GitHub (gh) which `pending-release:` links a published "
        "release already contains, and warn on each (default VERSION: "
        "latest). Off by default: the check stays offline.",
    )
    c.set_defaults(func=cmd_check)

    cr = sub.add_parser(
        "clear-released",
        help="after a live release: drop the `pending-release:` lines (and "
        "spent `release-gate:` lines) whose PR the release tag contains, "
        "regenerate the dashboard, and drop the GitHub labels "
        "(/review_release step 6; dry run by default)",
    )
    cr.add_argument(
        "--version",
        required=True,
        help="the published version / tag, e.g. 2026.10.4.1, or `latest`",
    )
    cr.add_argument(
        "--apply",
        action="store_true",
        help="delete the Mind lines and regenerate the dashboard (default: dry run)",
    )
    cr.add_argument(
        "--remove-labels",
        action="store_true",
        dest="remove_labels",
        help="run the `gh api -X DELETE .../labels/pending-release` "
        "calls (a GitHub write; default: print them)",
    )
    cr.add_argument(
        "--no-dashboard",
        action="store_true",
        dest="no_dashboard",
        help="with --apply: skip the dashboard regeneration",
    )
    cr.set_defaults(func=cmd_clear_released)

    d = sub.add_parser(
        "dates",
        help="report (or --write to backfill from git) the date on every "
        "registry entry and issued prompt",
    )
    d.add_argument(
        "--write", action="store_true", help="insert the missing date fields in place"
    )
    d.add_argument(
        "--check",
        action="store_true",
        help="non-zero exit when anything is undated (CI)",
    )
    d.set_defaults(func=cmd_dates)

    iss = sub.add_parser(
        "issues",
        help="cross-check registry tracking issues + pr-open PRs against "
        "GitHub (needs gh, or network + optional GITHUB_TOKEN)",
    )
    iss.add_argument(
        "--drafts",
        action="store_true",
        help="also flag draft/ prompts citing a closed issue (advisory)",
    )
    iss.set_defaults(func=cmd_issues)

    o = sub.add_parser("orphans", help="report active/ prompts no registry claims")
    o.set_defaults(func=cmd_orphans)

    e = sub.add_parser(
        "epics",
        help="report (or --retire) epics.md entries whose status is SHIPPED/COMPLETE",
    )
    e.add_argument(
        "--retire",
        action="store_true",
        help="archive the entry text (and a draft/active ledger) and "
        "delete the entry from epics.md",
    )
    e.set_defaults(func=cmd_epics)

    args = p.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
