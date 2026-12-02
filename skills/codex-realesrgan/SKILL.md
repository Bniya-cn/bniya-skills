---
name: codex-realesrgan
description: "目标是超分放大；本机上次小图推理崩溃，暂不可计入可靠交付。"
---

# 截图与视频帧超分

Locate the installed realesrgan-ncnn-vulkan binary and matching model folder. Test one expendable input into a new output first, e.g. -i sample.png -o sample-2x.png -n realesr-animevideov3 -s 2. Verify the actual dimensions and fine text before processing a sequence. Prior single-image inference crashed with exit 139; on repeat failure stop. Do not change Gatekeeper, permissions or install PyTorch to bypass the problem.

Use the project’s authorized toolchain and assets. Verify the expected output on the target; do not treat installation or a preview as a completed export.
