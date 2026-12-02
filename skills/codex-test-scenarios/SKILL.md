---
name: codex-test-scenarios
description: "用户流程测试场景。整理主流程、边界与失败情形作为测试场景；没有执行页面就没有验收结果。"
---

# 用户流程测试场景

For each material user outcome specify initial state, action, observable result and one plausible failure or recovery. Mark cases planned versus executed; do not turn a list of ideas into a pass report.

For implementation or a fix, load `codex-page-testing` at the start. Use only `codex-ego-browser` for web operations and visual checks unless the user explicitly specifies otherwise. Review-only means findings, not edits.

Use `codex-test-strategy` only for the underlying specialist operation; keep the scope and acceptance above.
