---
name: codex-change-gates
description: "Choose proportional acceptance and release gates for cross-module, state, API, or destructive changes. Do not impose a release process on ordinary advice."
---

# 变更门禁

Before editing, establish the active checkout, dirty files, the user-facing contract, and one falsifiable outcome. If a fixture or a development server is involved, identify its source/port separately from the on-disk code. A small local fix needs a short statement, not a planning ceremony.

Keep a reversible slice. If another change already owns the same lines, preserve it and inspect the combined diff. A documented conflict with an authoritative contract blocks the conflicting edit only. Continue independent work.

Run the project's smallest meaningful check, plus wider checks justified by affected boundaries. State whether each result is code, rendering, device, persistence or live service evidence. Do not lower an assertion, change an enum or broaden permission merely to get green.

Before an external write, merge or release, honor the actual repository gate and the user's authorization. A dry run, AI review or passing build cannot stand in for independent approval when required. Distinguish a completed implementation from an unapproved release.
