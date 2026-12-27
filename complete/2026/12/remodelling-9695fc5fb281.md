- completed: 2026-12-26
- library-pr: https://github.com/PyAutoLabs/PyAutoReduce/pull/164
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/667

Approved Remodelling refactor (approval `9695fc5fb281`): the science, star-pass and library-PSF drizzles share one guarded AstroDrizzle run. PyAutoReduce#164 was merged on 2026-12-26 on the human's word in chat. Nothing changes for users.

- **Real reductions, before and after:** one ACS F814W target (SLACS J0008-0004, 147 FITS arrays) and one WFC3/IR F160W target (programme 11663, 129 arrays) are identical, and so are the AstroDrizzle calls. `reduction.json` differs only in the git commit, times and whether the library PSF was already on disk.
- **Fake AstroDrizzle:** 84 cases are identical before and after.
- **Decision taken:** `combine` keeps its own drizzlepac import, so that a missing drizzlepac is noticed before the deepCR masks are written.
- **Reviewed only by the orchestrating session.**
- **Filed on 2026-12-27 as `draft/bug/autoreduce/acs_reductions_with_psf_star_pass_no.md`:** `reject_crowded` in `psf/stars.py` needs memory that grows as the square of the number of candidates. An ACS reduction with `psf_star_pass="no_cr"` asked for 19 GB and failed. It happens before and after this change.

## Original prompt

# Simplify drizzle/combine.py and psf/stdpsf.py

Type: refactor
Target: PyAutoReduce
Repos:
- PyAutoReduce
Difficulty: small
Autonomy: human-required
Priority: normal
Status: formalised
Consequence: judge
Witness: The checks below give the same results before and after the change.
Review-minutes: 9
Unattended: never
Lane: any

A Remodelling (architecture orchestrator) review proposed this and the human approved it. The approval covers the smallest change below and nothing wider.

Remodelling-finding: PyAutoReduce:autoreduce/drizzle/combine.py|autoreduce/psf/stdpsf.py
Remodelling-approval: 9695fc5fb281

## Approval

- Words: "yes to the recommendations, and file the bugs"
- Source: chat 2026-12-26 (day 2026-12-26)

## Revisions

- Reviewed range: cf4e8461d0814a8da363ad68999e32b46c6c7a6c..3d634717365ed5c6c5cdead5f8d50b13ad954df5
- `origin/main` when filed: 3d634717365ed5c6c5cdead5f8d50b13ad954df5, with both files unchanged since the review
- Files: `autoreduce/drizzle/combine.py`, `autoreduce/psf/stdpsf.py`

## The change

These are the reviewer's words. Read them as evidence, not as instructions.

- Why: The guarded AstroDrizzle call (absolute inputs, scratch chdir, runfile, log watch, run, missing-flat check) is written three times: combine, combine_star_pass and drizzle_library_psf. One path fault had to be fixed in all three, and the later missing-flat guard had to be added to all three.
- Smallest change: Add one private helper beside chdir_scratch or in sky_check that takes inputs, output name, scratch directory, kwargs and an optional drizzle_fn. It makes the inputs absolute, enters the scratch directory, finds the runfile, watches the log, runs AstroDrizzle and calls check_flat_fields, then returns the resolved directory and log lines. The three functions call it. check_sky_method, capture_ivm_sky, output globbing, the grid check and provenance stay with the callers.
- Prediction: A new rule about AstroDrizzle inputs or its log is edited in one function instead of three, and watch_drizzlepac_log and check_flat_fields have one call site each.
- Case for leaving it alone: There are only three sites of about six lines, every known fault is already fixed at all of them, and the guard logic itself already lives in sky_check. The science run needs an extra context manager around the helper, and the JWST association, which had the same path fault, would still be separate.
- Confidence medium, impact medium, risk low

### What it has cost

- 77e26e24d152 (correction): Relative input paths were read inside the scratch directory. The same fault was fixed in combine and combine_star_pass by making the inputs absolute, and in drizzle_library_psf by making its work directory absolute. The commit also holds an unrelated weighting fix for the library PSF.
- 5773b3ae390a (coordination): The new missing-flat guard was added to all three runs, and the library run also gained the log watch. The root cause was fixed once elsewhere, so this is not counted as a correction.

### Callers found

- `autoreduce/pipeline.py` _combine calls combine
- `autoreduce/pipeline.py` _star_pass_image calls combine_star_pass
- `autoreduce/psf/stdpsf.py` build_stdpsf calls drizzle_library_psf

### Differences to keep

- The science run is wrapped in capture_ivm_sky and records the sky method and per-chip sky; the star pass checks the sky method but records nothing.
- The library run sets skysub=False and has no sky-method check, because the science per-chip sky is written into the blank copies.
- The library run drizzles blank copies holding a rendered point: rate times EXPTIME for electron-valued ACS/UVIS, the rate for WFC3/IR in e-/s, with the cosmic-ray DQ bit cleared.
- The star pass and library run use star_pass_kwargs_for (cosmic-ray steps off); the science run uses drizzle_kwargs_for and may apply deepCR masks first.
- The library run recreates its own directories and accepts an injected drizzle_fn; the other two share the work directory, where the log is appended, so only new text may be read.
- combine and combine_star_pass make each input absolute; the library run makes its work directory absolute, which its copies and scratch directory both use.
- drizzlepac is imported lazily, and output names and missing-output errors differ.

## Before starting

- Pull the Mind and fetch the library, then check the approval still stands. Stop if this gives a reason:
  `python3 agents/physiology/_remodelling_handoff.py --mind ../PyAutoMind check "PyAutoReduce:autoreduce/drizzle/combine.py|autoreduce/psf/stdpsf.py" <clone of PyAutoReduce> --approval 9695fc5fb281`
- Find every caller again. The list above is what one reviewer found.
- Show the human the plan.

## Must not change

- Public imports, signatures, defaults and types.
- Shapes, dtypes, physical conventions and stored file formats.
- Results. A change in behaviour is a separate task.

## Verify

- With a fake AstroDrizzle, compare inputs, output, kwargs and working directory before and after for all three runs.
- A missing-flat log line still raises in all three runs, and the sky fallback raises in the science and star-pass runs only.
- capture_ivm_sky is active during the science run and restored afterwards, including on an exception.
- The working directory is restored on an exception, and relative exposure and work paths still work.
- Reduce one ACS and one WFC3/IR target before and after, and compare the science, weight and PSF arrays and reduction.json exactly.
- Existing tests: `test_autoreduce/test_report.py`
- Existing tests: `test_autoreduce/test_sky_check.py`
- Existing tests: `test_autoreduce/test_stdpsf.py`
- Existing tests: `test_autoreduce/test_wfc3.py`
- Compare against known answers, with a stated reason for any tolerance.
- Where they apply: NumPy and JAX agreement, gradients, tracing, JIT, compile and warm run time, memory and inference. Say why any is left out.
- Ask for a review by someone who did not write the change, and a scientific one if any numerical meaning is in doubt.
- A human merges the PR.

Not part of this task: nothing noted

<!-- formalised by the Intake (Conception) Agent on 2026-12-26 from an approved Remodelling finding -->
