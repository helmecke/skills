# Helmecke agent skills

This repository contains independently installable APM packages, grouped by
capability. Add authored skills under a package's `.apm/skills/` directory and
declare external package dependencies in that package's `apm.yml`.

| Package | Contents |
| --- | --- |
| `packages/planning` | Intent grounding, Matt Pocock's Grilling skill, and the OpenChamber companion |
| `packages/openspec` | OpenChamber worktree integration for OpenSpec changes |
| [`packages/vault`](packages/vault/README.md) | Six Obsidian vault workflows and an optional OpenChamber interaction companion |

Install `packages/vault` as a unit: the six workflows share references bundled
with `vault-ingest`. They use the target vault's own conventions and include
a [German glossary](packages/vault/.apm/skills/vault-ingest/references/glossaries/de.md).
APM also installs `obsidian-markdown`, `obsidian-bases`, and `obsidian-cli`
from the [official Obsidian skills](https://github.com/obsidianmd/obsidian-skills/tree/main/plugins/obsidian/skills).

The Planning module references Matt Pocock's skill as an APM dependency
(`mattpocock/skills`, `skills/productivity/grilling`); its source is not
vendored here. APM installs that dependency together with the module.

The OpenSpec module adds to the workflow skills that the OpenSpec CLI installs
with `openspec init`; it does not include them. To run every change of a project
in its own worktree, say so in the `context` of its `openspec/config.yaml`:

```yaml
context: |
  In OpenChamber, each change runs in its own worktree named after the change id,
  on `openspec/<change-id>`.
```

Its instructions also let Plan mode write OpenSpec changes. OpenCode blocks those
edits by default, and APM cannot change that, so add the permission to
`~/.config/opencode/opencode.jsonc`:

```jsonc
{
  "agents": {
    "plan": {
      "permissions": [
        { "action": "edit", "resource": "openspec/changes/*", "effect": "allow" }
      ]
    }
  }
}
```

Consumers can depend on one package from this repository:

```yaml
dependencies:
  apm:
    - git: helmecke/skills
      path: packages/planning
      ref: planning/v1.0.0
```

Use `packages/openspec` with the `openspec/v1.0.0` ref to install the OpenSpec
module instead. Release modules independently with package-prefixed Git tags,
keeping each tag's version aligned with that package's `apm.yml`.
