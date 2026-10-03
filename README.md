# AIOS Starter

A skill-led AI operating system starter for your business based on OsmoSync's current setup.

AIOS Starter gives Claude Code or Codex a structured place to capture business context, configure one useful way of working, and produce a reviewed local draft. The first task needs no API key, database, or paid service.

## Get started

1. Clone this repository and open its root folder in Claude Code or Codex.
2. Say **“Onboard my business.”** The client follows the `aios-onboard` skill from `CLAUDE.md` or `AGENTS.md`.
3. Answer in short batches. Unknown answers can stay unknown. You may name existing documents for the assistant to inspect; it should check only selected files and ask before reading sensitive material.
4. Review the captured facts and assumptions, the one configured department method, and the first task draft. Correct facts and give explicit feedback before the result is recorded as accepted.
5. To choose one improvement based on what the first task exposed, say **“Increase my AIOS capability.”**

Onboarding asks about your company, offer, customers, goals, first job, source documents, software, preferences, and permissions for reading, drafting, changing, sending, spending, or deploying. Accepted interview batches are saved in `.aios/profile.yml` so you can resume. A short task with supplied facts is designed to take about 5–10 minutes of your input; this is a design target, not a measured result.

## Included skills

The skills live in `.agents/skills/`. The `.claude/skills/` entries link to the same skill directories, so Claude Code and Codex use the shared instructions.

| Skill | What it does |
| --- | --- |
| `aios-onboard` | Interviews you, captures the minimum context, configures one department, guides a first local deliverable through review, and recommends one next capability. |
| `capture-context` | Records the minimum useful company, customer, preference, decision, and source context with dates and uncertainty; keeps original private documents at their source. |
| `build-department-os` | Configures one department method from your actual steps, quality criteria, output format, and review points. The department starts as a template. |
| `do-first-task` | Creates one small, source-grounded local draft, checks it against the department method, lists assumptions and gaps, and requests your review. |
| `capability-review` | Checks files and receipts as evidence, updates `TODO.md` with Planned, Configured, or Verified status, and selects exactly one next upgrade. |
| `connect-data` | Catalogs one changing data source and, with permission, verifies a small read and its freshness. External reads require your approval. |
| `connect-tool` | Documents and dry-runs one narrowly scoped action tool. External writes, sends, and spending require your explicit approval. |
| `build-run` | Turns repeated work into a human-invoked script or workflow, with duplicate and failure handling checked on a safe local fixture before it is marked Verified. |
| `investigate-failure` | Diagnoses a failed task from limited, redacted evidence, tests a proposed local repair where possible, and records remaining risk and review status. |

These are guided workflows. A skill or documented integration does not mean that a live connection, scheduled automation, production monitor, or external action is already active.

## How the files fit together

- `context/` holds durable company facts, preferences, decisions, and source references. Keep confirmed facts here; label assumptions and link to original documents instead of copying sensitive raw material.
- `data/` catalogs changing facts with an as-of date, read time, freshness, permission, and limitations. The included source catalog is an example until you configure a real source.
- `departments/` contains starter methods for brand, design, marketing, operations, product, and sales. Configure one department for the first task; templates are not your company policy until you review and customize them.
- `workflows/` describes repeatable work, its trigger, inputs, outputs, approval points, retries, duplicate handling, and last verified run. Examples are starting points; workflows are human-invoked unless you separately configure and approve another runtime.
- `api/` documents a selected provider and its scope, cost, limits, dry run, idempotency, and rollback. No tool is connected by default.
- `guardrails/` describes local reading and drafting defaults and the approvals required for external or consequential actions.
- `monitoring/` holds monitoring guidance. It does not mean monitoring is running.
- `TODO.md` tracks capability from evidence. The starter begins with capability layers Planned; mark a setup Configured after setup and Verified only after its proof-of-done check succeeds.
- `outputs/`, `data/local/`, `workflows/runs/`, and `.env` are local ignored paths for drafts, fetched records, run receipts, and credentials. Keep private business material out of Git.

The capability checklist groups improvements into Context, Operations, Now (changing data), Tools, Runs, Oversight, and two optional areas: Locationless access and Self-healing. The capability review picks one next area from the actual bottleneck and states its dependency and proof of completion.

## Privacy and approvals

The included examples are fictional. Keep source documents where they already live and reference them in `context/sources.md`. Do not commit personal, customer, confidential, or credential data. Real credentials belong in the ignored local `.env`; `.env.example` requires no values for onboarding or the first draft.

Local drafts are the default. Ask for explicit owner approval before reading sensitive material, copying raw records, accessing an external data source, sending, publishing, spending, deploying, writing production data, changing access, or taking a destructive action. A policy document describes these gates; it does not by itself prove a tool technically enforces them.

## Check this clone

Run `python3 scripts/verify_starter.py` for an offline structural check of required files, department folders, shared skill links, onboarding routes, and ignored private paths. It does not read secrets or access the network. This check does not replace trying a real Claude Code and Codex onboarding run before publication.
