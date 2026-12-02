---
name: codex-uniapp
description: "Work in existing uni-app projects, verify WeChat mini program builds and delivered packages, and check behavior on the target runtime."
---

# uni-app 与微信目标端

Identify the actual version/checkout, the registered page and subpackage, and the compiler output currently imported by WeChat DevTools. Prefer the project's locked package manager, route, request and state conventions. Confirm whether a similarly named component is mounted on that version.

Respect native navigation and capsule placement, touch behavior, scroll ownership, safe-area insets and dynamic bottom-bar measurements. Do not replace native behavior with H5-only CSS. Verify affected layout in WeChat DevTools; state separately when permissions, keyboard, background audio or sharing need a physical device. If the user requests code-only work, mark page/device verification unexecuted.

For a WeChat build, package handoff, or missing WXML/component error, use WeChat package verification on the exact deliverable. A green build or H5 run does not establish package completeness.

Inspect the actual emitted app.json, page WXML and usingComponents paths, including subpackages; confirm each referenced file exists inside the package that DevTools imports.
