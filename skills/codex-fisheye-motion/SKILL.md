---
name: codex-fisheye-motion
description: "在某个功能位置推镜，叠加鱼眼、扫描线和高亮，用来引导视线。"
---

# 鱼眼推镜与功能聚焦

Use a real screenshot/clip, identify the target rectangle in source pixels, and normalize to the uncropped source: focusTo=(centerX/width,centerY/height). Account for composition crop before placing the marker. Ease camera focus before the annotation enters; keep distortion weak enough for text to remain legible. Use the existing frame compositor or an isolated approved copy of vibe-motion/fisheye-motion; inspect the approach, dwell and settled frames.

Use the project’s authorized toolchain and assets. Verify the expected output on the target; do not treat installation or a preview as a completed export.
