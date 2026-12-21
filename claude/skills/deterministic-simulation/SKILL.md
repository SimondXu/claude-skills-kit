---
name: deterministic-simulation
description: "Design, implement or diagnose replayable interactive simulations, discrete commands, fixed-step motion, collision rejection and input lifecycle. Use for simulation state and tests, not cosmetic UI easing."
---

# Deterministic simulation

Start from the public behavior and existing engine. Identify units, axes, angle sign, pivot, input timing, rounding, legal ranges, collision contact rules and reset state. Separate confirmed behavior from proposed choices.

## Define transitions

Write a short table for the risky commands. Include precondition, candidate state, rejection reason, observable result and completion condition. Explicitly document whether a command is atomic or can stop partway. Resolve conflicting requirements before changing the contract.

- Use one authoritative state. Derive scene transforms, attached objects, camera targets, readouts and enabled actions from it. Keep render interpolation separate from simulation updates.
- For discrete steps prefer bounded integer ticks when appropriate. For continuous dynamics advance by fixed simulation time with a defined backlog policy. Record seed, tick indices, ordered inputs and any external events needed for replay. Avoid promising bitwise equivalence across platforms.
- Compute a candidate before committing an atomic move. Check the full swept shape including attachments, rotation and overhang. An endpoint-only check misses thin obstacles. Use the engine's sweep or a justified conservative bound. Document any approximation and probe its narrowest case.
- For constant curvature, verify the pivot and turning centre with a simple quarter turn and its reverse where allowed. Check angle wrapping, near-zero steering, and local-to-world transforms.
- Reject illegal moves without changing unrelated state. For carried objects preserve the attachment transform until release, then preserve their world pose when the parent moves away.

## Exercise input and recovery

Trace tap, key repeat, held input, key-up, focus loss, overlapping inputs, queue saturation, cancellation and reset during motion. Define who owns each transition. Invalidate stale callbacks after a reset. Make automated demonstrations use the same validation and command path as manual input.

## Verify at two levels

1. **Implementation checks** when authorized. Replay identical commands and timing under different render schedules. Compare checkpoints, invariants and final state with a tolerance justified by units. For a divergence, reduce to the earliest differing command and report both states.
2. **Public checks** for evaluation. Drive documented controls, wait for an observable outcome and verify the resulting position or state. Include invalid, boundary, recovery and reset cases. Do not expose a test-only control or inspect candidate internals.

For example, test an action just below, at and above a limit. Follow a rejected action with a valid action to catch latched errors. End with the exact replay, evidence, first mismatch if any, and remaining uncertainty.
