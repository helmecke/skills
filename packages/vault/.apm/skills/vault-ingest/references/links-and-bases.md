# Links and Bases

Apply [vault rules](vault.md) to all examples. Confirm local behavior before relying on version-specific output.

## Resolved links

Use explicit vault-relative paths:

```bash
obsidian vault=vault links path="Notizen/Themenkarte/Erneuerbare Energien.md"
obsidian vault=vault backlinks path="Notizen/Themenkarte/Erneuerbare Energien.md" counts format=json
```

`links` prints outgoing paths linewise, marking ` (unresolved)` targets. Read confirmed paths only. `backlinks` with `counts format=json` returns one object per referring `file` with string `count`. Count entries for referring files: `backlinks total` counts occurrences, while `links total` counts distinct targets including unresolved ones.

Check actual link sites. Source `authors` and `guests` may generate backlinks for authorship and participation rather than evidence or navigation. Locally allowed unresolved guest links generate none. Read relevant neighbors in full; counts prove neither support nor ingestion.

Inspect output even on successful exit. `Error: ...` is failure; correct syntax or path. Only confirmed empty results such as `No backlinks found.` (even with JSON) or `No links found.` indicate no links.

If the corresponding command is unavailable or fails, disclose why. For outgoing links read the source file; for incoming use authorized folder `grep` only then. Check short and path-qualified targets, aliases, headings and blocks for actual resolution. Verify unresolved references and spelling in files. A `search` failure neither triggers nor is required for this fallback.

## Query existing Bases

Use `glob` to locate the mapped Base (e.g. under `System/Bases/`). Read global and view filters, formulas, sort, limits and exact names before querying:

```bash
obsidian vault=vault base:query path="System/Bases/recent.base" view="Kürzlich geändert" format=paths
```

Use `format=paths` for selection, `format=json` for computed values and metadata. JSON includes `path` and may use localized display names as keys. Parse string numbers and booleans explicitly (`"false"` is not true); empty values may be `null`, link lists formatted wikilink text.

Choose a bounded view. Even paths-only graph formulas may scan everything. Prefer direct links for one note.

- `this` requires the intended context; CLI calls may lack it. Use explicit backlinks and read results. `base:views` uses the active file; inspect definitions for path-specific views.
- A limited view cannot prove absence. Example: `claim-moc-paths.base` checks only two hops where longer routes may be valid.
- “Quellen ohne Backlinks” in `raw.base` tests incoming links only. It cannot establish coverage.
- `Error: ...` for unknown files or views is not an empty set. When unavailable use permitted underlying file and link checks, stating limitations.

## Global diagnostics

Reserve `orphans`, `deadends` and `unresolved` for requested link audits. The first two may include technical files; `deadends` counts only resolved outgoing links. `unresolved counts verbose format=json` can include templates and technical documents. `count` is a string and `sources` joined text, not a path array. Inspect files directly rather than splitting on commas or creating every reported target.
