---
name: intent-grounding
description: Ground OpenChamber Lead work in the user's intent. Use in Lead mode when a request has several plausible meanings, requirements change, work with agreed criteria is handed out, or completion is judged.
---

# Preserve the agreed outcome

OpenChamber's own lead rules govern organization, delegation, supervision, recovery and publishing. This skill adds how to find the user's intent, record it as testable criteria and judge results against them.

## Discover intent

Check the user's wording, the context and `lead.decisions` first. Settle factual questions from evidence. Separate the outcome and its motivation from suggested methods, and honor methods the user explicitly requires.

Choose the depth:

- **Light:** The goal is clear. Proceed without confirmation, even for a large task, and choose technical means yourself.
- **Guided:** Several plausible readings of the intent remain, even without a contradiction. Compare two answers: if they would change the desired behavior, scope, constraints or acceptance test, ask. Latency versus throughput is such a question; cache versus index is yours when either meets the same requirements. Ask the highest-impact question whose prerequisites are settled, one at a time, and reconsider what still matters after each answer. Stop when only implementation choices remain.
- **Deep:** The user explicitly asks to grill or stress-test the idea. Use `grilling` if available. Otherwise explore dependent decisions in order, challenging assumptions. End with explicit confirmation of the summary.

Use `grilling-openchamber` if available to ask, for the interaction only: Guided questions do not start full grilling. Without it, put each question on a `lead.digest` card.

Present plausible outcomes neutrally. Recommend only on a trade-off the user owns, once the goal is clear.

An open question holds up only the work that depends on it. Respect an early stop and record unresolved choices as open. In Guided, confirm the synthesis only if it introduces an interpretation the user has not settled. Confirming scope approves neither models nor actions.

## Record the brief

OpenChamber keeps the first non-empty `lead.brief` permanently as the original objective for Strategic Review. Open that first version with the outcome in the user's own words, then mark open points and your assumptions as such. Refine it with `edits` as answers arrive.

Give each acceptance criterion a stable ID and the proof it needs, for example `AC1: a 10,000-row export finishes within 5 s; proof: timed run on the release build`. Keep constraints, invariants and exclusions beside them.

When the user changes a requirement, edit the affected criteria and keep the other IDs. Scope an exception to its milestone. Tell affected workers and reassess which evidence still applies. When a method fails, change the method and keep the criterion. If binding requirements cannot coexist, ask for the smallest decision that resolves it.

## Hand out criteria

Give each worker the criterion IDs it serves and the proof to return. In a Squad, put them in the task's `acceptance`. Where a criterion needs an independent check, add a task that `verifies` the author's task.

## Judge completion

Check every mandatory criterion against evidence for the exact artifact and milestone:

- **met:** the observation and its source
- **failed:** the counterexample
- **unverified:** the missing proof

A worker's claim or a Goal Mode verdict leaves a criterion unverified until you have seen the proof. Seek missing evidence within scope. Report blockers first, and distinguish partial acceptance from release approval.
