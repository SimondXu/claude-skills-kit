---
name: animate
description: "Implement a purposeful UI transition with interruption, reduced motion and reliable state completion. Use for interface motion only."
disable-model-invocation: true
---

# Implement a transition

Name what changed, what the user needs to follow and what stays fixed. Reuse existing motion tokens and select the smallest movement that communicates the change. Keep layout stable. Prefer transform and opacity for decorative transitions where appropriate.

Handle interruption by starting from the visible state. Clean up listeners and timers on cancellation, reset and unmount. Ensure the final semantic state is correct when duration is zero or the animation never fires a completion event. Verify rapid repeat, reversal, keyboard use and reduced motion. Keep simulation rules independent of decorative timing.
