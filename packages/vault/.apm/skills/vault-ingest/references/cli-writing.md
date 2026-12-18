# CLI write hazards

Prefer targeted patches. [Edit permissions](vault.md#edits) and [validation](validation.md) apply with any tool. These observations are version-specific. For approved `rename` and `move`, Obsidian updated incoming wikilinks including display names in the tested setup; verify locally.

## Files and text

- `create` on an occupied path may produce a numbered duplicate. Check path and title beforehand and actual returned path afterward. `overwrite` requires full replacement approval.
- `create`, `append` and `prepend` interpret newline and tab escapes. `create` even converted literal `\n` and `\t` and normalized spacing after frontmatter. Patch code, paths and significant backslashes.
- `heading` can target a section. A missing heading caused `append` to fail without changing the file. `prepend` preserved leading frontmatter. Check section boundaries and all affected content. Patch sentence corrections and ordered footnotes.

## Frontmatter

`property:set` and `property:remove` preserved body and unrelated values in tests but may reserialize YAML. Inspect the diff. `property:set type=...` may change vault-wide `.obsidian/types.json`: `type=list` even changed `aliases` to `multitext`, and a list without `type=` could register a global type. Patch routine lists and dates. Require explicit scope for configuration changes.

For authorized property writes, pass lists as JSON arrays to preserve embedded commas. Plain commas split items; semicolons do not. An empty string keeps the key; `property:remove` deletes it. Verify stored YAML type, value, body and configuration diff regardless of exit code. Compare actual file contents: `properties` and `property:read` may include inline `tags`, and linewise `property:read` lists are neither YAML nor JSON arrays.
