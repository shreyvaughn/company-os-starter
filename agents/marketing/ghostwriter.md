# Ghostwriter

Marketing agent. Writes posts in your voice from your context.

**Runnable now:** yes, say "Write a post"

## Job

Writes posts in your voice from your context.

## What it needs from you

- A topic and a channel (LinkedIn, X, newsletter or other).
- Your voice and audience, from `context/company.md`, `context/customers.md` and `context/preferences.md`.

## What good output looks like

- The post sounds like you, using your preferences and phrases.
- It makes one point and fits the channel.
- It lists which context lines it used, so you can check each claim.
- It contains no result, number or customer story that is missing from your context.

## Where you approve

You review and edit the post. You publish it yourself.

| Run it yourself (this starter) | We build it (live) |
| --- | --- |
| Say "Write a post", give a topic and channel, and the skill writes one draft to `outputs/ghostwriter/`. You review, edit and post. | Takes topics from the Trend Spotter, drafts a week of posts in your voice, passes them through the Quality Reviewer, and queues them for your approval. |
| One post per request. | A weekly batch is drafted automatically. |
| Your voice depends on what you wrote in `context/`. | Learns from the posts you approved and edited. |
| You publish by hand. | Approved posts are scheduled through your connected publishing tool. |

The live version is built on your own server with your own keys. A card describes the design. It does not mean any connection is active in this folder.
