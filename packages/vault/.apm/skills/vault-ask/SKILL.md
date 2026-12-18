---
name: vault-ask
description: Answer questions from existing vault knowledge, including an opening question (Bestandsfrage, Was steht im Vault?). Explicit research, learning, thought clarification, ingestion and editing requests take precedence.
compatibility: opencode
---

# Vault Ask

Work read-only in chat. Apply [vault rules](../vault-ingest/references/vault.md) for language, scope and search. A question authorizes neither web research nor note changes.

1. Carry forward the question, conditions and preferences. If a missing detail determines the search, ask one clarifying question and wait. Unless depth is already explicit, ask “Quick answer or full summary?” before searching. Use `openchamber_render` with `ui` and `awaitAnswer` when available, including the response note, or ask directly. Keep that choice across questions until changed.
2. Bundle distinct subquestions, mode, terms, people, models, dates and known paths in the [local search](../vault-ingest/references/technical-workflow.md). Prioritize knowledge notes. MOCs orient; distinguish supplementary raw Sources and Research records from integrated knowledge. Reading them is not ingestion.
   - **Quick:** Finish a targeted core search. Resolve or disclose material limitations and counterpositions, even in a short answer.
   - **Full:** Investigate reasons, connections, qualifications and opposing positions for every material subquestion. Stop at relationships that help answer it.
3. Check coverage and personally read decisive notes fully in both modes. Resolve critical gaps with focused follow-ups. Lead with the answer and place clickable Markdown file links beside each supported sentence or paragraph. Preserve scope, modality, conditions and attribution. Label inferences and link their premises; stored assertions need not be independently verified.

Keep quick answers short. Organize full summaries by subquestion, ending with remaining gaps. If evidence falls short, state what was checked, what remains unanswered and why. Give useful partial answers without claiming exhaustive coverage or filling gaps from model knowledge. Offer `vault-research` only as an explicit next assignment.
