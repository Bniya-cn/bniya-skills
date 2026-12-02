---
name: codex-emil-design-eng
description: "细调按钮按压、悬浮层弹出位置、提示出现的时间，让组件反馈更清楚。"
---

# 组件交互细节设计

Anchor popups to the control that opens them; apply pressed-state feedback where it communicates acceptance. Choose component-local timings from interaction frequency. For tooltip delays respect motion between related triggers. Prefer established project primitives over introducing a library for a single detail. Check a rapid repeat, dismissal and keyboard path on the actual component.

For implementation or visible fixes, load codex-page-testing at the start and check the mounted end state. For webpage interaction and visual checks use codex-ego-browser only. If unavailable, report the check as unexecuted; never use another browser by default.

Consult only the resource needed for this case: [technical-notes.md](references/technical-notes.md).
