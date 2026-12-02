---
name: codex-fe-flow
description: "前端开发总入口。接手新增、改版或修复任务时，按目标选择风格、页面、交互、动效、实现和验收；单点任务直接走对应小类。"
---

# 前端开发｜总流程

For a new assignment entering this general flow, use `codex-intent-to-result` for the opening question and wait for the user’s answer before starting work. If the same brief already passed that checkpoint, or the user explicitly delegates the choice or says to skip questions, continue below without a second intake. Route-to-route handoffs carry the agreed check forward; never call intake recursively.

Start with the user's outcome, active checkout, target runtime and evidence of the current behavior. Decide whether the request is implementation, review, or planning. At the start of frontend implementation, integration or a fix, load `codex-page-testing` to define the smallest observable failure; execute the check after the change. A planning-only request ends with decisions, and a review-only request ends with findings.

| Order when applicable | Work owner | Skip when |
| --- | --- | --- |
| 1. Visual direction | `codex-fe-style`: choose or interpret brand, typography, color and imagery. | Tokens and reference already resolve the question. |
| 2. Screen design | `codex-fe-ui`: establish hierarchy, component composition and responsive states. | The existing layout is accepted and unaffected. |
| 3. Interaction | `codex-fe-interact`: define input, focus, state changes, interruption and recovery. | The feature is presentational or already has an accepted behavior. |
| 4. Motion | `codex-fe-motion`: implement or critique timing, sequence and continuity. | Immediate feedback is enough or no motion change was requested. |
| 5. Integration | `codex-fe-build`: wire the existing data/state owner and runtime. | The chosen stage already implemented the complete local change. |
| 6. Acceptance | `codex-fe-test`: verify the actual user outcome, including a relevant failure or recovery when it matters. | For no-browser/code-only work, run permitted checks and name the unexecuted page check. |

This is a dependency order, not a mandatory sequence of six calls. Load only the owner of the unresolved decision. Pass forward only what changed: e.g. approved reference, state contract, changed files, or the path to reproduce. Apply behavior before decorating it; for a feature needing real data, make its integration available before assessing motion on the mounted page. Do not let two stages rewrite the same component or have a reviewer silently edit it. Do not create planning files for a local tweak.

**Short routes:** approved Figma screen → screen design, integration only if needed, acceptance. A drawer that loses selection on cancel → reproduce, interaction/state owner, acceptance; add motion only if timing is the cause. A request for visual direction only → style, then stop. A stuttering transition with correct business behavior → motion, then reproduce the same trigger.

For browser operations and visual checks use only `codex-ego-browser` unless the user explicitly permits another tool. If Ego is unavailable report the browser check as 未执行. A mini program's native target requires separate verification. When a named specialist already resolves the user's single request, call that specialist directly rather than reopening the whole flow.
