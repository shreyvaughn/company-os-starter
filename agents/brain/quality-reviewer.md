# Quality Reviewer

The brain agent. Checks every agent output against your rules before you see it.

**Runnable now:** card only

## Job

Checks every agent output against your rules before you see it.

## What it needs from you

- Your rules: tone, banned phrases, claims you can and cannot make, formatting.
- The output to check.

## What good output looks like

- Each rule is checked and the result is listed as pass or fail.
- Failures say which line broke which rule.
- Claims without a source in `context/` are flagged.

## Where you approve

You make the final call. The reviewer reports, and you decide.

| Run it yourself (this starter) | We build it (live) |
| --- | --- |
| Paste an output and your rules and ask Claude Code or Codex to check it. The skills in this starter also check their own work against your `context/` files, but there is no separate gate. | Every agent output passes through the reviewer automatically before it reaches you, and failures are sent back for repair. |
| You remember to ask for a check. | The check runs on every output. |
| Rules live in your head or a note. | Rules are written once and enforced in code. |
| No record of failures. | Failure rates are logged per agent, so weak spots are visible. |

The live version is built on your own server with your own keys. A card describes the design. It does not mean any connection is active in this folder.
