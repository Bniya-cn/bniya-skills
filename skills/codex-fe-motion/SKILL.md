---
name: codex-fe-motion
description: "实现、精简或审查界面进出场、元素编排、滚动转场与掉帧；分别处理动作何时发生、怎样衔接、能否被中断。"
---

# 前端｜动效设计与性能

Establish the start/end UI states and the reason to animate (feedback, spatial continuity or emphasis). Preserve who commits the underlying state. On implementation or repair load `codex-page-testing` at the start. For review only, report observations and corrections without editing.

Choose one primary method: `codex-animate` for one transition, `codex-choreograph` for several elements sharing a beat, `codex-gsap-scrolltrigger` for scroll-linked work, or `codex-animation-performance` for a reproducible dropped-frame symptom. For an audit of an existing implementation use `codex-review-animations`; choose a removal or opportunity workflow only if that is the requested outcome. See only the applicable entry in [capabilities](references/capabilities.md). If a drag loses the user's intent rather than merely looking wrong, route to `codex-fe-interact`.

Choose timing and easing relative to distance and frequency. Preserve exit completion, interruption/re-entry and cleanup; do not update business state on every frame. Honor reduced motion with a reachable final state. For analysis alone capture the current trigger and report findings; after a requested change, compare the same trigger before and after, including rapid repeat or reversal when applicable. If claiming faster performance, require a measurement from the target rather than a smooth-looking preview. Deliver the changed transition or review findings, plus the settled state and any unverified hardware limit. Use only `codex-ego-browser` for browser checks; if unavailable or excluded, report the browser check as 未执行. A rendered marketing video is a different deliverable.
