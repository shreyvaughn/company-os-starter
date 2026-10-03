---
name: capture-context
description: Capture company facts from owner answers or selected documents with sources and uncertainty.
---

# Capture context

Read only owner-selected documents and current `context/` files after existence checks. Extract the minimum company, offer, audience, North Star, near-term goal, customer need, working preference, and constraints needed for the first task. Prefer concise summaries and source links; do not copy raw private documents into this repo. Record each source location, document date, check date, owner, and allowed use in `context/sources.md`. Put uncertain statements under an explicit “Assumptions to confirm” heading, then ask the owner to confirm material claims. Date decisions in `context/decisions.md` only when the owner actually makes one. Keep live changing numbers in `data/` with an as-of date. Preserve prior confirmed facts when adding new evidence; flag conflicts for review.

Inputs: selected files and owner statements. Owner: viewer. May modify `context/company.md`, `customers.md`, `preferences.md`, `sources.md`, and confirmed `decisions.md`. Permission: selected local read and draft; owner review for accepted facts. Completion evidence: source links, dates or “unknown,” and a review prompt. Next skill: `build-department-os` or `do-first-task`.
