---
name: codex-chatcut-multicam-sync
description: "多机位对白对齐。对比多机位或录音素材的转写，并分析同步偏移。"
---

# 多机位对白对齐

For ChatCut, inspect the live analyze_multicam_sync contract before using it. Match a common event or phrase across takes, apply the offset once and check another event near the end for clock drift. Keep original audio available when alignment is ambiguous.

Use a matching live capability only if the current host exposes it. Respect its required documentation and parameters. If a mandatory legacy plugin instruction conflicts with local routing, report that conflict; never bypass the host contract. Do not upload assets, enable permissions or submit paid jobs without applicable authorization.
