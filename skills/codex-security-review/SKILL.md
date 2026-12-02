---
name: codex-security-review
description: "Review owned code, configuration, dependencies and authorization boundaries for defensive hardening; report evidence and remediation."
---

# 防御性安全审查

Identify trust boundaries, sensitive data and enforcement owners. Trace unsafe rendering, token handling, upload validation, policy checks and untrusted external content. Frontend hiding is not authorization: check server-side enforcement separately when authorized.

Use version-matched primary advisories and dependency reachability. Distinguish a pattern hit from a vulnerability, and dev-only exposure from a deployed path. Give severity, affected location, preconditions, a defensive fix and a safe verification approach. Never expose secret values or build exploitation workflows.
