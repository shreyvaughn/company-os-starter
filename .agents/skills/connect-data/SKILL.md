---
name: connect-data
description: Catalog and verify one changing data source with date, permission, and freshness.
---

# Connect data

Choose one task-relevant source and inspect any existing local client or documented integration before proposing a new one. Confirm owner, exact location, read scope, expected freshness, and cost before access. Ask for explicit authorization for any external read. Store credentials only in ignored `.env`, never in chat or source. Add a catalog entry with as-of time, last successful read, permission and limitation. Use a read-only test on a small safe sample; store fetched records in ignored `data/local/`. Mark Verified in `TODO.md` only after a successful read and freshness check. A sample config alone is Planned or Configured.

Inputs: source and approved read scope. Owner: viewer. May modify `data/` catalog, ignored local data and `TODO.md`. Permission: approved external read; no writes. Completion evidence: dated read receipt without secret values. Next skill: `do-first-task` or `capability-review`.
