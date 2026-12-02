---
name: codex-fe-ui
description: "把设计稿、截图、品牌约束或界面需求转成页面层级、组件布局和响应式状态；侧重界面怎样被看懂和使用。"
---

# 前端｜页面设计与布局

Find the actual mounted route, nearest existing screen, target viewport and the user's intended action. If implementing or fixing it, load `codex-page-testing` at the start. In a design-only request deliver the composition and states without editing the app. With a supplied Figma design, use `codex-figma-delivery` for the relevant node, scale and assets. Otherwise use `codex-frontend-ui` as the implementation owner. Consult only the matching entry in [capabilities](references/capabilities.md) for a specific design or prototype method.

Lay out the information in reading order before styling: primary action, supporting evidence, secondary actions. Reuse real project components, typography, icons and spacing. Use representative Chinese copy, including a long title, and the relevant empty/loading/error condition. At narrow widths check the actual layout risks: wrapping, tap targets, bottom bars, safe areas, scrolling. Use the project's supported breakpoint(s), not a new layout system.

Return a screen/spec with named states, or implement the requested view; distinguish a static prototype from a live feature. Hand unresolved input behavior to `codex-fe-interact` and real data wiring to `codex-fe-build` only if needed; do not invent business status for a screenshot. For browser visual checks use only `codex-ego-browser`; inspect the mounted page in the reference state after the action ends. If Ego is unavailable or explicitly excluded, report the browser check as 未执行. For a mini program, distinguish native evidence from H5.
