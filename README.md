# Helmecke agent skills

This repository contains independently installable APM packages, grouped by
capability. Add authored skills under a package's `.apm/skills/` directory and
declare external package dependencies in that package's `apm.yml`.

| Package | Contents |
| --- | --- |
| `packages/planning` | Intent grounding, delegation, grilling, and the OpenChamber companion for asking questions |
| `packages/openspec` | OpenChamber worktree integration and pull request guidance for OpenSpec changes |
| [`packages/vault`](packages/vault/README.md) | Six Obsidian vault workflows and an optional OpenChamber interaction companion |

Install `packages/vault` as a unit: the six workflows share references bundled
with `vault-ingest`. They use the target vault's own conventions and include
a [German glossary](packages/vault/.apm/skills/vault-ingest/references/glossaries/de.md).
APM also installs `obsidian-markdown`, `obsidian-bases`, and `obsidian-cli`
from the [official Obsidian skills](https://github.com/obsidianmd/obsidian-skills/tree/main/plugins/obsidian/skills).

The Planning module's `grilling` skill is inspired by
[Matt Pocock's](https://github.com/mattpocock/skills/tree/main/skills/productivity/grilling).
It covers only how to interview and prescribes no output format, so that
`grilling-openchamber` alone decides how questions are shown. It keeps the name
because other skills call `grilling`; install only one of the two.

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

Pull request bodies for OpenSpec changes follow the `pr` skill's template and
link the change's proposal, design, tasks and delta specs. The module does not
include `pr`; install it separately. Without it, the agent uses the same main
sections. `karpathy-guidelines` is also separate; the agent loads it when
applying a change if it is installed.

Consumers can depend on one package from this repository:

```yaml
dependencies:
  apm:
    - git: helmecke/skills
      path: packages/planning
      ref: planning/v1.2.0
```

Use `packages/openspec` with the `openspec/v1.1.0` ref to install the OpenSpec
module instead. Release modules independently with package-prefixed Git tags,
keeping each tag's version aligned with that package's `apm.yml`.

## Global instructions

Packages also ship instructions in `.apm/instructions/`. For OpenCode, APM
compiles them into `~/.config/opencode/AGENTS.md`:

```bash
apm install -g
apm compile -g
```

APM skips an `AGENTS.md` it did not generate, so move an existing one away first.
Edit the instructions in their package, not the generated file. Keep
machine-specific ones in a local package, such as `~/.apm/packages/personal`,
listed in `~/.apm/apm.yml`; APM does not compile `~/.apm/.apm/`.
