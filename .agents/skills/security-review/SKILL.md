---
name: security-review
description: Use when reviewing authentication, authorization, APIs, data handling, dependencies, deployment configuration, or other security-sensitive code.
---

# Defensive Security Review

Inspired by the public Cloudflare security-audit-skill project: https://github.com/cloudflare/security-audit-skill

## Scope and authorization

- Review only code, systems, and environments the user owns or is authorized to assess.
- Prefer static analysis, dependency review, configuration inspection, and safe tests.
- Do not perform destructive actions, persistence, credential theft, secret extraction, or attacks against third-party infrastructure.
- Never print or commit secrets. Redact sensitive values from findings and logs.

## Review workflow

1. Map trust boundaries, entry points, identities, sensitive data, and privileged operations.
2. Trace authentication and authorization separately. Verify server-side checks for every protected operation.
3. Inspect input validation, output encoding, injection risks, file handling, path traversal, SSRF, unsafe deserialization, and command execution.
4. Review session lifecycle, token storage, password reset, rate limiting, and abuse controls.
5. Inspect dependency versions, lockfiles, build scripts, CI permissions, secret handling, and deployment defaults.
6. Check data minimization, logging, retention, encryption in transit/at rest where relevant, and privacy boundaries.
7. Validate suspected issues with the least invasive reproducible evidence.

## Findings format

For each finding record:
- Title and severity with rationale.
- Affected component and code location.
- Preconditions and realistic impact.
- Evidence and reproducible safe validation.
- Recommended remediation.
- Confidence and any unresolved assumptions.

Do not label a theoretical concern as a confirmed vulnerability. Distinguish confirmed, likely, and informational findings. Avoid severity inflation. A review is not a penetration test unless an authorized test was actually performed.
