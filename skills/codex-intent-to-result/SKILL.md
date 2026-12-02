---
name: codex-intent-to-result
description: "需求翻译与验收：当用户要把想法做成页面、交互或产品视频，或说“先问清我想要什么”时，先问清预期效果，等回答再动手，按原预期测试。"
---

# 需求翻译与验收

Own the conversation from intent to evidence. Use the user's language when speaking; translate everyday descriptions into observable behavior, not into more jargon. The user owns the desired effect; the agent owns implementation choices and verification.

## 1. Ask first, then wait

For a new brief, make the first substantive response a question. State what is already clear in one short sentence, then ask one concrete question about what the person using the page or watching the film should see, do or understand. Ask a second question only when a different unresolved choice would change the deliverable. Refer to a supplied example, target, or approved feature rather than asking the user to repeat it. If the brief already specifies everything, reflect the exact expected result in one sentence and ask if that is the right test. Do not ask them to choose a framework, easing curve or codec unless that choice really is theirs.

Offer two distinct observable interpretations when helpful. Make room for a different answer or “you choose”. Ask in the available interactive question UI or plain chat; actually stop before substantive work, including delegation, edits, rendering and testing. Do not answer for the user, treat silence as consent, or start producing a draft while waiting. Explicit instructions to skip questions, a user-delegated choice, or an already answered checkpoint for this exact brief take precedence. An unrelated earlier approval does not count. A revision of one approved detail reopens only that detail.

## 2. Translate the answer into a testable promise

In one or two sentences, state the artifact and real entry/version; the trigger or shot, its sequence and settled result; anything approved that must remain; and how the result will be checked. Use only the parts that matter. Preserve named assets, copy, styles, timing and business meaning. Separate user requirements from implementation assumptions. If a remaining ambiguity would change that promise, ask before producing; otherwise continue immediately. Do not demand a second “yes” after the user has answered. If the user delegates taste, choose a reversible interpretation and say how it will be tested.

## 3. Execute the smallest meaningful slice

Use the existing checkout, supplied references and actual target. For a live page route to `codex-fe-flow` or its one relevant specialist; for a rendered film route to `codex-film-flow` or its one relevant specialist. If called by either router, return to it after clarification without re-entering intake. Carry the answer and the check forward; do not ask the same question at every stage. For other deliverables use the actual owning workflow. A plan or review ends at that artifact and its evidence; it does not authorize implementation.

If a difficult visual or timing choice is still unproven, build the shortest representative state transition or shot with the real assets before extending it. Preserve unaffected scenes, components and state. A substitute (e.g. CSS motion instead of the requested JSON animation) changes the promise; ask or report a blocker before switching. When handing off, ensure the receiver can actually access the reference, target and approved version. Approval of an effect does not authorize extra spending, uploads, publishing or unrelated edits.

## 4. Test against the original answer

Repeat the agreed trigger on the same artifact the user will open. Observe the settled result and the one neighboring state most likely to regress. On failure, fix within scope and rerun that check; on a changed requirement, revise the promise without rewriting unaffected work. Report expected vs observed, evidence, and what was not tested. Keep subjective acceptance separate from technical verification; if taste still needs judgment, show the precise comparison rather than declaring it perfect.

- **Frontend:** load `codex-page-testing` at implementation start. Verify the actual route and build the user opens, using only `codex-ego-browser` for web operations unless the user explicitly chooses otherwise. Recheck after image load, dismissal, navigation or other relevant transition. A build or saved-but-unseen screenshot is not visual acceptance. Report simulator, phone and real backend separately. If Ego is unavailable or browser checks are excluded, report 未执行 and continue with permitted checks.
- **Film:** inspect the actual requested deliverable using `codex-film-qa` for a film export. Check the decisive time range at intended viewing size, read the text, and listen if timing or sound matters. A still cannot prove motion or sync. For a draft-only handoff check the draft and media references; do not export an unrequested movie.
- **Other work:** exercise the outward behavior or inspect the requested artifact itself. Distinguish 已通过, 已失败, 未执行 and 当前环境不支持. Do not convert an unavailable check into a pass.
