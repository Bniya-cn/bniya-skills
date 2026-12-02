---
name: codex-test-strategy
description: "Pick meaningful tests for logic, contracts, integrated UI and target runtimes. Use when designing a regression or interpreting test results."
---

# 回归与契约测试

Identify what would fail if the implementation were wrong. Prefer a small behavior-level assertion over source-string checks, snapshots alone, or tests that restate the implementation.

Use the actual package-manager scripts. For a bug, demonstrate the old failure and corrected result when feasible without changing the user's checkout. For async work test the relevant sequence: pending, failure/retry, record switching, stale response, cleanup. For persistence, read the changed record back from the authorized environment.

For observable frontend work apply codex-page-testing. Isolated HTTP, component events, browser geometry, simulator behavior and physical devices establish different things. Report the exact level tested; a fixture or unauthorized HTTP response cannot certify backend writes.
