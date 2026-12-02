---
name: codex-remotion-candlestick
description: "逐帧绘制金融 K 线和价格变化镜头；品牌示意数据应与真实行情区分。"
---

# 金融蜡烛图镜头

Validate one ordered OHLC series with a defined timezone. Check each low/high bounds its open and close, and keep missing sessions explicit. Map prices to one fixed y-scale per shot; draw wick, then body, then volume or labels. Advance visibility by composition frame rather than wall clock. Use user-supplied data unless retrieval was requested; label illustrative data. Check extrema, axis labels and final bar.

Use the project’s authorized toolchain and assets. Verify the expected output on the target; do not treat installation or a preview as a completed export.
