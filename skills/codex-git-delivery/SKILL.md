---
name: codex-git-delivery
description: "Handle requested branch, patch, PR or release work using the actual repository and its gates, with reversible changes."
---

# Git 交付

Verify checkout, working tree, branch, upstream and intended base. Protect other tasks' edits and the index. Make an isolated worktree when it prevents cross-contamination. Read the scoped diff before staging or commit.

Verify the commit, destination and remote update before claiming a push. Do not silently switch authentication, destination or branch. Publishing, messaging, merging, tagging or deploying require the applicable authorization and checks; keeping CI green does not grant them. Do not force-push or reset shared history as a default fix.
