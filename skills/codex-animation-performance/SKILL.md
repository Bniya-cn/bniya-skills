---
name: codex-animation-performance
description: "定位布局、重绘或主线程阻塞，给出或实施针对性优化；需在目标设备测帧。"
---

# 动效掉帧排查

Reproduce the specific animation under its real load. Isolate layout or paint, main-thread scripting and image decode one at a time. Compare one change on the same device, scene, refresh rate and interaction. Restrict temporary compositing hints to the element and interval that actually need them. An FPS estimate from source inspection is not a measurement.

For implementation or visible fixes, load codex-page-testing at the start and check the mounted end state. For webpage interaction and visual checks use codex-ego-browser only. If unavailable, report the check as unexecuted; never use another browser by default.

Consult only the resource needed for this case: [technical-notes.md](references/technical-notes.md).
