---
name: codex-gestures
description: "实现跟手拖拽、松手吸附、滑动关闭与中途重新接管。"
---

# 跟手拖拽与滑动

Separate tracking (1:1 position) from settling (spring/timing). Resolve gesture axis before preventing native scroll. Capture the pointer only after meaningful intent, release on cancel and unmount, and let a new drag interrupt the current settle. Commit the final business intent once at the owning boundary. Exercise a diagonal drag, cancel and mid-settle grab.

For implementation or visible fixes, load codex-page-testing at the start and check the mounted end state. For webpage interaction and visual checks use codex-ego-browser only. If unavailable, report the check as unexecuted; never use another browser by default.

Consult only the resource needed for this case: [technical-notes.md](references/technical-notes.md).
