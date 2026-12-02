---
name: codex-api-contracts
description: "Align frontend requests, response handling and persistence with the authoritative contract; diagnose the data boundary without touching a backend outside scope."
---

# 接口与数据契约

Build a small field map from displayed name → local model → request key/type → response shape. Verify the active base URL, method, query/body, identifiers (including long string IDs), authentication path and business result handling in the existing client.

Separate a field missing in a contract from a deployed version difference, a bad request, a server error and a client mapping error. Never invent a response schema, fill fake values or treat null as success. Keep draft and live traffic distinct.

Test normal, empty and rejected results as applicable. A query verifies a read; a write needs a permitted test record and readback. Keep credentials and response PII out of evidence.
