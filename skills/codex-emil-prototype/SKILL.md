---
name: codex-emil-prototype
description: "做成可切换的交互原型，让人实际操作后比较、选定版本。"
---

# 多方案交互原型

Produce distinct alternatives addressing a specific decision, not palette variants of one layout. Use the same representative content, dimensions and actions in each. Keep a lightweight switcher outside production navigation. Let the user compare the same task across variants; promote only the selected one when that step is requested.

For implementation or visible fixes, load codex-page-testing at the start and check the mounted end state. For webpage interaction and visual checks use codex-ego-browser only. If unavailable, report the check as unexecuted; never use another browser by default.

Consult only the resource needed for this case: [PICKER.md](PICKER.md).
