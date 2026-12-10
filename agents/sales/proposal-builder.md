# Proposal Builder

Sales agent. Turns call notes into a proposal draft.

**Runnable now:** yes, say "Build a proposal"

## Job

Turns call notes into a proposal draft.

## What it needs from you

- Call notes, or the output file from the Call Analyst.
- Your offer and package names from `context/company.md`.
- The investment figures, which you supply.

## What good output looks like

- The problem is stated in the buyer's words from the call.
- The outcome, scope and timeline match what was discussed.
- The investment section is a placeholder for you to fill. No price is invented.
- The next step is one action with a date.

## Where you approve

You fill in the investment, review every section and send the proposal yourself.

| Run it yourself (this starter) | We build it (live) |
| --- | --- |
| Paste call notes or point to a Call Analyst file and say "Build a proposal". The skill writes a draft to `outputs/proposal-builder/`. You move it into your own document tool. | Starts from the deal in your CRM, builds the proposal in your branded template, and routes it for your approval before it reaches the client. |
| You copy the text into your template by hand. | Output lands in your proposal template or document tool. |
| Pricing is a blank you fill. | Pricing comes from your approved price list, with an approval step for any discount. |
| No tracking after you send. | Tracks when the proposal is opened and reminds you to follow up. |

The live version is built on your own server with your own keys. A card describes the design. It does not mean any connection is active in this folder.
