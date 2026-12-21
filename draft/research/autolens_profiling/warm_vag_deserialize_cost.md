# Warm persistent-cache hits of gradient executables take 11–20 s to deserialize on jax 0.12 CPU

Type: research
Target: autolens_profiling
Repos:
- @autolens_profiling
Themes:
- jax-compile
Difficulty: small
Autonomy: safe
Priority: low
Status: formalised
Consequence: glance
Witness: On an otherwise-idle node (RAL `ral` partition or idle laptop), the warm `value_and_grad` compile of the HST Delaunay and rectangular likelihoods is timed in two fresh processes, with the deserialize share from cProfile. The census README then states whether jax 0.12 CPU deserialization is slower than the 1–4 s warm `vag` figures #93 measured on jax 0.10, giving the numbers.
Review-minutes: 3
Unattended: ready
Lane: any
Filed: 2026-12-21

Found while closing the Delaunay persistent-cache miss (autolens_profiling#564). On
jax 0.12.0.1 the Delaunay miss is gone: process B gets a persistent-cache hit.
But the warm `value_and_grad` "compile" still took 11–20 s, and 15.4 of 15.9 s of it
was `backend.deserialize_executable` (cProfile). The pure-JAX rectangular control
paid the same (11.2 s), so this is not Delaunay-specific. #93 measured 1–4 s warm
`vag` on jax 0.10 for the pure-JAX meshes.

The laptop was under shift load (load average 6–11 on 12 cores), so this may be
load and not a regression. Measure on an idle host before acting.

## Scope

1. Re-time warm `vag` for Delaunay, rectangular and MGE on an idle host, on jax 0.12,
   with the deserialize share (the two-process method in the census README section
   "Delaunay persistent-cache miss — mechanism and resolution").
2. If deserialize is still above about 4 s, compare with jax 0.10 on the same host
   if one can still be built, and look for an upstream XLA:CPU deserialization issue.
3. Record the outcome in the census README.
