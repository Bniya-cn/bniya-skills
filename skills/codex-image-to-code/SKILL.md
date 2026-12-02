---
name: codex-image-to-code
description: "截图还原为组件。把截图中的布局与层级还原成可编辑界面；截图本身不能交代隐藏状态或交互规则。"
---

# 截图还原为组件

Measure the visible hierarchy and major alignment against the supplied screenshot; identify which controls, states and breakpoints the image does not show. Implement reusable native components and inspect an equivalent viewport plus one narrow layout without inventing hidden behavior.

For implementation or a fix, load `codex-page-testing` at the start. Use only `codex-ego-browser` for web operations and visual checks unless the user explicitly specifies otherwise. Review-only means findings, not edits.
