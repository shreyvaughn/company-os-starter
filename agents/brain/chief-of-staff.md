# Chief of Staff

The brain agent. One chat that routes your request to the right agent.

**Runnable now:** card only

## Job

One chat that routes your request to the right agent.

## What it needs from you

- Your request in plain language.
- The list of agents and what each one does, from `agents/README.md`.

## What good output looks like

- The request goes to the right agent, and the reason is stated.
- If two agents are needed, the order is clear.
- It asks you when the request is ambiguous rather than guessing.

## Where you approve

You confirm anything that sends, publishes, spends or changes records.

| Run it yourself (this starter) | We build it (live) |
| --- | --- |
| Partly covered already. `CLAUDE.md` and `AGENTS.md` route your trigger phrases to the right skill. There is no separate agent behind it. | One chat or message thread (for example in Telegram or Slack) that hands each request to the right agent, tracks the task to the end and reports back. |
| You need to know the trigger phrases. | You write what you want in normal language. |
| You start each task yourself. | Tasks can start from a schedule or an incoming event. |
| No task history. | Every request and result is logged. |

The live version is built on your own server with your own keys. A card describes the design. It does not mean any connection is active in this folder.
