- issue: https://github.com/PyAutoLabs/autolens_assistant/issues/202
- completed: 2026-12-02
- workspace-pr: https://github.com/PyAutoLabs/autolens_assistant/pull/203
- summary: The API audit's call-argument check cached `inspect.signature` by `id(obj)`. `resolve()` returns a new bound method for each classmethod lookup, freed straight after, and CPython reuses the id, so one method got another's signature. The release wiki-currency check then reported valid calls as unexpected keyword arguments, a different call each release (#199 SamplesNest.from_table, #200 Mask2D.circular, #201 Imaging.from_fits). The cache is now keyed by the callable itself (holds the object, so its id stays taken; equal bound methods share an entry); unhashable callables or an odd `__eq__` compute without caching. #199–#201 closed as false positives. #197 (autocti-stack report, no call-argument failure) left open for a separate look.
- witness: new test_audit_signature_cache.py fails on main (B.circular got A.from_fits's signature, 5/5) and passes; test_api_gate + new tests 44 passed; `audit_skill_apis.py --scope all` 0 missing, 0 call-argument mismatches over 3 runs. The 9 test_forward_model_consistency.py errors are identical on main (they need autolens==2026.9.27.2 pinned). CI green (boundary, colab-contexts, wiki-currency).
- traps: never key a cache by id() of an object you do not keep alive. Running test_api_gate with PYAUTO_SKIP_API_GATE=1 exported makes its hook tests fail (the hook allows everything).

## Original prompt

# API audit reports false call-argument mismatches: signature cache keyed by id() of transient bound methods

Type: bug
Target: autolens_assistant
Repos:
- autolens_assistant
Difficulty: small
Autonomy: supervised
Priority: high
Status: formalised
Filed: 2026-12-02
Issued: 2026-12-02
Issue: https://github.com/PyAutoLabs/autolens_assistant/issues/202
Consequence: judge
Review-minutes: 15
Unattended: no
Lane: any
Witness: a regression test that resolves two different classmethods in turn (e.g. `al.Mask2D.circular` then `al.Imaging.from_fits`, or two toy classes) and asserts each gets its own signature, failing on the old id()-keyed cache; `audit_skill_apis.py --scope all` reports 0 call-argument mismatches against the installed stack, run several times.

## Original request (human, 2026-12-02)

> Plan the 3 bugs

(From the /health review the same day: the PyAutoHands release wiki-currency check failed.)

## What happened

The PyAutoHands release job `wiki_currency_check / wiki-currency` (autolens) failed at release
2026.12.1.1 (run 46729155652) with:

```
scripts/cosmos_web_ring/fit_cosmos_web_ring.py:124  al.Imaging.from_fits  unexpected keyword argument `psf_path`
scripts/cosmos_web_ring/fit_cosmos_web_ring.py:124  al.Imaging.from_fits  unexpected keyword argument `pixel_scales`
```

Both keywords are in `Imaging.from_fits`, in the source and in the released autoarray
2026.12.1.1 wheel. Earlier releases flagged other real calls, each time a different one:
`af.SamplesNest.from_table` (`filename`, `model`) at 2026.11.27.1 (#199) and `al.Mask2D.circular`
(`shape_native`, `pixel_scales`, `radius`) at 2026.11.28.1 (#200). The 2026.11.30.1 release passed.
Each failure opens a "wiki drift detected" issue in autolens_assistant (#199, #200, #201).
They are false positives. #197 (2026.11.26.1) failed on another check and needs a separate look.

## Root cause

`autoassistant/audit_skill_apis.py:451`:

```python
_signature_cache: dict[int, Optional[inspect.Signature]] = {}

def _signature_of(obj):
    key = id(obj)
    ...
```

`resolve("al.Imaging.from_fits")` returns a bound method, which Python creates fresh on each
attribute access and frees right after. CPython then reuses the same id for the next bound
method, so a later classmethod gets the cached signature of an earlier, unrelated one. Shown
on Python 3.13: `id(A.from_fits) == id(B.circular)` for two toy classes. Which call is hit
depends on allocation order, which is why a different symbol fails each release. Introduced
in 1b51cee (2026-11-12, "check call arguments against installed signatures").

## Fix

Key the cache by something stable: unwrap bound methods (`getattr(obj, "__func__", obj)`) and
keep a strong reference to the cached object (e.g. store `(obj, sig)` so the id cannot be
reused), or drop the cache. Add the regression test above. After merge, close
autolens_assistant #199, #200 and #201 as false positives with a link to the fix; check #197
separately.

## Note

The other assistants (autofit/autogalaxy/autocti) may share this audit module; check for
copies of `_signature_cache` and fix them in step.
