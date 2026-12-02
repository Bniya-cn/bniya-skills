---
name: codex-remove-animations
description: "直接删无意义、高频或妨碍读数的动画；不会顺便新增动效。"
---

# 冗余动效精简

Map repeated actions to delays the user must wait through. Remove only animation that blocks work, obscures changing data or has no communicative role. Preserve state changes, completion callbacks and accessibility announcements; clean up only code made obsolete by this removal. Verify focus, rapid repetition and exit cleanup with motion removed.

For implementation or visible fixes, load codex-page-testing at the start and check the mounted end state. For webpage interaction and visual checks use codex-ego-browser only. If unavailable, report the check as unexecuted; never use another browser by default.

Consult only the resource needed for this case: [technical-notes.md](references/technical-notes.md).
