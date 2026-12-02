# Specialist selection

Look up the requested outcome only. Select one owner. Similar source names may map to the same private specialist. Return to the requested outcome when it finishes.

| 中文用途 | 私有技能 ID | 适用任务 |
|---|---|---|
| 前端｜页面极端数据压测 | `codex-break-ui` | 塞入极长中文、空数据、大数字等，找出溢出、遮挡和无法操作的状态。 |
| 原生宿主操作取证 | `codex-computer-use` | 操作获准的原生应用或宿主；网页仍按用户规则只用 Ego。 |
| Ego 网页现场验收 | `codex-ego-browser` | 通过本机 Ego 在真实页面中操作并取证；按你的规则，Codex 的网页视觉验收只走此入口的私有版。 |
| 真实入口页面验收 | `codex-page-testing` | 从实际入口走到用户结果，检查交互稳定后的页面；构建成功不能代替此项。 |
| 浏览器回归用例审阅 | `codex-playwright` | 可用于浏览器自动化或视觉回归，但你的当前规则禁止用它替代 Ego 做网页操作或视觉验收。 |
| 用户流程测试场景 | `codex-test-scenarios` | 整理主流程、边界与失败情形作为测试场景；没有执行页面就没有验收结果。 |
| 前端验证策略 | `codex-test-strategy` | 区分逻辑测试、页面检查、目标端验收，并选择能重现具体故障的检查。 |
| Vue 组件与事件验证 | `codex-vue-testing` | 围绕 Vue 事件、v-model、异步与组件契约编写回归检查；视觉状态仍需在实际页面查看。 |

Browser operation under current user rules is Ego only. The Playwright entry above supports source or test design review; do not launch its runner instead of Ego.
