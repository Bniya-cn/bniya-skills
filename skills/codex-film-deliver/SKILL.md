---
name: codex-film-deliver
description: "对已完成的时间线或成片做导出、画面与声音验收及工程交接；评审任务只返回带时间码的问题。"
---

# 产品视频｜验收与交付

Separate the requested deliverable: review notes, exported film, editable source, or editor draft. For review-only, inspect the supplied version and report timecode, observed problem and smallest correction; do not remake it. For exports, use the owning composition and requested specs. A new aspect ratio that needs layout changes must be recomposed in the source, not blindly stretched.

For a supplied or requested film export, use `codex-film-qa` on the actual exported file. For a draft-only handoff, skip encoding and the film-export checks below. Probe dimensions, time base, duration and expected audio streams; inspect opening, cut boundaries, longest Chinese caption, safe areas and final frame. Review consecutive frames for easing and continuity; listen to speech, music balance, clipped peaks and cue alignment where relevant. Check that intentional silence is preserved. When multiple ratios are requested, inspect text and focal points in each actual export. Technical metadata, a progress bar, or still frames alone cannot establish playback or audio quality.

For an editable handoff, include the entry project/composition, referenced media or documented dependencies, font needs and an exact rerender command or editor path. Where practical, rerender a short section with the delivered source and check the expected motion/text. A generated editor draft is a draft; distinguish it from reopening the draft in the target editor and encoding the final film. Use [capabilities](references/capabilities.md) only to pick the needed packaging or format-specific tool.

Hand over the actual file(s), scope of the checks and any platform, playback or render step not performed. If a fix is authorized, return only the failing time range and its immediate context to [Make](../codex-film-make/SKILL.md); rerun the affected checks. Do not invoke Plan because a title clips at one aspect ratio.
