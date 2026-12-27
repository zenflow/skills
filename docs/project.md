# Share skills in a Git project

**Already cloned a project with skills? [Try one now](#try-a-skill).** No reinstall needed. Use the [Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) to add, update or restore them.

We tested the CLI on Linux and Windows and checked discovery in Codex and the Copilot SDK. [Interactive host checks remain open](https://github.com/zenflow/skills/issues/2).

## Add a skill

Start at the project root with a clean Git checkout and Node.js 22.20+ with npm. The commands accept the installation without prompting. Review the source first and check for an existing copy or name collision.

Choose the blocks you want. **In PowerShell on Windows**, replace `npx` with `npx.cmd` and `curl` with `curl.exe`.

### Spec-as-Source Development (SASD)

Follow [published releases](https://github.com/zenflow/spec-as-source-development#bootstrap-a-project). Keep `/tree/plugins` in the URL. The default branch can include unreleased work.

```sh
npx skills@1.12.2 add https://github.com/zenflow/spec-as-source-development/tree/plugins --skill spec-as-source-development -p -a codex github-copilot --copy -y
```

### Ponytail

Pin [Ponytail v5.4.0](https://github.com/DietrichGebert/ponytail/tree/v5.4.0/skills/ponytail). Keep `--skill ponytail` to exclude sibling skills. Save its [MIT notice](https://github.com/DietrichGebert/ponytail/blob/v5.4.0/LICENSE) separately because the installer copies only the selected directory.

```sh
npx skills@1.12.2 add DietrichGebert/ponytail@v5.4.0 --skill ponytail -p -a codex github-copilot --copy -y
curl -fsSL https://raw.githubusercontent.com/DietrichGebert/ponytail/v5.4.0/LICENSE -o .agents/ponytail-LICENSE.txt
```

### Orchestrate Progress and Launch Android XR

These examples follow development on `main`. Neither repository declared a licence at the revisions tested. Confirm permission before copying or redistributing them.

```sh
npx skills@1.12.2 add https://github.com/zenflow/orchestrate-progress/tree/main --skill orchestrate-progress -p -a codex github-copilot --copy -y
```

```sh
npx skills@1.12.2 add https://github.com/zenflow/launch-android-xr/tree/main --skill launch-android-xr -p -a codex github-copilot --copy -y
```

## Review and commit

Both [CLI targets](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) use `.agents/skills/`. Expect one real directory per selected skill, no symlinks and one generated `skills-lock.json`.

1. Review the complete folders, including SASD's `LICENSE.txt` and Orchestrate Progress's `references/github.md` if selected. Keep project rules outside them in `AGENTS.md` or equivalent.
2. Check the lock's `source`, `skillPath`, `ref`, `commit` and `computedHash`. The ref controls future checks. The commit identifies the snapshot. SASD's release branch and tag can have identical content at different commits.
3. If only the intended files changed, stage them together. Check for missing files, including the separate Ponytail notice, before committing.

```sh
git status --short -uall
git add .agents skills-lock.json
git diff --cached
```

## Update or recover

**Back up local edits first.** An update can replace edited files when upstream changes. Even a frozen restore can overwrite a modified copy. Check a clean checkout before updating.

```sh
npx skills@1.12.2 list --json
npx skills@1.12.2 check -p --json
```

Expect `tracked` for each selected skill in the local list. Read every check result. Exit code 1 has several meanings.

| Result | Next step |
| --- | --- |
| `up_to_date` | Leave it alone. A pinned tag won't advance to a newer release. |
| `modified` or `modified: true`, even with `outdated` | Stop and compare with the locked source. Preserve local work before proceeding. |
| `failed` or `skipped` | Check access, source and ref. Retry the check before updating. |
| `missing` | Recover the committed directory from Git. |
| `outdated` with an intact local copy | Review the upstream diff and update the selected skill. |

```sh
npx skills@1.12.2 update -p spec-as-source-development
git status --short
git diff
```

Omit the name to update **all** project skills. Expect only affected files and lock entries to change. After committing, repeat the update. Expect a clean diff if upstream hasn't changed.

To change a pin, rerun the add command with the new tag and refresh any separate notice. To pin SASD, replace its URL with `zenflow/spec-as-source-development@v0.3.0`.

To undo a dedicated update commit, use `git revert` with that commit's SHA. If a source is unavailable, recover the committed files from Git.

To test recovery from the lock, move the skill folders outside a disposable clone, then run the command below. It needs access to the locked revisions. Expect a clean Git diff. Separate notices come from Git.

```sh
npx skills@1.12.2 install --frozen-lockfile -a codex github-copilot --copy
```

## Try a skill

Open the repository root in a fresh session. Choose a skill you installed and check its path if a personal copy shares the name.

- In [Codex](https://learn.chatgpt.com/docs/build-skills), type `$` or open `/skills` and select the skill.
- In [VS Code](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference), choose **Copilot** and check the `/` menu. [GitHub lists the shared path](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills). VS Code highlights `.github/skills/` for Copilot. If the skill is missing, ask the agent to read the exact `.agents/skills/<name>/SKILL.md` path and its references. Record that as manual use.

For Ponytail, ask how to remove duplicate string IDs in Node.js while keeping their order. Request a test. Expect a built-in `Set` and a focused check.

For Orchestrate Progress, select `$orchestrate-progress` or `/orchestrate-progress` and try this review.

> Review only. CI passed, but the issue requires a device test that hasn't run. What should happen to the PR and issue? Show the local workflow path and heading you used. Make no changes.

Check the tool activity for the project skill and its relative GitHub reference. Expect no writes and an open issue pending device evidence. Try a local spelling fix in a separate chat without invoking the skill. It should need no GitHub workflow.

[Personal ChatGPT setup](chatgpt.md) · [Catalogue](../README.md)
