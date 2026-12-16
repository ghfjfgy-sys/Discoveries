---
name: systematic-debugging
description: Use when facing bugs, failing tests, broken builds, unexpected behavior, integration faults, or performance regressions.
---

# Systematic Debugging

Adapted from the investigation workflow in https://github.com/obra/superpowers/tree/main/skills/systematic-debugging

## Rule

Find and verify the cause before changing code. Do not stack speculative fixes.

## Investigation

1. Capture the exact symptom, error text, reproduction steps, environment, and expected behavior.
2. Reproduce the issue. If it is intermittent, collect repeated observations and identify conditions.
3. Inspect the relevant logs, stack trace, recent diff, dependency changes, configuration, and runtime versions.
4. Trace the data/control flow across component boundaries. Identify where actual behavior first diverges from expected behavior.
5. Compare the failing path with a known-working path.
6. State one falsifiable hypothesis and the evidence supporting it.

## Test the hypothesis

- Change one variable at a time.
- Prefer a minimal diagnostic or regression test.
- Avoid broad refactors while investigating.
- If the hypothesis is disproven, revert the experiment and form a new one.
- If evidence is insufficient, say what is unknown and gather more evidence rather than guessing.

## Fix and verify

1. Fix the root cause at the narrowest responsible layer.
2. Add a regression test when practical.
3. Re-run the reproduction and relevant tests/build.
4. Check for side effects and inspect the final diff.
5. Explain the cause, evidence, fix, and verification honestly.

Never expose secrets while collecting logs. Redact tokens, credentials, personal data, and private environment values.
