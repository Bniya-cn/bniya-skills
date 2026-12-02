---
name: codex-fe-build
description: "在现有工程内完成组件接线、异步数据、接口状态、Vue、uni-app 或原生端集成；适合方案已定、需要真实功能的任务。"
---

# 前端｜工程实现与跨端接入

For implementation, integration or fixes load `codex-page-testing` at the start. Locate the active checkout, route/entry, component, data owner and direct callers. Preserve unrelated working tree changes. Trace the first wrong boundary in a regression before changing either side. Do not introduce a second API or state layer for a UI issue.

Select one specialist for the disputed boundary: `codex-api-contracts` for request/response fields and persistence, `codex-uniapp` for mini-program layout, target builds or package handoff, `codex-vue-testing` for relevant component contracts. Read only the relevant entry in [capabilities](references/capabilities.md) for an unusual target. Keep ownership of loading, error, retries and cancellation with the existing layer. A visual transition must not change the meaning of a server state.

Run the affected project's focused checks. For visible behavior, use `codex-fe-test` as needed to operate the final flow. For browser operations use only `codex-ego-browser`; if unavailable or explicitly excluded, report the browser check as 未执行. For a mini-program deliverable verify the actual compiled package; simulator/device, mock/live data and build all support different claims. Handoff: changed behavior, owning files, observed result and remaining target-specific checks. Do not add release work unless requested.
