- issue: https://github.com/PyAutoLabs/PyAutoArray/issues/777
- completed: 2026-12-23
- library-pr: https://github.com/PyAutoLabs/PyAutoArray/pull/778
- summary: joint fits with colour regularization no longer crash when plotting after a JAX fit. The bug is in release 2026.12.23.1; the fix is in the next one.
- also: the null-mode log determinant tolerance of `test__second_source_which_is_not_coupled` is 1e-4, not 1e-5 (condition number 1.4e11; it failed on some CI processors; approved by the human 2026-12-23).

## Original prompt

# Joint fits with colour regularization crash when plotting after a JAX fit

Type: bug
Target: autoarray
Repos:
- PyAutoArray
Themes:
- joint-inversion
Difficulty: small
Autonomy: supervised
Priority: high
Status: formalised
Filed: 2026-12-23
Issued: 2026-12-23

Issue: https://github.com/PyAutoLabs/PyAutoArray/issues/777

`InversionJointGroupCoupled.reconstruction_covariance_matrix` raises `NotImplementedError` when the group holds JAX arrays. `source_colour.png` needs the reconstruction noise map, so any `AnalysisImagingJoint` search with a colour regularization and `use_jax=True` stops at its first visualization. Introduced by PyAutoArray#774, and in release 2026.12.23.1.

Found by the joint-inversion 8c JAX pilot, which stopped in `source_pix[1]` (PyAutoLabs/autolens_inference#93). That PR's JAX legs need this fix.

Tested fix (patch below, against main on 2026-12-23): convert the group's matrices to NumPy, as the single-dataset property already does. The tests in `test_autoarray/inversion/inversion/joint/test_coupled.py` pass, including a new one that the JAX covariance equals NumPy's. With it the whole 8c chain ran on JAX CPU in test mode. The full suite has not been run.

The human let this share PyAutoArray with the two Matern tasks ("Share the repo", 2026-12-23). Neither changes `joint/coupled.py` or its tests.

```diff
diff --git a/autoarray/inversion/inversion/joint/coupled.py b/autoarray/inversion/inversion/joint/coupled.py
index ab35598..def8793 100644
--- a/autoarray/inversion/inversion/joint/coupled.py
+++ b/autoarray/inversion/inversion/joint/coupled.py
@@ -825,20 +825,39 @@ class InversionJointGroupCoupled(InversionJointGroup):
             xp=self._xp,
         ).log_det_regularization_matrix_term
 
+    @property
+    def _numpy_group(self) -> "InversionJointGroupCoupled":
+        """
+        This group with its matrices converted to NumPy, for quantities which are only computed after a fit.
+        """
+        return InversionJointGroupCoupled(
+            curvature_matrix=np.asarray(self.curvature_matrix),
+            data_vector=np.asarray(self.data_vector),
+            regularization_matrix=np.asarray(self._regularization_matrix),
+            linear_obj_list=self.linear_obj_list,
+            coupling_list=[
+                coupling._replace(
+                    coefficient=float(coupling.coefficient),
+                    flux_scales=np.asarray(coupling.flux_scales),
+                )
+                for coupling in self.coupling_list
+            ],
+            settings=self.settings,
+        )
+
     @property
     def reconstruction_covariance_matrix(self) -> np.ndarray:
         """
         The covariance matrix of the reconstruction, the inverse of `F + H + C`.
 
         As for a single dataset, the rows and columns of pixels the solver holds at zero are NaN. See
-        `AbstractInversion.reconstruction_covariance_matrix`. NumPy only.
+        `AbstractInversion.reconstruction_covariance_matrix`. Also as there, it is a post-fit diagnostic computed with
+        NumPy, to which the matrices of a JAX group are converted.
         """
         ids_to_keep = self.solve_ids_to_keep
 
         if self._xp is not np:
-            raise NotImplementedError(
-                "The covariance matrix of a joint inversion with a cross regularization is only available on NumPy."
-            )
+            return self._numpy_group.reconstruction_covariance_matrix
 
         system = (
             self._system
diff --git a/test_autoarray/inversion/inversion/joint/test_coupled.py b/test_autoarray/inversion/inversion/joint/test_coupled.py
index a71bcac..6277e71 100644
--- a/test_autoarray/inversion/inversion/joint/test_coupled.py
+++ b/test_autoarray/inversion/inversion/joint/test_coupled.py
@@ -308,6 +308,24 @@ def test__jax__equals_numpy():
             assert float(term_jax) == pytest.approx(term, rel=1.0e-8, abs=1.0e-8), name
 
 
+@pytest.mark.parametrize("settings", [POSITIVE_NEGATIVE, POSITIVE_ONLY])
+def test__jax__covariance_equals_numpy(settings):
+    """
+    The noise map of a reconstruction is plotted after a fit which used JAX.
+    """
+    pytest.importorskip("jax")
+
+    covariance, covariance_jax = (
+        _joint(settings=settings, xp=xp)
+        .group_inversion_list[0]
+        .reconstruction_covariance_matrix
+        for xp in (np, _jnp())
+    )
+
+    assert isinstance(covariance_jax, np.ndarray)
+    assert covariance_jax == pytest.approx(covariance, rel=1.0e-8, nan_ok=True)
+
+
 # ===================================================================
 # The coupling
 # ===================================================================
```
