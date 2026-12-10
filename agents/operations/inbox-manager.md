# Inbox Manager

Operations agent. Sorts email by priority and drafts replies.

**Runnable now:** yes, say "Sort my inbox"

## Job

Sorts email by priority and drafts replies.

## What it needs from you

- A batch of emails, pasted into the chat or exported to a file.
- Your priorities for the week, from `context/preferences.md`.

## What good output looks like

- Each email lands in one bucket: reply today, this week, delegate or ignore.
- Each bucket has a one-line reason.
- Reply drafts for the top items are short and in your voice.

## Where you approve

Nothing is sent. You copy and send replies yourself.

| Run it yourself (this starter) | We build it (live) |
| --- | --- |
| Paste a batch of emails and say "Sort my inbox". The skill writes a priority table and drafts to `outputs/inbox-manager/`. You handle each email yourself. | Reads your inbox every 15 minutes, sorts new mail, drafts replies in place and flags what needs you. |
| A manual batch when you remember. | Always on, so mail is sorted as it arrives. |
| Drafts live in a file. | Drafts appear in your mail client as saved drafts. |
| No rules enforced. | Rules such as "never reply to X without asking" are enforced in code, with a log. |

The live version is built on your own server with your own keys. A card describes the design. It does not mean any connection is active in this folder.
