---
name: codex-code-review
description: "Review an actual diff or PR for concrete regressions, scope violations, security defects and missing verification. Use for review, not automatic editing."
---

# 代码审查

Establish the base, head and working diff. Read the affected caller and contract before treating an unusual implementation as a defect. Review runtime behavior, bad or empty input, async/race and cleanup, authorization boundaries and visual states only where the change touches them.

Lead with actionable findings: severity, exact file and line, reproducible condition or reasoning, user impact, and the smallest correction. Distinguish defects from product questions and preferences. A claim about missing tests must name the behavior that would otherwise slip through.

If there are no evidenced findings, say so and describe residual risk. Do not invent issues to fill a quota. Run focused non-mutating checks when appropriate. A review request does not authorize mass formatting, fixes, posting comments to people, merge, or deployment.
