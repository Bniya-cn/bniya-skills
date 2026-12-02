---
name: codex-ask-sonner
description: "接入 Sonner，做加载→成功或失败、更新与关闭，以及分层显示。"
---

# 消息提示与反馈

Confirm the app already uses React and locate its root Toaster. One operation should have one stable toast id; update that id across pending, success and failure. Actions that need user decisions belong in the page rather than a disappearing notice. Check dismissal, repeated submission, dark mode, modal stacking and keyboard reach only as relevant.

For implementation or visible fixes, load codex-page-testing at the start and check the mounted end state. For webpage interaction and visual checks use codex-ego-browser only. If unavailable, report the check as unexecuted; never use another browser by default.

Consult only the resource needed for this case: [API.md](API.md).
