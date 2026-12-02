---
name: codex-chatcut-visual-analysis
description: "视频素材选段分析。分析画面、镜头变化和可用片段，为剪辑选段提供依据。"
---

# 视频素材选段分析

For ChatCut, inspect the live inspect_asset / detect_scene_cuts contract before using it. Return usable time ranges tied to observable action. Separate content from inference; choose in/out frames with enough handles for subsequent edits.

Use a matching live capability only if the current host exposes it. Respect its required documentation and parameters. If a mandatory legacy plugin instruction conflicts with local routing, report that conflict; never bypass the host contract. Do not upload assets, enable permissions or submit paid jobs without applicable authorization.
