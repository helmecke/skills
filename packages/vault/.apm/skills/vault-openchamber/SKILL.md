---
name: vault-openchamber
description: Present vault workflow decisions and structured results in OpenChamber when its native UI is available. Load alongside the selected vault workflow.
compatibility: opencode
---

# Vault interaction in OpenChamber

Use the active vault skill to decide whether to ask, read, write, or stop. This companion changes only how the conversation is presented. Without a usable OpenChamber tool or UI, ask and report in chat.

## Decisions

Present one blocking decision in the [applicable chat language](../vault-ingest/references/vault.md#language) using `openchamber_render` with `parameters.ui` and `parameters.awaitAnswer: true`. Use a `Choice` for real alternatives; use the form's note field for an answer outside those options. Keep questions that are entirely open-ended in chat. Ask for the exact required approval when an operation is protected. A scope choice is not approval for edits, commits, external transmission or automation.

```openui-lang
root = Stack([q])
q = Choice("scope", ["Named folder", "Entire vault"], "Which scope should I use for this review?")
```

Read `data.values?.scope`, `data.notes?.scope` (use the actual field name) and `data.note` as one reply. Either note can be the entire answer. Carry the notes' conditions forward and ask only if a material conflict remains. If the person answered in chat, use that answer. Dismissal, no answer, or a refused tool call gives no authority; use chat when appropriate and keep blocked actions blocked. Never use `answerLater` for a blocking decision.

In Lead mode, follow the lead's intent-grounding guidance and reuse recorded scope and decisions. A child or `ownWork` session does not address the user or wait on forms; return unresolved decisions to the parent with the question, options and impact. Follow the session's reporting rules.

## Match the active workflow

- **Ask:** Answer a simple lookup in prose with adjacent citations; use a structured block only when comparing supported findings helps. Ask about material ambiguity only; do not make depth a form by default.
- **Refine:** Keep the open question and formulation in chat. Use a choice only when distinct interpretations already warrant a consequential decision; leave room for another interpretation in the note.
- **Research:** Present viable research directions when selection is required, or an exact external-disclosure decision when required. For structured results distinguish verified findings, leads and gaps.
- **Ingest:** Present duplicate or attribution decisions with paths and uncertainty. Keep ingestion paused where the workflow requires it. Group placements and verification results when useful.
- **Reweave:** Present target choices and their retrieval benefit when selection is required. Report relationships, scoped edits or proposals and checks.
- **Rethink:** Present material scope or proposal decisions. Group findings by governing rule, evidence and consequence; proposals still follow the workflow's authorization gates.

Use native `openui-lang` blocks for structured results, with [chat file links](../vault-ingest/references/vault.md#links) adjacent to the claims they support. Use concise Markdown for ordinary answers or when native blocks are unavailable or cannot render the required link convention. Keep vault content within the authorized session; never share a page or send it to other recipients through this companion.
