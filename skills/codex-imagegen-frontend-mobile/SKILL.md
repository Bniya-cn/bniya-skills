---
name: codex-imagegen-frontend-mobile
description: "移动端界面概念图。移动界面视觉图生成入口，适合探索画面；生成图不等于可交互页面。"
---

# 移动端界面概念图

When the user requests a raster concept, specify device aspect, safe area, view hierarchy and a representative localized label. Inspect the returned image for readability and affordances; distinguish proposed pixels from tappable UI. Respect generation authorization.

For implementation or a fix, load `codex-page-testing` at the start. Use only `codex-ego-browser` for web operations and visual checks unless the user explicitly specifies otherwise. Review-only means findings, not edits.

Use `codex-imagegen` only for the underlying specialist operation; keep the scope and acceptance above.
