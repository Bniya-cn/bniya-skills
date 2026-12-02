---
name: codex-gpt-taste
description: "视觉方向对照评议。用于视觉方向对照评议：根据目标素材与当前工具合同执行对应步骤，并检查实际交付。"
---

# 视觉方向对照评议

Use approved references and one concrete page sample to discuss hierarchy, contrast, cadence and alignment. Return a small set of observable decisions. Do not claim that this adaptation reproduces undocumented vendor internals.

For implementation or a fix, load `codex-page-testing` at the start. Use only `codex-ego-browser` for web operations and visual checks unless the user explicitly specifies otherwise. Review-only means findings, not edits.

Use `codex-design-taste-frontend` only for the underlying specialist operation; keep the scope and acceptance above.
