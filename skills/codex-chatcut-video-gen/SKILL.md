---
name: codex-chatcut-video-gen
description: "剪辑工程视频生成。把提示词和参考素材交给已支持的视频模型，然后检查和组装返回镜头；非纯代码生成。"
---

# 剪辑工程视频生成

For ChatCut, inspect the live estimate_generation / submit_video contract before using it. Lock references, duration, motion and allowed attempts. After authorization, submit and check returned media for identity, text and shot continuity. Do not submit generation for a code-only brief.

Use a matching live capability only if the current host exposes it. Respect its required documentation and parameters. If a mandatory legacy plugin instruction conflicts with local routing, report that conflict; never bypass the host contract. Do not upload assets, enable permissions or submit paid jobs without applicable authorization.
