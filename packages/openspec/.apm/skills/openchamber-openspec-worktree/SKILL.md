---
name: openchamber-openspec-worktree
description: Run an OpenSpec change in its own git worktree in OpenChamber. Load before creating, continuing, applying, verifying, or archiving an OpenSpec change in OpenChamber, or when the user mentions a change worktree. Decides whether the change gets a worktree and enters the right one.
---

# OpenChamber change worktree

One worktree per change, from planning through the merge. The folder is named after the change id and the branch is `openspec/<change-id>`, unless the project names them differently.

This skill chooses and enters the checkout. The OpenSpec skill in use does the work there, and commits, pushes and pull requests happen only when the project's instructions or the user ask for them.

If the OpenChamber session tools are unavailable, follow the normal OpenSpec flow in the current checkout.

## Decide

Take the first that applies:

1. **This session is an `ownWork` session:** work in the directory it was given. If that is the wrong checkout for the change, report `needs-decision` to the parent.
2. **The change already has a worktree:** use it.
3. **The user, `openspec/config.yaml` or the project's agent docs ask for a worktree per change:** use one, without asking again.
4. **They ask for the current checkout:** stay there.
5. **Neither says:** offer a worktree once, when the change is created or first applied, and follow the answer for the rest of the change. Mention that a line in the `context` of `openspec/config.yaml` settles it for the project. Continuing, verifying or archiving a change that already lives in the current checkout stays there without an offer.

## Enter the worktree

Settle the change id first: lowercase words joined by hyphens (`send-on-enter`). Then read `git worktree list` and `git branch --all --list "*openspec/<id>"`, and take the matching case. Session actions belong to the `openchamber` tool.

- **Worktree exists:** move this session there with `tools.opencode.session.move({ directory })` inside `execute`. The move takes effect at the next safe boundary, so run nothing that depends on the new directory in the same call.
- **Only the branch exists:** `session.moveToWorktree` with `worktree: "<id>"` and `existingBranch: "openspec/<id>"`. If its pull request is already merged, the change is finished: report that and stop.
- **Neither exists:** `session.moveToWorktree` with `worktree: "<id>"` and `branch: "openspec/<id>"`. It starts from the repository's default branch; pass `startRef` only when the project or user names another base.

Uncommitted files stay behind unless named in `carry`. Check `git status --porcelain --untracked-files=all` before the move: carry the files that belong to this change, by path, and leave unrelated ones. Ask when you cannot tell which they are.

Confirm the result is `ok`, then work in the returned `directory`. If it fails with `partialAction: worktree-setup-running`, the project's setup is still running: repeat the same call once it has finished.

**In a lead session** with several changes in progress, stay in place and start one worker per change with `session.create` and `ownWork: true`: pass `directory` for an existing worktree, or `worktree` with `branch` or `existingBranch` for a new one. For a single change, enter the worktree as above before dispatching, then give workers its `directory`.

**When the user wants a separate session,** use `session.create` with the worktree's `directory`, the task as `prompt`, and `agent: "build"` if it edits files, since the default agent can be Plan.

## Prepare it

OpenChamber runs the project's setup commands while it creates the worktree. If the result lists `untrustedSetupCommandsSkipped`, tell the user which ones. If dependencies are still missing when a command needs them, install them the way the project documents.

When the change directory already exists in the worktree, continue it; `openspec new change` fails on an existing id. If `openspec status --change <id> --json` puts `planningHome` outside the worktree, the artifacts live in an OpenSpec store: use the paths it reports.

## Finish

Leave the worktree in place and end the run with its path and branch. After the merge the user can remove it with **Archive worktree** in OpenChamber, which keeps its sessions, or with `git worktree remove <path>`.
