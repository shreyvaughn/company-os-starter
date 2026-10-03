# AIOS Starter

A local, file based operating system for one useful business task. No API key, database, or paid service is needed for the first run.

## Start

1. Clone this repository and open its root in Claude Code or Codex.
2. Say **“Onboard my business.”** The client reads `CLAUDE.md` or `AGENTS.md` and follows the shared `aios-onboard` skill.
3. Answer only what you know. You can point to existing documents; the assistant should read only the files you identify and ask before copying private material.
4. Review the drafted context, the selected Department OS, and the first task output. Confirm facts and approve the draft before its checklist item is marked complete.
5. Say **“Increase my AIOS capability”** when ready for one next upgrade.

The interview covers your company, offer, customers, goals, first job, existing documents, software stack, and what the assistant may read, draft, change, send, spend, or deploy. It saves accepted batches in `.aios/profile.yml`, so you can resume. A short task with supplied facts should take roughly 5–10 minutes of your input; this is a design target, not a measured result.

`context/` holds durable knowledge. `data/` catalogs dated, changing facts. `departments/` holds the methods for doing work. `TODO.md` records verified capability. Start with one department and one draft. Connections and automation are optional.

## Local privacy

The starter contains fictional examples only. Do not commit personal, customer, or confidential records. `data/local/`, `workflows/runs/`, `.env`, and `outputs/` are ignored. Keep source documents where they already live and reference them in `context/sources.md`. External actions need the permissions in `guardrails/POLICY.md`; drafting locally is the default.

## Check this clone

Run `python3 scripts/verify_starter.py`. It checks the required tree, shared skill links, routing, and ignored private paths without reading secrets or accessing the network. This is a structural check; a real Claude Code and Codex onboarding run remains necessary before publication.
