---
description: Allow OpenSpec change artifacts to be written in Plan mode.
---

### OpenSpec in Plan mode

OpenSpec change artifacts are plans. When the user asks for an OpenSpec change in Plan mode, create or update it under `openspec/changes/` without asking them to switch agents: this is the user's standing exception to Plan mode's rule about where files may be written. It covers `openspec new change`, the artifact files, and entering the change's worktree. Everything else in Plan mode still applies, so implementing, archiving, committing and pushing wait until the user switches agents.
