---
name: codex-page-testing
description: "Test a feature from the user's entry to the actual outcome. Default for frontend development and UI fixes; also use for prototype playtests, CLI tools, APIs and exported files when asked to try a project."
---

# Try the Flow

Apply this during frontend development without waiting for a QA request. At the start, identify what a user should see or be able to do; before handoff, operate the running page and inspect the result. Include data changes that affect the UI even if no template or stylesheet changed.

**Respect the task boundary.** For a plan or source-only review, identify the required checks without implying that they ran. A request to inspect a running UI warrants real observation even if no edits are wanted. If the user says “只测代码”, “不用操作页面” or “我自己验”, do the authorized work and record the page check as **未执行（按用户要求）**. Pure backend, documentation or internal changes with no user-visible effect do not require a page run. Never make an ordinary frontend handoff depend on the user doing the first visual check.

## When someone asks you to try their project

A preview link or project plus “can my friend use this?” is enough if the main goal is visible. Pick one realistic trip from the start screen or usage example. State what should happen, use disposable input, and check the outcome in the place the next person would find it. For a game, try the first move after a restart. For a broader pass, add one relevant interruption or recovery path. Explain problems in the person's own language and distinguish a preference from broken behavior. A request to test authorizes observation and reporting; edit only if fixing is also in scope.

For a CLI or API, use the documented command or request and inspect what the caller receives. Check a promise of persistence with a fresh read, including a new process when appropriate. For an export, open or parse the delivered file and compare a meaningful detail with its input. Parsing can establish content, not visual appearance. Use the page workflow below whenever the claim concerns a rendered interface.

## Before changing the page

- Identify the actual checkout, running origin/port or mini-program build, user entry, affected state, and expected result from the user's request, design, or accepted existing page. If two versions are in scope, check the active entry in each: a similarly named component may be unused.
- Pick the smallest observation that can fail. For a regression, reproduce with the triggering data and action before editing when possible. Record what actually happened; if the old version cannot be run, say so. For new UI, use the design as the reference. When appearance must stay unchanged, compare the same data, viewport and state before and after. Do not invent pixel targets.

## Exercise the running interface

## Handoff

Report in the user's language: **page and environment → action/states → expected versus observed → evidence → anything not exercised**. Link a narrowly cropped screenshot pair, a short recording, or a reproducible measurement as appropriate. Avoid exposing real personal data or login details in evidence. Distinguish code checks, browser/simulator visuals, physical-device checks and live backend results.

Use **已通过** only for states actually inspected and matching the reference, **已失败** for an observed mismatch, **未执行** for a skipped check, and **当前环境不支持** for a missing runtime or device. If the required tool is unavailable, use an equivalent only when the project and user allow it; otherwise report the missing check. Record any remaining limit. A fixture can prove rendering; it cannot prove live persistence.

Inspect the actual mount after the interaction settles. Distinguish a captured screenshot from a viewed and checked result.
