---
name: codex-frontend-builder
description: "React 页面组装。面向 React/Next.js 组织组件、状态与性能；仅适用于对应项目，不是 uni-app 的默认实现。"
---

# React 页面组装

Use the existing React/Next stack only if this project already uses it. Locate the route, rendering boundary, shared components and data owner. Wire one user journey, verify loading and a relevant recovery path, and preserve server/client boundaries.

For implementation or a fix, load `codex-page-testing` at the start. Use only `codex-ego-browser` for web operations and visual checks unless the user explicitly specifies otherwise. Review-only means findings, not edits.
