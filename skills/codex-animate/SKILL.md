---
name: codex-animate
description: "写进出场和中断逻辑，选属性、曲线、时长，处理快速反复点击。"
---

# 界面过渡实现

Choose the one change the user needs to notice. Attach the transition to its owning component, not to mount timing. Animate transform/opacity when they describe that change; preserve layout size when text reflows. On reversal, start from the visible position. Keep exit content mounted until its own completion. Try open→close→open, keyboard activation and reduced motion on the mounted page.

For implementation or visible fixes, load codex-page-testing at the start and check the mounted end state. For webpage interaction and visual checks use codex-ego-browser only. If unavailable, report the check as unexecuted; never use another browser by default.

Consult only the resource needed for this case: [RECIPES.md](RECIPES.md).
