---
name: performance-optimization
description: Use when an app or website is slow, resource-heavy, laggy, memory-constrained, or needs measurable performance improvements.
---

# Performance Optimization

## Measure first

1. Define the user-visible performance problem and target metric.
2. Establish a reproducible baseline on representative hardware, data, and network conditions.
3. Profile before optimizing. Identify the dominant bottleneck rather than guessing.
4. Separate startup, rendering, network, CPU, memory, storage, and backend latency.

## Improve the bottleneck

- Prioritize critical rendering and interaction paths.
- Reduce unnecessary work, duplicate requests, and avoidable re-renders.
- Use caching with explicit freshness and invalidation rules.
- Optimize images, fonts, bundles, database queries, and payload sizes.
- Use pagination or streaming for large datasets.
- Move expensive work off the UI thread when the platform supports it.
- Avoid premature complexity and optimizations that make correctness harder.

## Guardrails

- Preserve behavior and accessibility.
- Consider low-end devices, slow networks, and cold starts.
- Avoid unbounded caches, memory leaks, and excessive background work.
- Do not trade security or data integrity for speed.

## Verify

Repeat the same measurements after the change. Report before/after metrics, test conditions, and trade-offs. If no profiler or benchmark was available, state that performance was not quantitatively verified.
