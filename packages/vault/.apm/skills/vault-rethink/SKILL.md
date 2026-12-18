---
name: vault-rethink
description: Audit vault rules, knowledge model, workflows or navigation against cases (Strukturaudit, Regelwerk prüfen). Use for system-level changes, not individual note integration.
compatibility: opencode
---

# Vault Rethink

Apply [vault rules](../vault-ingest/references/vault.md). Determine whether rules and tools still fit real cases. Seek the smallest evidence-backed improvement. This is a separate task, not a mandatory ingestion or integration phase.

In OpenChamber, use the optional `vault-openchamber` skill for a scope or proposal decision or structured result.

## 1. Scope and authority

Reviews are **read-only**. Explicit change requests authorize only specified work and necessary follow-ups, subject to local approvals. Model changes require a corresponding decision. Respect any named area, issue or tool. Otherwise survey three areas and investigate the strongest anomalies:

- Do rules, skills, templates and checks agree and support practical work?
- Can existing note types and contracts represent actual cases?
- Do navigation routes enable intended retrieval and understanding?

State depth and sample rationale. An overview is not a full audit. Ask before major expansion while continuing independent work.

## 2. Identify testable assumptions

Read relevant rules, skills, templates, Base definitions, plugin settings and checkers. Record governing file and section per assumption. Separate requirements from implementation. Use [validation](../vault-ingest/references/validation.md) for technical checks of saved notes, schema, templates, types or checkers. For a textual review, run technical checks only if required by local policy or the approved review scope.

Match each test to a hypothesis. Check path-length and link-type restrictions of reachability queries. Validators cannot establish source fidelity or valid reasoning. Confirm old reports and index suggestions against current files.

## 3. Examine cases

For content questions use [local search](../vault-ingest/references/technical-workflow.md) with objects, relationships, conditions and known paths. Personally check exact fields and links as needed. A review confined to known instructions can establish their content, not failure frequency.

For a general survey start with up to ten notes across types and areas. For specific problems prioritize affected cases. Seek comparable examples and counterexamples. If the first sample yields nothing actionable, take one more bounded sample, then report actual coverage. A requested full audit requires the entire named scope.

Temporarily record file, observation, affected rule, consequence and basis for confirmation. Age, sparse links, absent MOC membership and topical proximity alone are not defects. Verify supplied observations. Repeated reports or notes from one event may represent one case; without historical data report only current findings.

## 4. Separate action from cause

| Finding | Smallest candidate action |
| --- | --- |
| Misapplied rule | Local correction |
| Unclear placement or relationship | Specific `vault-reweave` target and reason |
| Uncertain coverage or support | Specific `vault-ingest` source and check |
| Recurring process problem | Adjust responsible skill or tool |
| Conflicting rules or demonstrated model gap | Precise contract revision |
| Insufficient evidence | Explain why no change |

Test each cause separately: misapplication, ambiguity, implementation drift or unsuitable rule. A local error can also be systemic. Group only comparable cases sharing a mechanism. Test alternative explanations. Three independent cases suggest recurrence but neither prove it nor authorize change. A direct rule conflict can justify clarification alone. Label weak hypotheses.

Test existing types and locations before proposing a model gap. Keep designs temporary; introduce types, fields or `kind` values only after the required decision. Navigation issues do not justify factual changes to Claims.

## 5. Propose and decide

Rank by concrete benefit and impact. Try local repair, clarification, corrected check or workflow adjustment before adding rules. For every proposal provide:

- Governing file and section, supporting case paths and precise replacement wording where possible.
- Expected retrieval, navigation, quality or workflow benefit and why smaller changes fall short.
- Side effects, rollback, necessary follow-ups and a testable success criterion with verification method.

For contract changes assess notes, skills, templates, Bases, settings and validators. Explain trade-offs. Reopen rejected proposals only with new evidence or explicit request. **Stop before writes on review requests.**

## 6. Implement authorized changes

Follow [edit safeguards](../vault-ingest/references/vault.md#edits) and applicable skill or OpenCode configuration guidance. Use `vault-reweave` for contextual edits and `vault-ingest` for source coverage. Test Base routes and query limitations, rule and skill consistency, references, positive and negative usage cases, and applicable [technical checks](../vault-ingest/references/validation.md#technical-changes).

Reread saved changes against success criteria. Separate immediate correctness from benefits requiring future observation. Report goal, actual scope, sample, limits, prioritized findings, evidence and causes, smallest changes, benefit and checks. Identify applied changes, blockers, open decisions and significant rejected changes with reasons. A justified no-change result is successful. Keep no permanent audit or methodology log in the vault.
