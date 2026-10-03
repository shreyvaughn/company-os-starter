# CONTROLS, one capability at a time

| Layer | Where it lives | Starter behavior | Possible upgrade |
|---|---|---|---|
| Context | `context/` | Minimum company and customer knowledge | Add sourced decisions and SOPs |
| Operations | `departments/` | One method for the first task | Add relevant departments and examples |
| Now | `data/` | Dated, supplied facts and source catalog | Connect one read-only source |
| Tools | `api/` | No credential needed | Document one narrow action and dry run |
| Runs | `workflows/` | Human-invoked skills | Script repeated work; add durable orchestration only if needed |
| Oversight | `guardrails/` | Draft locally; review consequential action | Enforce roles and approval receipts |
| Locationless | Your local AI client | Works on this device | Add authenticated remote access |
| Self-healing | `monitoring/` | Report failure and propose repair | Add detection, tests, and reviewed changes |

**Context** is durable business knowledge. **Now** is changing state with a date. A **Department OS** is a reusable method, not a copy of live facts. A fact has one owner and can be linked from other layers. No layer needs to be fully installed for the first result.
