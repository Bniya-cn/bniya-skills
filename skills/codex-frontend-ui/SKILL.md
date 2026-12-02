---
name: codex-frontend-ui
description: "Build or adjust frontend interfaces in the product’s existing stack. Use for real screens, forms, components, loading states and design alignment."
---

# 前端界面与交互

Start with the user entry, the reference or neighboring screen and the actual state owner. For an existing product, reuse its typography, spacing, tokens, components, iconography and layout conventions. A design skill must not force React, Tailwind, a redesign or new primitives into an established app.

Keep content and actions meaningful at the affected widths. Check the relevant default, hover/focus, chosen, disabled, empty, loading and failure states. Preserve focus, keyboard access, safe areas and native controls when applicable. A fix for one state must not move a neighboring control unless the design requires it.

Inspect what the actual page mounts. Use codex-page-testing to verify rendered appearance through the real entry, with the triggering data and after the interaction ends. For purely visual changes preserve API fields and business rules.
