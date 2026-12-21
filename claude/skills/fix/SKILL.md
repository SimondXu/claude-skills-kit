---
name: fix
description: "Resolve focused lint, formatting or static type failures with existing project tools. Avoid unrelated rewrites."
disable-model-invocation: true
---

# Resolve a tooling failure

Read the project's configured checks and reproduce the reported diagnostic. Identify whether it comes from source, generated output, configuration or a missing dependency. Use the smallest authorized file scope for any automatic fix, and inspect the diff.

Do not weaken checks, install packages, suppress warnings, rewrite unrelated files or run repository-wide formatters implicitly. Re-run the original check, describe unresolved failures and distinguish any existing unrelated issues.
