---
name: codex-design-system
description: "项目设计变量与组件规范。规划可复用的设计变量、组件及状态规范；仍要在项目中实现并维护。"
---

# 项目设计变量与组件规范

Inventory the tokens and components the project actually uses. Fill only the requested gap, with semantic role, values, variants and fallback states. Check a real consumer; avoid adding a second design system.

For implementation or a fix, load `codex-page-testing` at the start. Use only `codex-ego-browser` for web operations and visual checks unless the user explicitly specifies otherwise. Review-only means findings, not edits.

Use `codex-design` only for the underlying specialist operation; keep the scope and acceptance above.
