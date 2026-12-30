# Install and update skills for Codex and GitHub Copilot in VS Code

Use Git, Node.js, npm and the [Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md). [ChatGPT](chatgpt.md) has its own installation process.

## Install a skill

Review the [skill](../README.md) and licence. Choose one command for a **fresh install only**. Already installed? [Check for edits before updating](#update-skills).

### Personal copy

```sh
npx skills add "zenflow/orchestrate-progress#stable" --global --agent codex github-copilot --yes
```

Codex and Copilot can share `~/.agents/skills/`. Install and update once per home directory. [Verify each host](#use-a-skill) separately.

### Project copy

Run from the project root.

```sh
npx skills add "zenflow/orchestrate-progress#stable" --project --agent codex github-copilot --copy --yes
```

Commit the complete folder under `.agents/skills/`, required notices and `skills-lock.json` together. Check that a fresh clone has them without reinstalling. Keep [project instructions](../README.md#require-skills-in-a-project) outside the installed folder.

### Choose a source

- Replace the quoted source with `"zenflow/manage-skills#stable"` to install Manage Skills. Zenflow's `#stable` follows releases. A bare `owner/repo` follows the default branch, which can include unreleased work.
- To pin a release, replace `#stable` with its tag, such as `#v0.1.1` for Orchestrate Progress.
- For core Ponytail, use `"DietrichGebert/ponytail#v5.4.0" --skill ponytail` in place of the quoted source. Save the [MIT notice](https://github.com/DietrichGebert/ponytail/blob/v5.4.0/LICENSE) separately. The CLI only copies the skill folder.

## Update skills

With Manage Skills, ask “Update only my personal Orchestrate Progress skill. Preserve settings and pins. Stop if I've edited it.” For a shared copy, specify the project instead.

**Updates and reinstalls can silently overwrite edits.** Compare the entire installed folder with the commit recorded in the lockfile first.

- Personal — `~/.agents/.skill-lock.json` or `$XDG_STATE_HOME/skills/.skill-lock.json` if set
- Project — `skills-lock.json` in the project root

[`skills check`](https://github.com/vercel-labs/skills/blob/main/docs/commands.md#skills-check) can miss personal edits. Exit code `1` can mean an update, local changes, missing files or a failed lookup. Stop on edits or a failed comparison. Save your changes separately and review incoming files before updating.

| Copy | Check for updates | Update after review |
| --- | --- | --- |
| Personal | `npx skills check orchestrate-progress --global` | `npx skills update orchestrate-progress --global` |
| Project | `npx skills check orchestrate-progress --project` | `npx skills update orchestrate-progress --project` |

Updates follow the recorded ref. To change a pin or switch SASD or Launch Android XR from `#plugins` to `#stable`, repeat the install command with the new ref and omit `--yes`.

For a project, commit the folder, notices and lockfile together. Revert that commit to roll back.

## Use a skill

After installing or updating, verify the files, notices and lock entry (source, ref and commit) against the intended revision.

In a fresh session at the project root, select the intended copy with `$` in [Codex](https://learn.chatgpt.com/docs/build-skills) or `/` in [GitHub Copilot in VS Code](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference). Try the skill's README example. For Orchestrate Progress, ask this question.

> Review only. CI passed but a required device test hasn't run. What should happen to the draft PR and issue? Which files did you read?

Expect the PR to stay in draft and the issue open. Check that the agent read `references/github.md` from the intended copy. To test [project requirements](../README.md#require-skills-in-a-project), repeat without selecting a skill in a new session.

If discovery fails, point the agent to the intended `SKILL.md` and its linked instructions. This tests direct use only. See the [host trials](https://github.com/zenflow/manage-skills/issues/6) and [Windows Copilot check](https://github.com/zenflow/skills/issues/16) for coverage and open questions.
