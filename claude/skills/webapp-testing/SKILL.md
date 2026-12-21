---
name: webapp-testing
description: "Exercise local web UIs with Playwright, capture screenshots, reproduce interaction failures and verify public behavior in a browser. Use project fixtures for graded runs."
---

# Browser verification

Find the project's launch command, test runner, allowed assets, viewport and browser. Reuse provided fixtures. Check the browser and runtime are available before assuming an install is needed. A skill supplies instructions, not dependencies.

## Choose the smallest real path

- Prefer an existing focused test. For a static build without a runner, serve only its public output directory on loopback. An example from that directory is `python3 -m http.server 8123 --bind 127.0.0.1`. Stop only a process you started. Do not serve a repository root containing private files.
- Use a clean context without personal cookies. For offline tasks, enforce the approved network boundary and record attempted external requests. Do not attach to a personal browser.
- [Local example](examples/local_smoke.py) captures a loopback page after a supplied visible label appears. Run its help first. Adapt the completion condition for real tests. The example is a smoke check for trusted local content, not a network sandbox or a grading fixture.

## Probe the interaction

1. Subscribe to page errors and relevant failed requests before navigation. Avoid saving sensitive console text or raw headers. Wait for the documented ready state. A completed navigation alone cannot show that WebGL rendered.
2. Drive the public interface by role, accessible name, key, pointer or documented drag. Confirm an observable change after each action. A pre-existing status may satisfy a wait too early. Pair the wait with a new outcome.
3. Include the main path, one rejection followed by recovery, and reset. Inspect at least one before and after frame when visuals matter. Check for a stale scene behind an updated readout.
4. Capture at the required viewport. Do not substitute a full-page image for a viewport frame. Close the browser context to finalize video. Keep original captures and note which views you actually inspected.

Use project-defined timeouts and observable conditions. Keep display pauses separate from assertions. For black-box evaluation never infer success from source, private state, hidden controls or test-only APIs. Report exact commands, browser, viewport, observed failures, evidence and omissions.
