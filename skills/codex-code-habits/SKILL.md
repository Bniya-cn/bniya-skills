---
name: codex-code-habits
description: "Implement a scoped feature or simplify an affected code path while preserving project patterns, business contracts and unrelated work."
---

# 最小实现与代码习惯

Trace a triggering input to the existing owner of the behavior. Before introducing a file or dependency, find the nearest reusable component, boundary validator, API client and naming pattern. Preserve project-specific exceptions and public signatures.

Keep the fix in the smallest coherent scope. Validate unknown inputs at the ownership boundary; pass the established shape downstream. Keep loading, failure and retry distinct. Do not invent type conversions, limits, fallback data or silent mutation just to make a UI look complete.

Prefer descriptive local flow over general frameworks for one use case. No unrelated cleanup in a bug fix. Inspect the final diff and run a check of the behavior that motivated the change. Separate new errors from reproduced baseline failures.
