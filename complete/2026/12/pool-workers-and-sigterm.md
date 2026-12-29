- completed: 2026-12-29
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1915
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/670 (follow-up)
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1915

Merged on the human's command in chat.

- **Order:** the prompt was blocked by PyAutoFit#1892, which is still open. The human asked to start anyway. The two now conflict where the pool of Nautilus is made; the pull request says how to resolve it.
- **Hang on a likelihood error:** workers kept the Python SIGTERM handler of the fit and could miss the SIGTERM of `Pool.terminate`. Every process forked during a fit now gets back the handlers from before the fit (`os.register_at_fork`).
- **Workers left behind:** an exit while a pool was made left its workers. It is now held until the fit can stop the pool (`signals.exit_held`).
- **Nautilus on SIGTERM to the process group:** a killed worker could hold a lock of the pool. The pool of Nautilus is now a `WatchedPool`, as those of Dynesty and Zeus.
- **Evidence, `main` against the fix:** Nautilus hung on a likelihood error in 5 of 114 fits against 0 of 258; workers were left in 13 of 81 against 0 of 79; Nautilus hung on SIGTERM to the group mid-fit in 6 of 6 against 0 of 16. With the fix no fit of Dynesty (209), Emcee (213) or Zeus (203) hung on a likelihood error.
- **Left:** Nautilus waits forever for an exception which cannot be unpickled: `draft/bug/autofit/a_nautilus_fit_on_several_cores_waits.md`.
- **Review:** by a separate agent, twice. It found the hang on SIGTERM to the group.

## Original prompt

# Pool workers inherit the fit's SIGTERM handler, so a pooled fit…

Type: bug
Target: PyAutoFit
Repos:
- PyAutoFit
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Blocked-by: PyAutoFit#1892
Consequence: judge
Witness: a pooled fit whose likelihood raises exits instead of hanging in 200 of 200 runs for each pooled search (Nautilus, Dynesty, Emcee, Zeus), and a unit test shows that a pool worker has the default SIGTERM action while the parent keeps the status handler.
Review-minutes: 9
Unattended: ready
Lane: any

Pool workers inherit the fit's SIGTERM handler, so a pooled fit can hang when it is stopped

`autofit/non_linear/status/signals.py` installs a Python SIGTERM handler in the main process so that a stopped fit saves its checkpoint. A forked pool worker inherits it. A worker only runs a Python handler between bytecodes, so `Pool.terminate` can miss a worker, and the parent then blocks for ever in `join` instead of raising or exiting.

## Evidence

- Nautilus on main: 1 of 40 runs hung, using fits whose likelihood raises. PyAutoFit#1892 restores the default SIGTERM action in Nautilus's own workers: 0 of 60 hung with it.
- The other pooled searches inherit the same handler. That they hang is inferred from the shared code and has not been measured. Reproduce it first.

- SIGTERM while a pool is being made (inside `Pool.__init__`) can leave worker processes behind, although the fit exits with 143. When the signal was sent there on purpose, it happened in 30 of 38 fits on `main` and in 32 of 39 with PyAutoFit#1914 (review of that pull request, 2026-12-29).

## Suggested fix

Fix it once in `status/signals.py` rather than per search, for example by restoring the default action in a forked child with `os.register_at_fork`. The module docstring says a worker passes the signal on "so workers behave exactly as they did without a status record", so update that too. Then remove the Nautilus-only version from PyAutoFit#1892.

Check that a child process which should handle SIGTERM itself, such as a nested fit started by a grid search, still works. The hang is rare, so a small number of clean runs proves little.

Start after PyAutoFit#1892 merges.

<!-- formalised by the Intake (Conception) Agent on 2026-12-22 from file:/tmp/claude-0/s/385619322880/scratchpad/intake/sigterm.txt -->
