---
name: codex-fe-interact
description: "处理点击、键盘、焦点、抽屉拖拽、滚动冲突、取消与恢复；先定事件和状态归属，再实现或审查可操作行为。"
---

# 前端｜交互行为与手势

Identify input, starting state, intended visible result, owner and effect of cancellation. If implementing or fixing, load `codex-page-testing` at the start. Reproduce regressions with the same event and data before editing. Decide whether the first divergence is event delivery, state ownership, persistence, or visual feedback. Preserve the existing route, accessibility semantics and business transition.

For a drag, select `codex-gestures` to handle capture, thresholds, release and interruption; for a mobile viewport or touch/scroll clash select `codex-mobile-native` if the target is Web. Look up only the matching method in [capabilities](references/capabilities.md). Keep visual progress separate from the commit. Verify a real competing action, e.g. vertical scroll still works, a cancelled gesture leaves selection intact, or rapid presses do not submit twice. Focus should reach and leave an overlay predictably; expose a non-gesture action when the flow needs one.

Implement the scoped event change or return a behavior contract if asked to design only. Hand off a known visual timing issue to `codex-fe-motion`; call `codex-fe-build` only for unresolved application ownership or integration. For browsers use only `codex-ego-browser` to observe both activation and settled state. If Ego is unavailable or explicitly excluded, report the browser check as 未执行. Exercise native mini-program behavior on the proper target before claiming it is fixed there.
