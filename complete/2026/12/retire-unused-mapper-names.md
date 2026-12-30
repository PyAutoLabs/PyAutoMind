- completed: 2026-12-30
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1920
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1920

From the second Digestion (software waste orchestrator) inspection. Merged on the human's command in chat ("Prm").

- **Deprecated:** 18 names in `autofit/mapper` keep working and give a `FutureWarning`. The pull request lists each one and what to use instead.
- **Removed:** `is_only_model`, `has_latent_parameters`, `lparam_shapes`, `_prior_owner_and_leaf_names`, `_new_for_base_message` and `MockDeferredClass`.
- **Refuses now:** `RectVariableOperator.update` raises `NotImplementedError`. Its base class requires the method.
- **Not checked:** the private repositories ECLIPSE_lens_catalogue, euclid_assistant and pyauto_results_site were not searched by this session. A call there to a removed name would now fail.
- **Still open:** taking the 18 deprecated names out needs its own approval.

## Original prompt

# Deprecate 18 unused PyAutoFit mapper names and remove seven pieces of unused code

Type: refactor
Target: autofit
Repos:
- PyAutoFit
Difficulty: small
Autonomy: human-required
Priority: normal
Status: formalised
Consequence: judge
Witness: test_autofit passes, and no PyAuto library gives one of the new FutureWarnings by itself.
Unattended: never
Lane: any

The second Digestion (software waste orchestrator) inspection found these, and the human
decided on them in chat on 2026-12-30. The change is written and tested on the PyAutoFit
branch `claude/vigilant-einstein-2qv0zs`: https://github.com/PyAutoLabs/PyAutoFit/pull/1920.

## Deprecate: "1 yes"

Each keeps working and gives a `FutureWarning` that says what to use. Removing them later
needs its own approval. `QROperator.ldiv` gives wrong answers, and its warning says so.

Digestion-finding: PyAutoFit:autofit/mapper/operator.py::QROperator
Digestion-approval: b93208ee1f4a

Digestion-finding: PyAutoFit:autofit/mapper/model_object.py::ModelObject.component_number
Digestion-approval: 4b03de85262e

Digestion-finding: PyAutoFit:autofit/mapper/operator.py::MatrixOperator.from_operator
Digestion-approval: 1d24268213af

Digestion-finding: PyAutoFit:autofit/mapper/prior_model/abstract.py::AbstractPriorModel.path_for_object
Digestion-approval: 8704c641f59b

Digestion-finding: PyAutoFit:autofit/mapper/prior_model/abstract.py::AbstractPriorModel.paths_formatted
Digestion-approval: baa63ba53f6c

Digestion-finding: PyAutoFit:autofit/mapper/prior_model/abstract.py::AbstractPriorModel.set_item_at_path
Digestion-approval: 4f85159c5441

Digestion-finding: PyAutoFit:autofit/mapper/variable.py::broadcast_plates
Digestion-approval: 148af7a7712d

Digestion-finding: PyAutoFit:autofit/mapper/variable_operator.py::VariableFullOperator.from_optresult
Digestion-approval: 56154e84b390

Digestion-finding: PyAutoFit:autofit/mapper/model_mapper.py::ModelMapper.prior_prior_model_dict
Digestion-approval: bb7cf6c32bc1

Digestion-finding: PyAutoFit:autofit/mapper/operator.py::LinearOperator.transform_bounds
Digestion-approval: f64c76a517e8

Digestion-finding: PyAutoFit:autofit/mapper/prior_model/abstract.py::AbstractPriorModel.random_unit_vector_within_limits
Digestion-approval: f0675d127fb7

## Deprecate: "2 no" (nobody plans to use these Laplace methods)

Digestion-finding: PyAutoFit:autofit/mapper/variable_operator.py::VariableFullOperator.from_blocks
Digestion-approval: 0cf4cd1c64d2

Digestion-finding: PyAutoFit:autofit/mapper/variable_operator.py::VariableOperator.from_covariances
Digestion-approval: f233a0e80e19

Digestion-finding: PyAutoFit:autofit/mapper/variable_operator.py::VariableOperator.from_pos_definite
Digestion-approval: d7a37d9e1b51

Digestion-finding: PyAutoFit:autofit/mapper/variable_operator.py::VariableOperator.from_scales
Digestion-approval: 8851bbf861bd

Digestion-finding: PyAutoFit:autofit/mapper/operator.py::MatrixOperator.to_diagonal
Digestion-approval: 5d97177d9e18

## Deprecate: "3 I do not" (run a pipeline from 2021 or earlier)

`transfer_classes` gives no warning of its own, because only `copy_with_fixed_priors` calls it.

Digestion-finding: PyAutoFit:autofit/mapper/prior_model/abstract.py::transfer_classes
Digestion-approval: 78298386c49b

Digestion-finding: PyAutoFit:autofit/mapper/prior_model/abstract.py::AbstractPriorModel.copy_with_fixed_priors
Digestion-approval: b858c31f7acd

## Remove: "4 remove them", "5 yes" and "6 remove it"

- 4: `is_only_model` and `has_latent_parameters`. Both are public. Digestion recommended a
  warning first and the human chose to remove them.
- 5: `lparam_shapes`, `_prior_owner_and_leaf_names` and `_new_for_base_message`.
- 6: `MockDeferredClass`, with its line in `autofit/mock.py` and its test settings.

The human's words above are the approval. Digestion's ledger has a ruling for each, with
`remove` as the change the human chose.

## Simplify: "7 remove it"

`RectVariableOperator.update` was broken and never called. Its base class requires the
method, so the broken code goes and a `NotImplementedError` takes its place.

Digestion-finding: PyAutoFit:copy:aafe16ac9050
Digestion-approval: 990cb7711d83

## Before merging

- Three private repositories were not searched: ECLIPSE_lens_catalogue, euclid_assistant and
  pyauto_results_site. Search them for the names under "Remove".
- A human merges the PR.
- Then run `pyauto-brain digestion result "<id>" shipped <PR URL> --write` for each of
  the 25 findings.
