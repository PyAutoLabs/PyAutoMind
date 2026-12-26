- completed: 2026-12-26
- issue: https://github.com/PyAutoLabs/PyAutoFit/issues/1879
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1900 (merged d73d2c41a8)
- library-pr: https://github.com/PyAutoLabs/PyAutoNerves/pull/231 (merged 9034df311d)
- approved: merged on the human's `/prm` in chat
- answered: Q65, option (b)
- summary: the environment override itself was fixed earlier by PyAutoNerves#223. PyAutoFit#1900 adds the test that was still missing: in a fresh process, `JAX_ENABLE_X64=0` or `False` gives 32-bit JAX after `import autofit`, and unset gives 64-bit.
- also changed: PyAutoNerves#231 turns 64-bit on even when `jax` was imported first (ruled in chat, shift digest PyAutoMind#666, question 3). `X64_WARNING` and `X64_REQUIRED_MESSAGE` said otherwise, so PyAutoFit#1900 corrects both.
- witness: the text matches the behaviour and a test checks it. The `local_jax_cpu_fp32` half (`device.x64` False) was seen by the 2026-12-18-am shift worker and not run again here.
- not done: option (c), an autofit_inference README note on 32-bit legs before PyAutoNerves#223, was not chosen.

## Original prompt

# `JAX_ENABLE_X64=False` is overridden to True, so the fp32 inference leg runs fp64 and the preflight's x64 warning is wrong

Type: bug
Target: PyAutoNerves
Repos:
- PyAutoFit
- autofit_inference
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: an `autofit_inference` `local_jax_cpu_fp32` row records `device.x64` False; the `preflight.py` `X64_WARNING` text matches the behaviour that actually ships, checked by a test.
Unattended: ready
Verified: 2026-12-18 81c63178 (PyAutoFit), 9df7b749 (PyAutoNerves), 91769899 (autofit_inference)
Lane: any
Filed: 2026-10-08

**Narrowed 2026-11-23:** defect 1 (the Nerves override) is FIXED by PyAutoNerves#223 (likelihood-lifecycle 5A, record `complete/2026/11/likelihood-lifecycle-p5a-nerves.md`): `JAX_ENABLE_X64=False|0` is now respected, and unset still forces x64. What remains is the PyAutoFit `preflight.py` `X64_WARNING` text, plus checking that an autofit_inference `local_jax_cpu_fp32` row records `device.x64` False. Both need a release carrying #223 (or a source checkout of Nerves main).

Found by the A3b witness (PyAutoFit#1678 / PR #1681, record `complete/2026/10/search-ext-a3b-nss-preflight.md`). Two linked defects come from one root cause.

**1. Nerves overrides an explicit opt-out.** In `autonerves/jax_wrapper.py:88-97`:

    jax_enable_x64 = os.environ.get("JAX_ENABLE_X64")
    if jax_enable_x64 is None:
        jax_enable_x64 = False
    elif isinstance(jax_enable_x64, str):
        jax_enable_x64 = jax_enable_x64.lower() == "true"
    if not jax_enable_x64:
        os.environ["JAX_ENABLE_X64"] = "True"

   Any value other than `"true"` is treated the same as "unset", so x64 is forced on. That includes an explicit `False` or `0`. A user cannot opt out of fp64 through the environment.

**2. The fp32 inference leg is really fp64.**
   - `autofit_inference/_autofit_inference_cli.py:193` sets `{"JAX_ENABLE_X64": "False" if precision == "fp32" else "True"}`.
   - Nerves then turns that back on, so `local_jax_cpu_fp32` rows record `device.x64` True.
   - No fp32 leg has ever measured fp32, and any fp32 row already ingested by PyAutoInsight is mislabelled.

**3. The preflight warning describes the wrong behaviour.** In PyAutoFit, `autofit/non_linear/search/preflight.py:65` (`X64_WARNING`) says "setting JAX_ENABLE_X64=0 leaves it off". Today that is false.

**Why it matters:**
- fp32 vs fp64 is a declared axis of the inference protocol, and its results are currently fiction.
- The A3b x64 check (`requires_fp64`) can only be exercised by importing jax first.
- The user-facing warning gives advice that does not work.

**Suggested fix direction:**
- In Nerves, force x64 only when the variable is unset. Respect an explicit false value (`false`/`0`/`no`/`off`).
- Then align the PyAutoFit warning text with the fixed behaviour.
- Mark or invalidate the existing `*_fp32` rows in `autofit_inference` (and their Insight ingest) instead of silently re-running over them.

**Completion criterion:** the Witness above, plus a note in the `autofit_inference` README or catalogue saying that fp32 rows before the fix were fp64.

## Answers from the human
- Q65 (2026-12-18, shift 2026-12-18-am question on PyAutoFit#1879): (b) One small PyAutoFit PR adding a subprocess test that pins the behaviour X64_WARNING describes: JAX_ENABLE_X64=0 gives x64 off after import autofit; unset gives x64 on. https://github.com/PyAutoLabs/PyAutoFit/issues/1879#issuecomment-7838675542
