# Bookkeeper

Operations agent. Categorises transactions and flags anomalies.

**Runnable now:** card only

## Job

Categorises transactions and flags anomalies.

## What it needs from you

- A transaction export from your bank or accounting tool.
- Your chart of accounts or categories.
- Rules you already follow, such as how you categorise a given vendor.

## What good output looks like

- Each transaction has a category and the reason for it.
- Unusual items are flagged: duplicates, sudden increases, unknown vendors.
- Totals per category add up to the export total.

## Where you approve

You or your accountant review the categories and every flag. Nothing is posted to your books.

| Run it yourself (this starter) | We build it (live) |
| --- | --- |
| Thin self-serve version. You paste a small export with account numbers removed and Claude Code or Codex suggests categories. Large files and real financial records need more care than a chat session provides. | Reads transactions from your accounting tool with read-only access, categorises them by your rules, flags anomalies and prepares entries for your accountant to approve. |
| You check the arithmetic yourself. | Totals are reconciled automatically against the source. |
| A one-off export. | Runs daily or weekly. |
| No audit trail. | Every categorisation is logged with the rule that applied. |

The live version is built on your own server with your own keys. A card describes the design. It does not mean any connection is active in this folder.
