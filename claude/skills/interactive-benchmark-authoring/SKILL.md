---
name: interactive-benchmark-authoring
description: "Author-only workflow for interactive application benchmark briefs, reference builds, black-box tests, walkthroughs, visual rubrics and final audits. Invoke explicitly with the desired stage. Never load into an evaluated candidate."
disable-model-invocation: true
---

# Interactive benchmark authoring

Use this only in an approved author environment. Follow the requested stage. With no stage, start with read-only discovery and report the next decision. A request for analysis never licenses edits, uploads or submission.

## 1. Inspect

Read the assignment, applicable policy, current authoring guide, starter, provided fixtures, sample schema and runner. Identify what each controls. Cite file locations for protected sections, allowed inputs, runtime dependencies, connectivity, viewport, official commands, grading rules and ownership. Mark missing information and contradictions. Never infer a threshold, trial count or approval from an example.

## 2. Specify

Define the user goal, initial scene, public controls, units, legal actions, errors, completion and recovery. Walk through one feasible success path and one failure path by hand. Preserve mandated output text and protected files. Keep implementation choices, answer keys, tests and private grading notes out of the public brief.

Maintain an author-only coverage table using [the coverage guide](coverage.md). Flag criteria with no public requirement and requirements with no observable evidence. If a requirement is ambiguous, revise the brief with authorization before relying on it for grading.

## 3. Build the reference

Use authorized assets and local dependencies. Record provenance and constraints. Keep the reference, evaluation material and candidate inputs in separate locations as required. Verify a clean build, visible first frame and manual path. Reconcile discrepancies against the specification. Never weaken a check to conceal a reference defect.

## 4. Verify function and visuals

- Use the supplied runner and fixtures. Exercise documented inputs, outcomes, rejection and recovery. Prefer roles, names and visible results. Exclude private state, implementation selectors, test-only shortcuts, exact reference pixels and fixed sleeps for correctness.
- Design a recording path that shows transitions as well as end states. Wait for observable completion. Use display pauses only for viewers. Preserve required cleanup and partial recording handling.
- Make each visual criterion independently judgeable from visible evidence. Use the required schema, weights and neutral questions. Identify where a reviewer can see it in the actual recording. Avoid duplicated penalties and hidden technical requirements.

## 5. Audit

For a review of supplied materials, start with the evidence you have and use the [coverage guide](coverage.md). Return a finding even when tools or the official template are unavailable. Reject checks that require a reference-only shortcut or undocumented property. A substitute action cannot prove that the requested interaction works. Drop unsupported criteria or flag them for a public brief decision. Never invent a tolerance to legitimize an internal assertion. Run additional checks only when within the requested scope.

Rebuild in fresh authorized output directories. Repeat the required checks under the specified conditions. Where allowed, run an unchanged suite against a separate empty or deliberately incomplete output and confirm the failure is meaningful. Inspect network attempts, console errors, evidence, file boundaries and package contents. Check that only approved inputs reach the candidate. Never include author configuration or this kit in evaluated inputs.

Report observed results, missing evidence, untested conditions and unresolved decisions separately. State precisely which official checks remain. Only an authorized evaluation can establish its official outcome.
