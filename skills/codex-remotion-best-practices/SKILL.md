---
name: codex-remotion-best-practices
description: "React 视频工程分工。将 Remotion 请求分流到搭建、素材、动效或导出等工作流。"
---

# React 视频工程分工

Identify the problem boundary: composition setup, a shot, media timing, Studio props or export. Choose that one path and use frames and the composition fps as the common clock. Validate a known frame and the intended output rather than redesigning the whole timeline.

Use the project’s actual source and time range. A requested plan or review stops before production; external generation requires applicable authorization. For web operations and visual checks use only `codex-ego-browser` unless the user permits another tool.


Use the installed project’s Remotion documentation and package scripts for version-specific options. Do not initialize or upgrade unrelated repositories.
