---
name: codex-ui-from-screenshot
description: "截图局部改版预览。Gemini 专用：根据一张截图加一句修改意见实现界面变化，交回可点击的演示。"
---

# 截图局部改版预览

Keep the source screenshot and requested delta side by side. Implement only the changed region and the interactions needed to inspect it, provide a runnable preview, and compare unchanged regions at the same viewport. Do not infer extra backend behavior.

For implementation or a fix, load `codex-page-testing` at the start. Use only `codex-ego-browser` for web operations and visual checks unless the user explicitly specifies otherwise. Review-only means findings, not edits.
