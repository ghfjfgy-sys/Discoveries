---
name: test-driven-development
description: Use when implementing features, fixing bugs, changing business logic, or adding regression coverage.
---

# Test-Driven Development

Inspired by the Red-Green-Refactor practice in https://github.com/obra/superpowers/tree/main/skills/test-driven-development

## Core cycle

1. **Red:** Write one focused test that describes the desired behavior.
2. Run it and confirm it fails for the intended reason. A syntax error or broken test setup is not a meaningful red result.
3. **Green:** Implement the smallest change that makes the test pass.
4. Run the focused test and then the relevant broader suite.
5. **Refactor:** Improve names and structure without changing behavior; keep tests green.
6. Repeat for the next behavior.

## Test quality

- Test observable behavior and public contracts, not private implementation details.
- Use realistic inputs and assert meaningful outcomes.
- Cover boundaries, invalid input, failure paths, and regression cases.
- Prefer real collaborators where practical; mock only boundaries that are expensive, nondeterministic, or external.
- Keep tests independent, deterministic, and readable.
- Avoid tests that merely mirror the implementation or assert that a mock was called without checking user-visible behavior.

## When strict test-first is impractical

For exploratory work, UI prototyping, hardware integration, or legacy code without a viable harness, first record the manual reproduction and expected result. Add the smallest automated regression test that the environment can support. State what could not be automated.

## Completion gate

Do not report a test as passing unless it was run and its result observed. Report the exact commands and distinguish focused tests from the full suite. Do not silently omit known failures.
