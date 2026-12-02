---
name: codex-prototype
description: "单任务可用性原型。制作验证想法所需的原型，目录同时区分界面和逻辑；不能代替生产实现。"
---

# 单任务可用性原型

Choose the riskiest user assumption and the one interaction that could refute it. Build only enough of the specified view to test that path. Mark fixture data and unconnected actions instead of implying production persistence; observe the outcome.

For implementation or a fix, load `codex-page-testing` at the start. Use only `codex-ego-browser` for web operations and visual checks unless the user explicitly specifies otherwise. Review-only means findings, not edits.
