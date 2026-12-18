---
name: vault-reweave
description: Reintegrate existing knowledge notes, revise a synthesis or improve a note's retrieval routes (Nachintegration, Notizen verknüpfen). Excludes raw-source ingestion and system audits.
compatibility: opencode
---

# Vault Reweave

Apply [vault rules](../vault-ingest/references/vault.md). Aim for faithful canonical content, meaningful relationships and useful routes rather than more links. This is independent of normal ingestion.

In OpenChamber, use the optional `vault-openchamber` skill for a target decision or structured result.

## 1. Select targets

Reviews are **read-only**. Explicit revision or integration requests authorize targeted edits and necessary follow-ups within scope. Without a named note use [candidate selection](references/candidate-selection.md) in the named area or vault-wide. Wait for selection unless autonomous choice and revision were authorized.

New or expanded notes may reveal opportunities in older material. Prioritize later related ingests, unresolved scope differences or overloaded routes. Age, few links and missing MOC membership alone prove nothing. Ask before major expansion; continue independent work.

## 2. Read the relevant context

Read targets fully. Bundle paths, core claims, mechanisms, modality, conditions, scope and Entities for [local search](../vault-ingest/references/technical-workflow.md). Include older and newer notes. Follow relevant links and backlinks. When an MOC covers the area check curated candidates and existing routes. Repeat searches with variants for unresolved relationships or duplicates. Personally decide placement and relationships after full reads.

For **every starting Claim**, search this context for additional local sources of the same proposition, using knowledge notes, citations and specific leads. No vault-wide scan of raw material is required. External evidence needs a separate `vault-research` request.

## 3. Assess separately

- **Fidelity:** Even for review or link-only work, read the relevant passages in **every** already attributed raw Source for each starting Claim, with context. Compare title, description and body against each citation's actual subject, model, modality, conditions, time and scope. Check whether a source supports a proposal itself or merely its premises.
- **Canonical placement:** Check additional evidence candidates and every new or materially changed external statement in Claims and Entities against original local passages too. Compare propositions and profiles under their contracts. Distinguish an author's stance from a quoted counterposition. Identify inaccessible passages. Route full source reprocessing or coverage checks to `vault-ingest`.
- **Relationship:** Before new or expanded Syntheses, read every supporting Claim fully and test the inference. Check [ambiguous contradictions](../vault-ingest/references/integration-special-cases.md#ambiguous-contradictions). Leave unsupported changes open.
- **Navigation:** Identify a concrete retrieval or comprehension need and check whether an existing route already meets it.

## 4. Choose the smallest useful change

For each relationship explain “A connects to B because …”, when it holds, what cannot be inferred and what following it adds. Topic overlap, scores, link counts and unsupported analogies are insufficient. Distinguish missing relationships, weak presentation and missing access paths. Reuse existing Syntheses, Questions and routes when adequate.

- **No change:** Content and integration suffice or benefit is unproven.
- **Add evidence:** Cite verified additional provenance alongside only the supported clause. Follow local provenance rules including any original-video exception. Keep differing or conflicting claims distinct.
- **Clarify a Claim or link an Entity:** Anchor links to specific assertions. Preserve necessary personal, institutional and model framing when removing blanket attribution.
- **Revise or create a Synthesis:** Explain the relationship and its limits.
- **Consolidate or create an Entity:** Review previous uses, canonical profile details and justified links from plain text. Keep reusable arguments in Claims.
- **Sharpen or create a Question:** Clarify the established starting point and distinct research directions while leaving the question open.
- **Improve an MOC route:** Show added value under navigation rules; reciprocal links need independent benefit.
- **Split, merge, remove or move evidence:** Complete the [evidence map and diff](../vault-ingest/references/integration-special-cases.md#splits-merges-and-citations). Request protected operations separately.

For reviews, perform any required read-only [validation](../vault-ingest/references/validation.md), report specific proposals by file with dependencies, and stop without writing.

## 5. Save and verify

Apply [edit safeguards](../vault-ingest/references/vault.md#edits). Leave raw Sources unchanged. Finish dependent edits and [validate](../vault-ingest/references/validation.md) the final state. Check fidelity, canonical distinctions, citations, inferences and affected relationships, especially incoming links after reorganization.

Report targets, actual context, findings and actions or proposals per file. For starting Claims include existing and additional evidence checked, added or proposed citations and important rejections due to scope. Name related notes, rationale, benefit and plausible rejected connections. Include search limits, pending decisions and check results. A justified no-change outcome is successful.
