# MIMIC X Specialist Routing

Use this map to select the smallest useful set of specialist skills. Always start with `mimic-x-core` for substantial work.

| Task signal | Specialist skills | Expected evidence |
|---|---|---|
| Product idea, user journey, feature scope | `product-ui-ux`, `implementation-planning` | User flows, acceptance criteria, prioritized scope |
| New visual interface or redesign | `frontend-design`, `product-ui-ux`, `frontend-engineering` | Responsive states, accessibility review, visual consistency |
| Existing frontend implementation | `frontend-engineering`, `test-driven-development` | Component behavior, lint/tests, build |
| Backend, REST, GraphQL, service integration | `api-design`, `test-driven-development`, `security-review` | Contract, validation, error semantics, API tests |
| Architecture or large feature | `implementation-planning`, relevant domain skills | File plan, trade-offs, staged implementation |
| Bug, failed build, flaky CI | `systematic-debugging`, `repository-quality` | Reproduction, root cause, regression test |
| Unit/integration test work | `test-driven-development` | Failing test first where practical, passing regression suite |
| Browser-based app verification | `webapp-testing`, `frontend-engineering` | Browser flows, console/network observations, screenshots if available |
| Authentication, permissions, data handling | `security-review`, `api-design` | Threat model, least privilege, safe error handling |
| Slow UI, API, startup, or build | `performance-optimization` plus relevant domain skill | Baseline, measured bottleneck, before/after comparison |
| Release, CI, repository cleanup | `repository-quality`, `security-review` | Reproducible workflow, artifact and permission checks |
| Android / native / emulator project | `implementation-planning`, `repository-quality`, `systematic-debugging`, plus UI/security/performance as relevant | Gradle/build logs, unit tests, emulator/device evidence |
| Data / ML / model training | `implementation-planning`, `performance-optimization`, `repository-quality`, `security-review` | Dataset provenance, reproducible config, metrics, checkpoints |

## Routing rules

1. Select one to five specialist skills, not all skills.
2. Add `systematic-debugging` only when investigating a concrete failure or uncertain behavior.
3. Add `security-review` whenever secrets, authentication, permissions, untrusted input, network exposure, or sensitive data are involved.
4. Add `performance-optimization` only with a measurable performance goal or observed bottleneck.
5. Add `webapp-testing` for browser/E2E behavior; do not pretend it tests native Android or iOS.
6. Keep verification matched to the actual platform. A successful compile does not prove runtime behavior.
7. If a specialist skill is absent, use the core workflow and state that the specialized reference was unavailable.
