---
name: codex-playwright
description: "Use an available Playwright/Chrome runner for reproducible browser checks and visual regressions without adopting a new project test stack by default."
---

# 浏览器回归

Reuse the existing server, route, test fixture and installed runtime. Verify the process behind the requested port. In an isolated browser context avoid real customer data and unintended external requests. Prefer locators based on product semantics and wait for observable readiness, not fixed sleeps.

Exercise the original interaction and its release state (blur, pointer leave, dismissal, return, reload as relevant). For layout, inspect the rendered screenshot and measure only the geometry relevant to the report. For transitions wait for actual completion. Report the viewport, data source, checks and untested system boundaries. A registered test file is not necessarily in the default suite.
