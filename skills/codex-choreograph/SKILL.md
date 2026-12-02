---
name: codex-choreograph
description: "安排图标、文字、容器的先后与重叠，让观众看懂变化顺序。"
---

# 多元素动效编排

Identify the subject, supporting elements and the stable reference that remains on screen. Draw the dependency chain: move together only if one action has one meaning, overlap related changes, finish exit before removing its anchor. Use a common clock; tie secondary accents to actual visual landmarks, not a fixed delay that can outlive interruption. Test removal, reverse and reduced motion.

For implementation or visible fixes, load codex-page-testing at the start and check the mounted end state. For webpage interaction and visual checks use codex-ego-browser only. If unavailable, report the check as unexecuted; never use another browser by default.

Consult only the resource needed for this case: [RECIPES.md](RECIPES.md).
