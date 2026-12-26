---
name: grilling-openchamber
description: Load whenever grilling runs in OpenChamber. Also use for neutral intent clarification or confirmation questions without starting a full interview.
---

# Grilling in OpenChamber

Handle how questions reach the user. The caller owns the questions, the stopping rule and the records. Using this adapter alone does not start `grilling`.

## Choose the round

- **Full grilling:** ask the whole frontier in one round. Hold back every question that depends on one still open.
- **Guided clarification or confirmation:** ask one question, the one most likely to change the rest.

## Choose the channel

| Session | Question | Channel |
| --- | --- | --- |
| Lead | Pick one of 2 to 5 options | One `lead.digest` question card per question |
| Lead | Multi-select, typed input or visual comparison | `openchamber_render` with `answerLater: true` |
| Ordinary | One question | `openchamber_render` with `awaitAnswer: true` |
| Ordinary | Several independent questions | One `openui-lang` block in the reply, then end the turn |
| `ownWork` | Any | `needs-decision` report to the parent with the question, alternatives, consequences and blocked work, then end the turn |

Ask each question in exactly one place. After placing cards or an `answerLater` page, use chat only for findings, assumptions and one line pointing to the open questions; their wording, options and recommendations stay on the card or page. After a wake or a partial answer, name the open questions by title and leave the existing cards in place.

Only if the channel's call fails or the user reports it unusable, ask the same round as chat text and accept the reply there.

Lead cards are read later without this conversation, so make `about` self-contained. Card answers are recorded in `lead.decisions` automatically. Record a page or chat answer in `lead.brief` as the user's.

## Match the question

Write in the user's language.

**Discovery** asks what the user wants. Show the concrete difference between plausible outcomes neutrally, even during grilling: no recommendation, leading wording or preselection. On a card leave out `recommended`; in a block make every button `"secondary"`. Allow multiple selection only when options can be combined.

```openui-lang
root = Stack([q])
q = Choice("q", [{label: "Lower latency", description: "One export finishes sooner."}, {label: "Higher throughput", description: "More exports finish per hour."}], "Which improvements matter?", true)
```

**Decision** settles a trade-off the user owns once the goal is known. Put the justified recommendation first, label it as recommended and state its cost beside the alternative's. Leave the selection open.

```openui-lang
root = Stack([q])
q = Choice("q", [{label: "Queue exports (Recommended)", description: "Keeps the UI responsive but users wait for a notification."}, {label: "Wait in the browser", description: "Immediate download but the tab must stay open."}], "How should users receive a large export?")
```

**Confirmation** summarizes the actual agreement, its boundaries and the remaining assumptions, then offers confirmation, correction or further exploration without a default. It covers only the stated scope.

```openui-lang
root = Stack([summary, q])
summary = Text("Reduce single-export latency while preserving the file format. Throughput changes are out of scope. Baseline timing is still unverified.")
q = Choice("q", ["Confirm this scope", "Correct the summary", "Explore further"], "Does this capture your intent?")
```

These three are `parameters.ui` programs for `openchamber_render`, passed without the fence. The form supplies the send button and the note fields.

**Several independent questions** in an ordinary session go in a fenced block, one uniquely titled Card per question. Each Button's value is its card's title. Use `"primary"` only for a recommended decision.

```openui-lang
root = Stack([a, b])
a = Card("Export delivery", [Text("Queueing keeps the UI responsive; waiting gives an immediate download."), Button("Queue exports", "primary", "Export delivery"), Button("Wait in the browser", "secondary", "Export delivery")])
b = Card("Export retention", [Text("Longer retention allows repeat downloads but uses more storage."), Button("Delete after 7 days", "secondary", "Export retention"), Button("Keep until deleted", "secondary", "Export retention")])
```

## Interpret the reply

`shown: true` without an answer is not a choice. From a form, read `data.values.q` (a label or a list), `data.notes.q` and `data.note`; each is optional. A note alone is an answer.

Apply explicit corrections and qualifiers. If a pick and its note conflict without a clear correction, clarify just that conflict. A request to correct without details is not approval.

A round can come back partly answered: keep the unanswered questions open. If `answered` is false, use the user's chat reply when there is one; otherwise treat it as dismissed, leave the question open and stop prompting. On "stop" or "enough", end the interview and return what is settled and what is unresolved. "Go ahead" counts only for an unambiguous agreed scope.

Return the answers and conditions to the caller. Recompute the frontier before the next round, dropping questions already answered or made irrelevant.

## After full grilling

Once the user confirms the shared understanding, offer one place to record it.

**The project uses OpenSpec** (it has `openspec/config.yaml`) and the outcome is a change to it: offer to create the OpenSpec change, in Plan mode too, and skip the plan offer. If the user already asked for the change, create it without offering. Use the project's OpenSpec skill for new proposals, and carry over the acceptance criteria, exclusions, decisions with reasons, and open points.

**Otherwise,** offer to save it as a plan if `openchamber_knowledge` is available. On yes, call `knowledge.save` with `kind: "plan"`, then `knowledge.show`. This works in Plan mode too.

Write the plan so it stands alone: a session or goal that implements it sees none of this interview. Give it a `#` title, a `## Steps` heading with one `- [ ]` item per coarse step, then the outcome, acceptance criteria with their proof, constraints, exclusions, decisions with reasons, and open points. Saving a plan does not start its implementation.
