---
name: codex-fe-style
description: "选择或评审页面视觉方向、品牌、字体、颜色和影像。适合风格不明确或多个方向需要比较；已有明确设计稿的实现直接走页面 UI。"
---

# 前端｜页面风格与品牌

Identify the intended reader, the page's action, approved references and existing tokens. For an existing product, begin with the closest approved page. Prefer an explicit hierarchy (product brand → approved design → applicable external reference); do not import a third-party brand or introduce a design system unasked.

For a Figma style-only review use `codex-figma-delivery` to inspect the supplied node or export; stop at findings. Do not enter UI implementation.

Choose one source that resolves the open question: `codex-design-taste-frontend` for expressive showcase/marketing direction, `codex-design` for branded assets or tokens, `codex-ui-ux-pro-max` for a bounded reference search. If the user asks for examples from real products, `codex-awesome-design-md` can supply one relevant local reference. Do not copy a reference into project rules unless the task requires it. Consult just the relevant entry in [capabilities](references/capabilities.md) for a narrower style request.

Deliver a concrete selection: typography hierarchy, palette roles, imagery/material choice and one relevant example such as a heading plus action. Derive values from approved references; mark proposed values as proposals. Compare alternatives only when a real choice remains. In review mode, identify the observed mismatch and its impact. Keep design decisions scoped to the requested page unless shared tokens were explicitly commissioned. Hand the selected constraints to `codex-fe-ui` only if a screen or implementation is also requested.

If this directly changes product UI, load `codex-page-testing` at the start and use only `codex-ego-browser` for browser checks; compare the mounted page in the relevant state to the reference. If Ego is unavailable or the user asks for code only, report the browser check as 未执行. A style brief alone does not need a browser run.
