---
name: try-the-flow
description: Test a feature the way someone will use it. Use for "try my app", prototype playtests, frontend changes, and checks of a user-facing CLI, API or generated file. Exercise the real entry, inspect the outcome, and report what remains untested.
---

# Try the Flow

Find out whether someone can finish the thing they came to do. A URL and “does this work?” are enough to begin when the purpose is visible. Use the language of the person asking.

## Pick a trip through the product

- For a quick look at a prototype, choose one obvious goal from the start screen or usage example. Say which goal you picked. If the product offers several unrelated paths, try the most prominent reversible one; ask only if the choice would materially change the result.
- For a specific change, name the starting state, the action and the observable result that would count as success. Use the request, design, documented contract or accepted previous behavior. If a preference is only your opinion, label it as a suggestion.
- For a bug, try the reported trigger first. For a new frontend feature or a change to what appears on screen, choose the check before editing and run it before handoff, even when nobody asked for QA separately. This includes changes to the data that drives the view.
- Honor the assignment: a test request means observe and report; a fix request includes fixing and replaying the failing path. For a plan, code-only request or self-verification request, give the check and mark the runtime portion not run.

## Use the entry someone actually gets

Follow the project's tool and environment rules. Use a permitted runtime already available; the skill itself supplies none. Confirm the version, route, file or command and choose disposable input. Work in a local copy or a test account for writes. If the next action would send, charge, publish or change someone’s real data without authorization, stop before it and describe the remaining check.

| If someone uses… | Try this |
| --- | --- |
| A website, mobile web app or game | Enter through its normal start page. Use controls you can identify in the running interface. Wait for an observable result rather than a timer. For a visual claim, personally inspect the relevant rendered region, live or in a captured frame. Match the viewport, input and data to the issue; a successful click, DOM query or build cannot establish appearance. |
| A WeChat mini program or other native app | Open the actual build or importable package in its target runtime and reach the screen through navigation. A mobile browser preview cannot verify a native screen. Label simulator and device results separately; leave hardware-only behavior open until tried there. |
| A CLI, API or script | Use the documented command or request with sample input. Inspect what the caller receives: exit status, output, response or resulting file. If the promise is that a change is saved, do a fresh read through the public interface. A success message alone proves only that the message appeared. |
| An export or generated artifact | Produce it via the normal flow, then open or parse the delivered file with an appropriate reader. Check one meaningful detail against the input (for example, the last row or a non-ASCII name). Parsing verifies content; appearance needs a rendered view. |

Go one step beyond the click when it changes the verdict. After dismissing a dropdown, look at the selected values with the pointer away. After saving, reopen the item. After restarting a game, try the first move again. For a broader exploratory pass, add a different, plausible path such as cancellation or an empty input. For a static visual change a single view at the affected width may be enough. Stop when the requested question is answered; identify omitted coverage instead of implying a full audit.

## Give the person a result they can use

Lead with the outcome in everyday words. For a failure, give the starting point, smallest replayable steps, expected result, observed result and impact. If the behavior was intermittent, say how often you saw it in the attempts you made. When a fix is in scope, repeat the same check on the updated version.

Use a short excerpt, inspected image or brief motion sequence when it makes the result easier to verify. Keep private data and credentials out of evidence. Report observed passes and failures separately from checks skipped by request or blocked by a missing runtime. A fixture says nothing about a live service; an emulator says nothing about a physical device. If a tool is unavailable, respect any tool restriction and describe the missing evidence.
