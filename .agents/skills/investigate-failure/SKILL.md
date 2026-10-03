---
name: investigate-failure
description: Diagnose a failed task or run and propose a reviewed repair.
---

# Investigate failure

Collect the smallest relevant error, run receipt, timestamps and expected behavior. Redact secrets and customer records. Reproduce with a safe local fixture where possible; distinguish observed cause from hypothesis. Propose a minimal repair, test it, and show remaining risk. Ask the owner to review the change before deployment, production data repair or external retry. Record a monitoring signal and delivery test only when actually exercised; otherwise leave monitoring Planned. Do not call a proposed fix self-healing until detection, test and review are evidenced.

Inputs: failed task and safe evidence. Owner: viewer. May modify task-local repair files, `monitoring/`, ignored run records and `TODO.md`. Permission: local diagnosis and test; production actions need approval. Completion evidence: evidence, test result, review status and next action. Next skill: `capability-review`.
