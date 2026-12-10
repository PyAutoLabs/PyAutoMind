## array-in-collection-json-reload
- issue: https://github.com/PyAutoLabs/PyAutoFit/issues/1848
- completed: 2026-12-10
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1849
- merge: human-typed /prm, merge commit aee5e2d3b8; shipped by shift worker 2026-12-10-pm
- tier: glance (declared); shadow row not written at close-out — the /prm close-out worker could not ask the human the merged-unchanged question, so it is appended separately

Summary:
- An `af.Array` inside an `af.Collection` was dropped on `model.json` reload (`to_dict` / `from_dict`, the `paths.save_all` route): reloaded `prior_count` 0 vs 3 built, so `paths` and `identifier` differed.
- Fix: register `"array"` as an autonerves parser type (`autofit/__init__.py`); `Array.from_dict` passes `reference` / `loaded_ids` to every element, so shared priors are created once and the #1809 prior-order restore covers the array's priors.
- Gates at PR-open: `test_prior_order.py` 16 passed (8 fail on main's source, incl. both new tests); serialise/mapper/aggregator/database/paths 1403 passed; targeted smoke 21/21; independent review CLEAN (both halves of the fix needed).
- Not yet released: reaches users with the next PyAutoFit release (the PR carried no `pending-release` label and the row no `pending-release:` line).

## Original prompt

# An af.Array inside a Collection is dropped when the model is reloaded from model.json

Type: bug
Target: PyAutoFit
Repos:
- PyAutoFit
Difficulty: small
Autonomy: supervised
Priority: medium
Status: formalised
Consequence: glance
Witness: `from_dict(json.loads(json.dumps(to_dict(af.Collection(array=af.Array(shape=(3,), prior=af.UniformPrior(lower_limit=0.0, upper_limit=1.0)))))))` has an `array` attribute with 3 priors, the same `paths` and `identifier` as the built model
Unattended: ready
Verified: 2026-12-10 182ec79f (PyAutoFit)
Lane: any

Found 2026-11-26 by the shift worker fixing PyAutoFit#1809 (prior order after reload). On main, `af.Collection(array=af.Array(shape=(3,), prior=af.UniformPrior(lower_limit=0.0, upper_limit=1.0)))` round-tripped through `autonerves.dictable.to_dict` / `from_dict` (the `paths.save_all` route for `model.json`) loses the array: the reloaded Collection has no `array` attribute and `prior_count` 0 (built: 3). The dict carries `"type": "array"`, but `"array"` is not in the parser types `autofit/__init__.py` registers with autonerves, so `ModelObject.from_dict`'s `type_ == "array"` branch is never reached through autonerves. `Array.from_dict` also builds its element priors with a fresh `loaded_ids`, so once it is reached, priors shared with the rest of the model would be duplicated and the #1809 prior-order restore would not see them: pass `loaded_ids` through.

Fix: register `"array"` as a parser type, forward `loaded_ids` in `Array.from_dict`, and add the case to `test_autofit/serialise/test_prior_order.py` (ordered paths, identifier, vector-mapped instances).
