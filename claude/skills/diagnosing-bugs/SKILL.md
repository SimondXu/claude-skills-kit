---
name: diagnosing-bugs
description: "Investigate a reported failure, intermittent regression or performance slowdown with a reproducible test and discriminating evidence."
---

# Diagnose a failure

1. Define the first incorrect observable result, the closest known good state, and the smallest repeatable command or interaction. Keep the original repro and remove inputs one at a time. Record environment, seed and timing for flaky cases.
2. Separate setup failures from behavior. For a performance issue establish a baseline on a fixed workload. For nondeterminism count attempts and failures, preserving a failing trace without secrets.
3. Rank plausible causes. For the two strongest, name a probe that would distinguish them. Observe one boundary at a time. Prefer existing traces or a debugger. Add temporary instrumentation only when edits are authorized.
4. Locate the earliest violated invariant. Try a counterexample before concluding. When the request is diagnosis only, stop with evidence, uncertainty and the smallest proposed fix.
5. When fixing, use a failing regression check at the real boundary if feasible. Verify the change with the minimized case and original path. Recheck a related success case. Remove only your temporary instrumentation.

Return trigger, mechanism, evidence, fix status and checks. Label any remaining hypothesis as unconfirmed.
