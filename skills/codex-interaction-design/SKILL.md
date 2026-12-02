---
name: codex-interaction-design
description: "交互状态与反馈。规划界面的触发、反馈、状态和恢复，产物偏交互行为设计。"
---

# 交互状态与反馈

Write the event contract as starting state, user input, visible feedback, committed result and cancel/retry result. Cover focus or touch ownership where it changes the flow, and exercise both the happy path and one realistic interruption.

For implementation or a fix, load `codex-page-testing` at the start. Use only `codex-ego-browser` for web operations and visual checks unless the user explicitly specifies otherwise. Review-only means findings, not edits.
