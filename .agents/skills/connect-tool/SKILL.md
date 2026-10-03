---
name: connect-tool
description: Document and dry run one narrowly scoped action tool.
---

# Connect tool

For one selected task, check existing provider docs/client first. Document official endpoint or command, action scope, cost, rate limits, idempotency, rollback and dry-run behavior in `api/`. Present exact write/send/spend permission to the owner before connecting. Put credential values in ignored local `.env`; never display or commit them. Execute only a permitted dry run or harmless read until the owner explicitly approves an exact external action. Record a secret-free receipt. Mark Verified only when the scoped dry run succeeds; do not equate API documentation with connection.

Inputs: chosen task and approved provider/action. Owner: viewer. May modify `api/`, `.env`, and `TODO.md`. Permission: explicit approval for any external write, send or spend. Completion evidence: scope, cost and successful dry-run receipt. Next skill: `build-run` or `capability-review`.
