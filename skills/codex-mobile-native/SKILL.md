---
name: codex-mobile-native
description: "解决安全区遮挡、点按残留、键盘或视口高度和滚动手感；目标手机仍要实测。"
---

# 移动网页手感优化

Reproduce on the affected viewport and input type. Fix the owning issue: dynamic viewport for full-height panels, safe-area insets for fixed controls, input text size for unwanted zoom, touch-action for competing axes. Avoid disabling browser zoom or page scrolling globally. Distinguish a mobile-sized desktop preview from testing a real device.

For implementation or visible fixes, load codex-page-testing at the start and check the mounted end state. For webpage interaction and visual checks use codex-ego-browser only. If unavailable, report the check as unexecuted; never use another browser by default.

Consult only the resource needed for this case: [technical-notes.md](references/technical-notes.md).
