---
name: codex-threejs-earth-render
description: "输出三维地球飞线、航线动画或帧序列。"
---

# 三维地球航线

Define endpoints in a consistent latitude/longitude order and convert to the sphere's coordinate basis. Arc above the globe, animate a single normalized clock for line reveal and camera, and check antimeridian/occlusion. The upstream export path directly operates Puppeteer; it is not a substitute for Ego. Prefer an existing authorized frame renderer that does not automate another browser, or deliver the scene without claiming an export. Encode supplied PNG frames with FFmpeg when available.

Use the project’s authorized toolchain and assets. Verify the expected output on the target; do not treat installation or a preview as a completed export.
