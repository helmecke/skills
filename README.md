# Helmecke agent skills

This repository contains independently installable APM packages, grouped by
capability. Add authored skills under a package's `.apm/skills/` directory and
declare external package dependencies in that package's `apm.yml`.

| Package | Contents |
| --- | --- |
| `packages/planning` | Intent grounding, Matt Pocock's Grilling skill, and the OpenChamber companion |
| `packages/openspec` | OpenSpec workflow skills and integrations |

The Planning module references Matt Pocock's skill as an APM dependency
(`mattpocock/skills`, `skills/productivity/grilling`); its source is not
vendored here. APM installs that dependency together with the module.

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
