---
name: codex-emil-review-animations
description: "逐项指出节奏、起点、反馈和中断问题，用于评审，不代替改代码。"
---

# 单个动效质量评审

Review the visible beginning, interruption and end of one interaction. Check spatial origin, temporal response, attention hierarchy and exit lifetime. Attach a finding to a reproducible trigger and smallest correction. Separate measurements from visual observations. This is review: do not change implementation unless asked.

For implementation or visible fixes, load codex-page-testing at the start and check the mounted end state. For webpage interaction and visual checks use codex-ego-browser only. If unavailable, report the check as unexecuted; never use another browser by default.

Consult only the resource needed for this case: [STANDARDS.md](STANDARDS.md).
