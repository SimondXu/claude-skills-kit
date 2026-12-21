---
name: codebase-design
description: "Plan module boundaries and ownership for a proposed change. Use when responsibilities or shared interfaces are unclear."
disable-model-invocation: true
---

# Establish boundaries

Trace one concrete operation from input through state, effects and output. Mark who owns each mutable value. Identify where a change currently requires updating the same rule twice. Keep the current structure if a narrow fix suffices.

For a needed boundary, describe the caller, stable contract, error behavior and test seam. Compare cost with the existing approach. Assign shared interfaces to one owner and list safe parallel work only after the interface is settled. Provide the smallest migration sequence and compatibility checks. Do not refactor during a design review.
