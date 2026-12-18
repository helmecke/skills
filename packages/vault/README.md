# Vault skills

Install this APM package as a unit. The six workflows share the vault rules
and references in `vault-ingest`; the package also includes the optional
`vault-openchamber` interaction companion. APM installs the three pinned
Obsidian skill dependencies. The workflows work in ordinary chat; they do not
require OpenChamber or its integrations.

- `vault-ask`: Answer from stored notes. Simple factual questions get a concise
  cited answer by default; explicit or established session depth wins.
- `vault-refine`: Clarify the user's own thinking in chat.
- `vault-research`: Investigate external evidence under the user's scope and
  disclosure permissions.
- `vault-ingest`: Integrate existing raw Sources or an authorized conversation.
- `vault-reweave`: Improve existing notes and their relationships.
- `vault-rethink`: Audit how vault rules and structure work on actual cases.

The companion uses native OpenChamber forms for consequential choices and
native blocks for useful structured results. It follows the active skill's
authorization rules and falls back to chat. A child returns unresolved
decisions to its parent.

## Adopt vault instructions (optional)

The [AGENTS.md template](templates/AGENTS.md) holds local policy; the
[knowledge-model template](templates/knowledge-model.md) holds role contracts
for use on demand. In this repository they are examples only. APM installs
the skills without copying or activating either template.

1. For a new vault, adapt `AGENTS.md` at its root and put `knowledge-model.md`
   beside it. In an existing vault, merge only useful sections into its
   current rules and point to its existing contracts, or to the adapted
   model file. Update the Markdown paths and section anchors if you move or
   rename that file. Keep the model out of always-loaded instructions.
2. Resolve placeholders against actual folders, templates, metadata, link
   formats, permissions and validators. Keep existing labels and verify
   the mapped roles rather than creating parallel folders. Separate chat
   language and links from note language and links. Review any standing Git
   approval independently: installing skills or adopting a template grants
   none. An existing explicit, applicable user-approved local commit policy
   can still apply within its scope after validation.
3. Before changing skill sources, check for same-ID local copies. Under
   [OpenCode V2 skill precedence](https://opencode.ai/docs/skills#precedence),
   project `.opencode/skills` loads after and wins over `.agents/skills`,
   the default APM OpenCode deployment path. An explicit `skills` config
   entry can win over both. Keep an intentional override, or move its
   local policy into the vault instructions and retire the stale copy from
   discovery. A package update alone will not change a shadowed skill.
4. Update hard-coded skill paths in `AGENTS.md`, agent profiles, commands and
   other references to point to the chosen installed location. Prefer skill
   IDs for invocation. Check the effective skill and reference path within
   the vault's OpenCode Location; then try a read-only question and verify
   its lookup depth, citations and language.

## Optional read-only discovery agent (OpenCode V2)

[Example permissions](examples/vault-discovery.opencode.jsonc) are for an
isolated project opened at the synthetic vault root (`evals/fixture`). They
are examples outside APM's skill directory. Installing the package does not
activate them.

To adapt the example, use the vault or an approved snapshot as the OpenCode
Location. Merge the `vault-discovery` agent into that project's `opencode.jsonc`
and replace the allowed paths with the minimum trusted note and rule paths.
Use relative paths from the Location; prefer exact filenames when practical.
The [V2 permissions](https://opencode.ai/docs/permissions) example denies all
actions first, then allows only matching `read` paths. `*` spans subdirectories.
`glob` and `grep` stay denied because their permission resources are the
pattern or regex, not the directory searched. With this profile, give the
scout exact allowed files; search locally in the main session when discovery
needs other tools. Leave shell, edits, external access, and delegation denied.

Confirm the effective agent and rules in your client before use. This example
scopes tool actions; it does not control provider data handling. Use only a
processing location and model authorized for the material. The main agent
independently reads decisive evidence regardless of who discovered it.

## Optional OpenChamber audit workflow

[`vault-rethink-audit.js`](examples/vault-rethink-audit.js) is a manual,
read-only evidence collector for `vault-rethink`. It has no triggers and is
outside the installed skills. To use it:

1. Use a project rooted at the approved vault or isolated snapshot. Set up and
   verify the read-only agent above in that project. Verify that OpenChamber
   resolves `vault-discovery` for workflow workers and that the inherited
   model and provider are authorized. If either prerequisite is missing,
   review in the main session instead. Use regular files inside the approved
   root and avoid symlinked paths.
2. Check the script with `workflow.check`, then explicitly request a run in
   that project. Supply `focus` (one short question), `rules` (1–3 governing
   files) and `cases` (1–8 actual cases). Use exact vault-relative `.md` or
   `.base` paths with `/` separators. Path segments may contain letters,
   digits, spaces, hyphens and underscores; paths with other characters can
   be reviewed in the main session. The workflow launches at most four
   read-only agents, each with at most two case files; it prompts each to read
   only its assigned files. The configured permission allowlist enforces the
   outer bound; the per-batch subset is scoped in the worker prompt.
3. Use the resulting map as leads and independently reread the decisive notes,
   rules and passages. Report actual coverage and limits, including failed
   batches. Apply the portable review workflow to assess causes and proposals.
   The workflow neither makes changes nor decides whether to make them.

See [evaluation cases and checks](evals/README.md) for a synthetic fixture
and offline checks.
