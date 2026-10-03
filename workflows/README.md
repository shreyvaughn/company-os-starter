# Runs

A workflow entry records owner, trigger, input, steps, output, approval points, retry rule, duplicate key, failure signal, and last verified run. First-run workflows are human-invoked skills. Prefer a short script for deterministic repeat work. Use durable orchestration only when recovery and recorded state justify it. Store run records in ignored `workflows/runs/`.
