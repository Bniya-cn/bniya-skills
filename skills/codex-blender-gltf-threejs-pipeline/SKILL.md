---
name: codex-blender-gltf-threejs-pipeline
description: "三维资产交给网页。将 Blender 资产作为 glTF/GLB 交给 Three.js，并用校验脚本检查 GLB。"
---

# 三维资产交给网页

Export a selected, named asset with applied scale and a documented coordinate convention. Inspect glTF scene, buffers, material/texture references and animation names; mount in the existing Three.js scene, verify orientation, lighting and bounds through Ego.

For implementation or a fix, load `codex-page-testing` at the start. Use only `codex-ego-browser` for web operations and visual checks unless the user explicitly specifies otherwise. Review-only means findings, not edits.

Use `codex-blender-art-engineer` only for the underlying specialist operation; keep the scope and acceptance above.
