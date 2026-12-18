# Validation

For read-only reviews, perform the read-only checks required by applicable local policy or the request on the explicit approved review set, even if none of its files changed. Report missing required checks; keep technical results separate from fidelity and other substantive findings.

## Verify saved changes

Resolve the target vault's required checks, scopes, success criteria, tools and permissions before edits. Pause affected edits if a required check cannot run and no authorized equivalent satisfies the requirement. Apply [edit safeguards](vault.md#edits). After the last write:

1. Reread all changed files. Inspect the complete task diff including new files against the intended changes. Verify stored YAML, required fields, types and values, location, footnotes, file targets, headings, blocks, aliases and affected incoming links against actual files and local rules. Check source fidelity, attribution boundaries, canonical placement, reasoning and navigation separately. For Research verify source metadata, access, sentence-level citations, reciprocal links and resumability.
2. Run the required local checks at their prescribed scopes. For saved-note validation, use an explicit list of all changed knowledge notes and Research records by default. Check additional files only when required by applicable local policy or explicitly requested within scope. Without applicable files, skip that check and state what was actually checked or reused. Never pass an empty or omitted list that might audit everything.
3. If no checker is configured, perform and report the manual checks above and their limits. Do not claim plugin or cache validation. If a **required** checker, prerequisite or verification is unavailable, mark completion **BLOCKED** even after manual review. Preserve correct partial results. Correct in-scope errors and rerun affected checks after the final change.

## Example checker

Only for a confirmed matching setup: `System/pruefung/notizen.cjs` runs read-only in Obsidian with active Note Types (`filtered-file-commands`) and YAML from `System/pruefung/node_modules/`. Follow [tool rules](vault.md#tools-and-evidence). Supply exact vault-relative `.md` paths under `Notizen/` or `Recherchen/`, safely encoding filenames for both JavaScript and shell:

```bash
obsidian vault=vault eval code="(async()=>JSON.stringify(await require(app.vault.adapter.basePath+'/System/pruefung/notizen.cjs').audit(app,['Notizen/Aussage/Erste Notiz.md','Notizen/Entität/Zweite Notiz.md'])))()"
```

Verify JSON `vault`, exact `scope`, `ok` and `errors`, not just exit status. Separate unrelated findings. This checks saved YAML, permitted metadata, plugin types, flat type-specific storage, cache freshness, link targets, footnotes and technical contracts including Research web citations. It cannot establish meaning or coverage.

Only where authorized:

- Missing YAML dependency: confirm the directory and lockfile before `npm ci --prefix System/pruefung --ignore-scripts --no-audit --no-fund`.
- Wrong loaded configuration: `obsidian vault=vault plugin:reload id=filtered-file-commands`, then recheck.
- Stale metadata: allow processing, retry a bounded number of times, then inspect files and documented Obsidian options. A substitute cannot certify Obsidian resolution.

## Technical changes

Only for explicit schema, type, template or checker work. In the example setup run `node System/pruefung/schema.mjs` first and again after type or template changes; reload Note Types as needed. This checks definitions and templates, not notes. Resolve conflicts against domain rules. After checker changes run `npm test --prefix System/pruefung`. Keep saved-note checks separate.

In the original Note Types 1.15.1 setup, `System/pruefung/note-types-yaml.patch` preserves YAML strings containing colons, comment markers, quotes, newlines or dollar signs. The regression test checks the actual installed plugin, unversioned via `.gitignore`. Test after upgrades. If the bug returns and repair is authorized, personally run `git apply --check System/pruefung/note-types-yaml.patch` before `git apply System/pruefung/note-types-yaml.patch`. Apply only on success, retest and reload. Clarify divergent plugin layouts rather than forcing a patch or weakening tests.
