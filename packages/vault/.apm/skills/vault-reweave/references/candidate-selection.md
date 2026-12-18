# Candidate selection without a named note

Apply [vault rules](../../vault-ingest/references/vault.md). Use frontmatter and file metadata to compare long-unchanged knowledge notes with recent additions or changes. Prefer `updated`, falling back to modification time, distinct from creation. Start with up to ten older notes across types and areas, favoring areas of recent growth. No fixed age cutoff applies.

Prefer the existing [Base views](../../vault-ingest/references/links-and-bases.md#query-existing-bases) for filters and date logic. Verify actual names and limits before querying, for example:

```bash
obsidian vault=vault base:query path=System/Bases/reweave.base view="Am längsten unverändert" format=json
```

Include type-specific views and the recent comparison view (e.g. “Jüngster Zuwachs zum Vergleichen”). If unavailable or insufficient use permitted local metadata tools and state why. A capped view is a sample. Dates do not establish changed meaning or prior review.

Read the selection fully and apply [context search](../SKILL.md#2-read-the-relevant-context), explicitly including unlinked recent content beyond matching `topics`. Distinguish leads from confirmed opportunities. Rank up to five justified targets by overlooked relationships, scope differences, incomplete Syntheses or better routes. Give each path, last change, fully read context notes and specific reason.

If none qualify, examine one more bounded sample, then report actual coverage even with zero candidates. Never update `updated` merely for review. Wait for selection unless autonomous selection and revision were authorized.
