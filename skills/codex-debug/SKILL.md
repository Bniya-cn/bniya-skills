---
name: codex-debug
description: "Diagnose a reported regression, bad response, timing issue or rendering discrepancy by tracing the first observable divergence."
---

# 故障定位

Capture the concrete trigger, expected and actual results, environment and a known-good comparison. Preserve one small observation that fails on the bug. Do not start by rewriting the suspect module.

Follow the chain through caller, boundary, response, state and render. Distinguish HTTP status from business success, a preview from persisted data, and a visible symptom from its cause. Compare the same input on both sides, redacting secrets and personal data.

Name the current hypothesis and the observation that would disprove it. Change one factor at a time. After an unexplained failure, gather new evidence instead of blindly retrying. Use repository history read-only or in an isolated checkout; never bisect through someone else's working edits.

Fix the earliest proven cause within scope, repeat the original trigger, then check the nearest likely regression. State what is observed, inferred or still unknown.
