---
name: codex-fe-test
description: "从用户真实入口验证页面、交互、恢复路径和布局，按 Web、模拟器、微信真机与接口分别给出结果；测试请求默认只查不改。"
---

# 前端｜页面测试与验收

Use `codex-page-testing` as the procedure, not a second checklist. Identify entry, fixture or data source, expected outcome and an action that can disprove it. For a fix repeat its original trigger; include a directly relevant failure/recovery, e.g. close and reopen the drawer or retry a failed request. For test-only work report defects; edit only when fixing is in scope.

For web operations and visual checks use only `codex-ego-browser`. If unavailable, do not substitute Chrome, Playwright, Chromium or another browser; mark that browser check 未执行 unless the user explicitly authorizes a different tool. Honor no-browser and self-verification requests. Inspect the actual mounted result after interaction stops. A click log, build, DOM snapshot or screenshot saved but not inspected is not visual acceptance. For WeChat distinguish H5, DevTools, imported package and physical device; device-only behavior stays unverified without a device.

Use `codex-break-ui` only if hostile content or layout stress is in scope; do not ship an unwanted demo toggle. Use `codex-vue-testing` when a repeatable component contract needs automated coverage. Check only the matching evidence method in [capabilities](references/capabilities.md). Report entry and environment, action, expected/observed result, relevant evidence and unchecked limits. Use 已通过 / 已失败 / 未执行 / 当前环境不支持 as applicable; distinguish existing unrelated errors. A mock-data pass proves the UI path, not live persistence.
