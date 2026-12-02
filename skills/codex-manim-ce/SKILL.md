---
name: codex-manim-ce
description: "把图形、坐标、步骤渲成讲解动画。当前 PATH 未发现 LaTeX，依赖 TeX 的公式路径待补。"
---

# 图形原理讲解动画

Use Manim Community Edition, not manimgl. Block the explanation as a succession of visible relationships; use shapes and Text where possible. Write a Scene subclass with deterministic positions, then render a short low-quality preview with the installed CLI (manim -ql scene.py SceneName). Confirm TeX tools before using MathTex, and do not install MacTeX by default. Check labels and final reading time.

Use the project’s authorized toolchain and assets. Verify the expected output on the target; do not treat installation or a preview as a completed export.
