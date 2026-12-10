# Lead Hunter

Sales agent. Finds companies showing buying signals.

**Runnable now:** card only

## Job

Finds companies showing buying signals.

## What it needs from you

- Your ideal customer in a few lines (industry, size, role of the buyer), already in `context/customers.md`.
- The signals that mean a company is ready to buy (for example hiring for a role, a new funding round, a tool they just adopted).
- A list of companies or a place to look, if you have one.

## What good output looks like

- Each lead names the company, the person to contact, and the signal that put it on the list.
- Every signal has a source and a date, so you can check it in a minute.
- Companies outside your ideal customer description are left out and the reason is shown.

## Where you approve

You approve the list before anyone is contacted. Nothing is added to a CRM or sent without your yes.

| Run it yourself (this starter) | We build it (live) |
| --- | --- |
| Thin self-serve version. You paste a list of companies or job posts you found yourself, and Claude Code or Codex scores each against your customer description and your signals. It does not search the web for you or watch for new signals. | Searches lead data sources on a schedule for your signals, checks each lead against your customer description, removes duplicates, and writes approved leads into your CRM. |
| You run it each time you remember to. | Runs weekly or daily on your own server. |
| You copy the results into your own sheet. | Leads arrive in your CRM with the signal, source and date attached. |
| No record of what was found last week. | Logs every run, so you can see what was found, skipped and why. |

The live version is built on your own server with your own keys. A card describes the design. It does not mean any connection is active in this folder.
