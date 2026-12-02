---
name: codex-oversized-cursor
description: "大尺寸指针反馈。用于大尺寸指针反馈：根据目标素材与当前工具合同执行对应步骤，并检查实际交付。"
---

# 大尺寸指针反馈

Only add a decorative pointer for a fine pointing device when it serves the requested design. Preserve actual hit targets, keyboard focus and text selection, and disable the effect on touch. Check pointer exit, click targeting and reduced-motion behavior.

For implementation or a fix, load `codex-page-testing` at the start. Use only `codex-ego-browser` for web operations and visual checks unless the user explicitly specifies otherwise. Review-only means findings, not edits.
