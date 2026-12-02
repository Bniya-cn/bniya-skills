---
name: codex-ui-styling
description: "界面排版与样式。处理组件与页面的视觉样式，着重字体、色彩、边框、间距及响应式表现。"
---

# 界面排版与样式

Resolve visual choices through existing tokens, then adjust typography, spacing, border and alignment at the component boundary. Inspect a long localized label and one small viewport; preserve behavior and neighboring controls.

For implementation or a fix, load `codex-page-testing` at the start. Use only `codex-ego-browser` for web operations and visual checks unless the user explicitly specifies otherwise. Review-only means findings, not edits.

Use `codex-frontend-ui` only for the underlying specialist operation; keep the scope and acceptance above.
