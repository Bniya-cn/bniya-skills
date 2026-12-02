---
name: codex-gsap-performance
description: "GSAP 渲染性能。定位和改善 GSAP 动画的帧率、布局和渲染成本。"
---

# GSAP 渲染性能

Reproduce the slow interval with identical data/viewport and measure it if a performance claim is needed. Check forced layout, repeated measurement, expensive paint and orphaned timelines; retest the same interval and report the actual evidence.

For implementation or a fix, load `codex-page-testing` at the start. Use only `codex-ego-browser` for web operations and visual checks unless the user explicitly specifies otherwise. Review-only means findings, not edits.
