---
name: codex-break-ui
description: "塞入极长中文、空数据、大数字等，找出溢出、遮挡和无法操作的状态。"
---

# 页面极端数据压测

Select one mounted page and the actual input boundary. Identify which values are valid but extreme, then exercise empty, one item, long unbreakable text, unusually long Chinese labels, negative or large numeric data and missing optional fields that matter here. Use reversible demo data outside production. Compare the same component before/after. Report the exact value + viewport + lost action, not a generic overflow warning.

For implementation or visible fixes, load codex-page-testing at the start and check the mounted end state. For webpage interaction and visual checks use codex-ego-browser only. If unavailable, report the check as unexecuted; never use another browser by default.

Consult only the resource needed for this case: [CATALOG.md](CATALOG.md).
