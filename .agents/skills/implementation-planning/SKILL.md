---
name: implementation-planning
description: Use before multi-file features, architectural changes, migrations, complex bug fixes, or work with significant dependencies.
---

# Implementation Planning

Informed by the planning discipline in https://github.com/obra/superpowers/tree/main/skills/writing-plans

## Plan before editing

1. Restate the outcome and acceptance criteria.
2. Inspect the repository and map the files, components, services, and interfaces likely to change.
3. Identify constraints: supported platforms, versions, performance, security, compatibility, and deployment.
4. Break work into small, reviewable tasks with explicit outputs.
5. Define how each task will be verified.
6. Identify risks, unknowns, and reversible decisions.

## Good task design

Each task should:
- Have a clear purpose and bounded scope.
- Name the likely files or modules involved.
- Define inputs, outputs, and interface changes.
- Include tests or another observable verification method.
- Avoid speculative abstractions and unrelated cleanup.

## Keep the plan useful

- Scale detail to risk; do not write a novel for a one-line change.
- Separate independent work streams only when they can be reviewed and tested independently.
- Preserve established project conventions.
- Ask for clarification only when a missing decision materially changes the architecture or user outcome.

## Execution

Update the plan when evidence changes it. Complete tasks in dependency order, verify each meaningful milestone, and report deviations. Do not claim that a plan is an implementation.
