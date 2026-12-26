---
description: Base OpenSpec pull request bodies on the pr skill and link the change files.
---

### OpenSpec pull requests

When writing or updating the pull request body for an OpenSpec change, load the `pr` skill and follow its template. If it is not installed, use the sections Summary, Evidence and Merge Danger.

Add an `## OpenSpec change` section directly after Summary. Name the change id and link every artifact that exists: proposal, design, tasks and each delta spec. Link to the files instead of repeating their content.

Take the paths from `openspec status --change <id> --json`, or from `openspec/changes/archive/` once the change is archived. Use absolute links pinned to the pushed head commit (on GitHub, `https://github.com/<owner>/<repo>/blob/<sha>/<path>`), and check that each file exists in that commit. Refresh the links when a later push changes or moves the artifacts.
