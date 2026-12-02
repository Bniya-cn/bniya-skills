---
name: codex-film-make
description: "按既有分镜或指定片段制作纯代码镜头、素材剪辑或经授权的生成素材；保留原工程和已批准段落。"
---

# 产品视频｜镜头制作

Locate the owning composition, footage and audio tracks. Record the requested start/end or find them from the approved cut. Use the existing engine and locked timing; if starting from scratch choose one primary timeline:

| Material or task | Primary path |
|---|---|
| HTML/CSS/SVG scene or an existing HyperFrames composition | Use `codex-hyperframes` for frame-based HTML export. |
| Existing React/Remotion scene, frame-driven data animation, or reusable React shots | Use `codex-remotion-engine`. Drive visuals from timeline time/frame, not wall-clock timers. |
| Footage, narration, captions or localized pickups | Use the existing editor/assembly workflow; `codex-media-tools` can locate the needed media operation. Preserve sync, source timecodes, and untouched tracks. |
| Specifically requested generated insert | Use `codex-video-model-workflow` only for the authorized portion. Confirm required approvals before paid generation; a request for a plan or local code render does not authorize it. |

For one unusual shot, look up that effect in [capabilities](references/capabilities.md), then load just its private specialist. A procedural render or a 3D asset can be inserted into the owning composition without adopting a second film-wide pipeline. Respect each source's license and approved brand assets. For live web operations use only the permitted Ego browser. A renderer whose implementation requires a forbidden browser must not be run as a substitute; choose a supported path or report the specific unexecuted render.

Implement inside the cut's existing coordinates, frame rate and asset conventions. For a local revision, preview the changed interval plus both adjoining cuts; keep other scenes, music and copy as approved. Render the full timeline only if required for an actual export or a cross-cut change. Hand [Deliver](../codex-film-deliver/SKILL.md) the editable source, the rendered file or clearly labeled preview, changed time range, and unresolved dependencies. A saved project, still frame or mock interface is not a completed film.
