---
name: api-design
description: Use when designing or changing REST, GraphQL, RPC, webhook, or service-to-service interfaces.
---

# API Design

## Contract first

1. Identify consumers, use cases, trust boundaries, and compatibility requirements.
2. Define request and response schemas, validation rules, errors, authentication, and authorization.
3. Use consistent naming, resource boundaries, HTTP semantics, and status codes for REST APIs.
4. Document pagination, filtering, sorting, idempotency, rate limits, and versioning where relevant.
5. Define timeouts, retries, cancellation, and duplicate-delivery behavior for distributed operations.

## Reliability and safety

- Validate all untrusted input at the boundary.
- Return structured, actionable errors without leaking stack traces or internal secrets.
- Enforce authorization on the server for every protected resource and operation.
- Make write operations idempotent where retries are expected.
- Avoid breaking changes; use additive evolution and explicit deprecation plans.
- Protect webhook endpoints with signature verification, replay protection, and bounded processing.
- Set sensible payload, query, and execution limits.

## Verification

- Add contract tests for success, validation, authorization, not-found, conflict, and server-error cases.
- Test pagination boundaries and duplicate/retry behavior.
- Keep API documentation and generated schemas synchronized with implementation.
