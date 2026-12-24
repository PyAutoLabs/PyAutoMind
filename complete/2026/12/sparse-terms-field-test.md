# Every SparseTerms field survives saving and reloading

Merged PyAutoGalaxy#917 at 3d549886. Closes PyAutoGalaxy#914.
A test takes the field names from the dataclass, saves and reloads them through dataset.fits, and compares value and type. A new field fails it until it is saved, or listed as not saved with a reason. Dropping each stored field in turn from the reader and the writer was caught. No field is lost today.

- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/917

## Original prompt

# Test that no `SparseTerms` field is silently lost on reload

Type: test
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Issued: 2026-12-24
Issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/914
Consequence: judge
Witness: Adding a field to `aa.SparseTerms` without saving it, or listing it as deliberately not saved, fails a named test. Removing any one saved field from the reader or the writer fails it too.
Review-minutes: 9
Unattended: ready
Lane: any

An array-free interferometer fit stores its `aa.SparseTerms` in `dataset.fits`. `interferometer_hdu_list_from` (`autogalaxy/interferometer/model/analysis.py`) writes the fields and `_sparse_terms_from` (`autogalaxy/aggregator/interferometer/interferometer.py`) reads them back. Each lists the fields by hand, and nothing notices one that is left out.

That has lost two fields silently. The phase centre was dropped until PyAutoGalaxy 6c6c8755, so reloaded shifted terms summed with unshifted ones. The mask fingerprint was dropped until 3119bdb2, so a reload skipped the masked-pixel check.

## What to add

One test in `test_autogalaxy/interferometer/model/test_analysis_interferometer.py`:

- Take the field names from `dataclasses.fields(aa.SparseTerms)`, not from a list in the test.
- Build terms in which every field is set to a value that is not `None` and not its default. Fail if a new field has no such value.
- Save, reload through a real file and compare every field in value and type.
- Keep a short list of fields deliberately not saved, each with a reason. It is empty today. Fail if it names a field that no longer exists.

On 2026-12-24 all 18 fields were accounted for by reading the code: 11 stored as themselves, 4 through the optional fine grids, and `shape_native`, `pixel_scales` and `origin` rebuilt from the real-space mask. So the test should pass at once. If it does not, that is a separate bug: report it, do not widen this task.

## Boundaries

- Test only. No change to the file format, the reader or the writer.
- `SparseTerms` lives in PyAutoArray, so a field added there fails this test in PyAutoGalaxy. That is the point: the failure message should name the field and both functions.
- Prove it works by removing one field from the reader, then from the writer, and showing the failure. Do not commit those edits.

## Origin

A Remodelling (architecture orchestrator) review suggested this beside a table of the saved fields. On 2026-12-24 the human deferred the table and asked for the test: "yes approve the constructors, defer the table, file the test".

<!-- formalised by the Intake (Conception) Agent on 2026-12-24 from file:/tmp/claude-0/s/849531692707/scratchpad/sparse_test.md -->
