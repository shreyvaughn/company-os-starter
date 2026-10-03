---
name: build-run
description: Turn repeated work into a checked human-invoked script or workflow.
---

# Build run

Start with the simplest repeatable method. Define owner, trigger, inputs, output, permission gates, duplicate key, retry limit, failure signal and receipt in `workflows/`. Prefer a deterministic script for stable steps; use a hybrid or agentic workflow only when decisions require it. Use a durable runtime such as Temporal only if recovery and recorded state justify the dependency. Run a safe local fixture, including duplicate and failure cases, before marking the run Verified. Store run output in ignored `workflows/runs/`; do not schedule or activate an external action without explicit approval.

Inputs: repeated task and owner method. Owner: viewer. May modify `workflows/`, ignored run data and `TODO.md`. Permission: local test by default; external activation needs approval. Completion evidence: trigger, result, duplicate and failure checks. Next skill: `capability-review`.
