## Purpose

Define how this repository groups and distributes reusable agent skills.

## Requirements

### Requirement: Skills are grouped into independently installable capability packages

The repository SHALL keep related skills together under a capability package,
with each package having its own APM manifest and version. A package MAY
include external APM dependencies, which SHALL be recorded in its lockfile.

#### Scenario: A consumer installs one capability package

- **WHEN** a consumer declares a package directory from this repository as an APM dependency
- **THEN** APM installs the skills in that package
- **AND** skills from other packages are not installed

#### Scenario: A package composes an external skill

- **WHEN** a package declares an external APM dependency
- **THEN** the dependency's source and selected revision are recorded in the package lockfile
- **AND** the dependency is installed with the package

#### Scenario: An externally maintained skill remains a reference

- **WHEN** a module includes a skill maintained in another repository
- **THEN** the module declares that source as an APM dependency instead of copying the skill into its authored primitives
- **AND** APM installs the dependency together with the module

#### Scenario: A capability adds a related skill

- **WHEN** a new skill belongs to an existing capability
- **THEN** it is added under that package's `.apm/skills/` directory
- **AND** it is released with that package's version
