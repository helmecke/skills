# Local search

Before searching, apply [vault, language and tool rules](vault.md). Examples describe one installation; substitute verified names. Choose by information needed:

- Known target, incoming or outgoing references: go directly to [links](links-and-bases.md#resolved-links), including for Syntheses and MOCs. Combine independent path lists by union or intersection. A folder regex for `[[Ziel A]]` and `[[Ziel B]]` is still a backlink query.
- Unknown candidates, even by name, title or regex: use content search below.
- Known file: `read` or `grep` that file for exact text, headings, identifiers, links or YAML. Resolve complete known filenames and check collisions with `glob`. Searching a type folder or `*Konformität*` for candidates belongs to content search.

## Find and read candidates

Group related searches. Start with semantic search via `smart-lookup` and `smart-lookup-cli` where available. Vary short technical terms and context:

```bash
obsidian vault=vault smart-lookup:search query="konkrete Fachbegriffe mit Kontext" limit=10 type=sources
```

Check JSON `ok`. Limit each query to ten results. `type=sources` covers indexed files, not just `Quellen/`; classify and read by `path`. `score` ranks, never proves identity or relevance. Optional `type=blocks` can repeat files; technical `subpath` values like `#---frontmatter---` need not be Markdown headings.

For weak results rephrase and supplement with literal Obsidian search. If semantic search or its index is unavailable, disclose this and continue directly:

```bash
obsidian vault=vault search query="Suchbegriff" path=Notizen limit=10 format=json
```

- Use `query="Konformismus OR Konformität"` for alternatives, `query="file:Konformität"` for titles and `query="content:/Konformismus|Konformität/"` for content patterns. Windows Git Bash can rewrite `query="/Konformismus|Konformität/"` as a path, causing `Operator "c" not recognized`.
- Quote phrases inside the value: `query='"Erneuerbare Energien"'`. Even quoted searches can normalize `René`/`Rene`, `für`/`fur` and `Straße`/`Strasse`. Vary concepts instead of redundant spellings. Verify exact text on disk.
- Refine capped queries. Do not assume GUI relevance order unless documented. `search:context` with the same parameters and `format=json` returns `file` and `matches` with one-based `line` and possibly trimmed `text`. Use it for selection, not editing.
- Check syntax with `obsidian help smart-lookup:search` or `obsidian help search`. Correct syntax errors; vary weak or empty queries. Neither is an outage. Use authorized local file search for discovery only if `search` or `search:context` is unavailable or actually fails. Report the missing capability or failed command and error. Install no new service.

Read relevant files fully, including decisive neighbors. Use [links and Bases](links-and-bases.md) and MOCs as needed. Follow up on open relationships and duplicates. Return evidence and limits per [search responsibilities](vault.md#tools-and-evidence). Search limitations and required [validation](validation.md) are separate; search-only tasks need no change audit.

## Structure and metadata

Read short rules such as `System/regelwerk.md` directly. For long files with unclear boundaries, `obsidian vault=vault outline path="bekannter/pfad.md" format=json` gives headings, levels and one-based lines. Read relevant sections and subsections fully.

For preliminary selection only, `obsidian vault=vault properties path="bekannter/pfad.md" format=json` exposes metadata such as `type`, `kind` and `updated`. `tags` may include inline tags. Check exact YAML in the file. `No frontmatter found.` is text, not JSON; `Error: ...` is failure.
