---
name: vault-ingest
description: Integrate a stored raw Source or the current chat, or check prior ingestion (Quellenaufnahme, Chat erschließen, Quelle nachprüfen). Excludes summaries and isolated edits.
compatibility: opencode
---

# Vault Ingest

Give each selected contribution one canonical home. Apply [vault rules](references/vault.md) and local Claim, Entity, provenance and integration contracts. For a check-only request, perform the comparisons and report proposed changes without writing.

In OpenChamber, use the optional `vault-openchamber` skill for an ingestion decision or structured result.

## 1. Identify content and evidence separately

- Without arguments use the current conversation up to invocation. Explicit scope wins. Use the specified or unambiguously implied existing raw Source. A missing or unreadable specified file blocks the task.
- For chat, read both the conversation and the entire evidence file; the latter need not contain the chat. Without a specific evidence target use the vault's configured personal Source. For personal contributions require a confirmed contributor mapping to Source, footnote and wikilink. If absent or unclear, ask; never infer identity from account, environment or examples. Keep others' statements tied to their original sources. Agent output is neither user input nor external evidence; design ideas need explicit user adoption.
- Resolve missing inputs before editing. Never fetch raw material, alter source text or copy chat into a Source. Process multiple inputs sequentially, including earlier results in later comparisons.

**Duplicate gate before any write:** Check **all** incoming raw Sources against the source collection and one another, including renamed and redated copies. Search stable original IDs, URLs stripped of irrelevant playback/tracking parameters, titles and distinctive passages. Verify identifiers and stored text. The same publication or raw text in another file counts; distinct versions, similar independent accounts, reprocessing one file and reusing a chat evidence target do not by themselves.

**Stop the entire batch immediately** for a duplicate or plausible unresolved identity, even if discovered later. Give paths, evidence and uncertainty. Ask which file to cite or whether to skip ingestion. Until explicitly decided, make no further ingestion changes, stage nothing and commit nothing. Evidence selection never authorizes source modification or deletion.

## 2. Read before selecting

Before substantive comparison or durable writes, read the whole input, in contiguous sections if long. Disclose excerpts or truncated history and clarify incomplete scope; claim coverage only for the agreed available material. For chat, assess the conversation itself. Identify main arguments and additional propositions meeting the local relevance threshold. Retain necessary reasons, examples, conditions, contradictions, uncertainties and key selection reasons temporarily.

## 3. Compare and place

Use the [local search](references/technical-workflow.md) with source path, selected claims, model, modality, conditions, time, scope and ambiguous context. Include Claims from related Sources and this batch. Use context to resolve doubtful independent value. Wait for comparison before dependent writes. Personally decide placement after full reads; state the shared content and decisive difference for close matches.

| Finding | Action |
| --- | --- |
| Same proposition, independent support | Add provenance only beside the supported clause, even if the rest of the note differs. |
| Same claim, additional reason or example | Enrich the canonical note only with necessary or independently useful attributed detail. |
| Incidental detail with no independent or argumentative use | Leave in the Source. |
| Profile or context only | Reuse, create or defer an Entity; handle profile discrepancies there. |
| Different subject, modality, condition or scope | Assess independent reuse before creating a Claim. |
| Common core bundled with independent extras | Consider splitting before duplicating. |
| Conflicting reusable Claims | Represent the relationship in a Synthesis. |
| Topic overlap alone | Infer neither identity nor support. |
| Already covered from this Source | Reuse without rewriting. |

Resolve strong overlaps before affected creations. Continue independent work without quotas. Before splitting, merging, moving or removing citations use the [evidence map](references/integration-special-cases.md#splits-merges-and-citations).

Check for evidenced missing `guests` under local source rules. Match identities against existing notes. Propose exact additions per Source, flagging ambiguous names or unresolved targets. Only separate explicit approval permits that frontmatter change; verify unchanged body and other metadata. Pending approval need not delay ingestion.

## 4. Write and integrate iteratively

Follow [edit safeguards](references/vault.md#edits) for each resolved placement. Check against the source immediately before writing. State claims directly, preserving person, model and modality. For additional provenance alone add sentence-level references and footnote definitions. Apply local evidence boundaries, including any original-video exception for reaction videos.

For new or materially expanded Claims, check Entities, Syntheses, Questions and MOC routes. Compare previous plain-text uses and add justified links when establishing an Entity. Read every supporting Claim fully before synthesis. Confirm contradictions against original wording in context; resolve [ambiguous references](references/integration-special-cases.md#ambiguous-contradictions) first. Preserve genuine disagreement and each side's scope; unresolved attribution or support must be clarified.

For each new or expanded route state the relationship and retrieval benefit, then check whether existing routes suffice. Apply local thresholds to the coherent topic area, not to the batch. Create Questions and navigation only when warranted. Finish all required follow-ups.

## 5. Verify the saved result

Personally compare the complete input again with the actual canonical locations. Check omissions against relevance, unsupported additions, lost reasons, examples, qualifications, opposing views, scope and quotations. Check Entity links in sentence context and quantifiers and modality across title, description and body. Confirm reused evidence even when nothing changed.

For close new matches, specializations or splits, repeat search with different terms, current state and affected paths. Finish any evidence-map diff and verify affected inbound links and prior routes still serve their purpose. Run [validation](references/validation.md) on the final changes. For an [authorized local commit](references/vault.md#git), include fully processed Sources, including pre-existing untracked or modified Sources, only when the scope specifically includes them. Recheck their contents against the reviewed versions before staging. Permission to include a Source does not authorize editing it.

## Report

Summarize new and enriched notes, relationships, key choices, grouped omissions and why, guest proposals, split destinations and removed attributions with reasons. Include unclear passages, search limits, omitted checks and next decisions. Stop repeated failures without progress.

- **PASS:** Complete agreed reading, justified selection, faithful coverage of selected arguments, integration and all required checks. A sound alternative to semantic search warrants disclosure, not failure.
- **WARN:** Only a demonstrated technical false positive remains. Give the exact diagnostic and reliable independent proof of the property.
- **BLOCKED:** Missing input, substantive gap, unresolved error or decision, or missing required check. A required unavailable validator cannot yield PASS or WARN.
