---
name: codex-improve-animations
description: "只读审计，产出按优先级排序的修改计划。"
---

# 全站动效审计

Inventory motion by user action and frequency; examine shared primitives once before listing their instances. Prioritize broken feedback, blocked interaction and reduced-motion failures ahead of polish. Produce a scoped change plan per issue with trigger, owner, expected behavior, failure case and verification. Do not edit the code while performing this audit.

For implementation or visible fixes, load codex-page-testing at the start and check the mounted end state. For webpage interaction and visual checks use codex-ego-browser only. If unavailable, report the check as unexecuted; never use another browser by default.

Consult only the resource needed for this case: [AUDIT.md](AUDIT.md), [PLAN-TEMPLATE.md](PLAN-TEMPLATE.md).
