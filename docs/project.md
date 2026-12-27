# Share skills in a Git project

Once you commit a skill, everyone who checks out the project gets the same copy. No separate installation is needed.

## Install a skill

Choose a skill from the [catalogue](../README.md). Review its source and licence before sharing it. Run the [Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) from the project root with Git, Node.js and npm installed.

Use the source from the skill's install instructions in place of the example URL.

- Keep any release branch such as `/tree/plugins`. A bare `owner/repo` follows the default branch.
- For a repository with several skills, select one explicitly, as in `DietrichGebert/ponytail --skill ponytail`.
- To pin a release, use `owner/repo@tag --skill name`.

```sh
npx skills@latest add https://github.com/zenflow/spec-as-source-development/tree/plugins -p -a codex github-copilot --copy -y
```

Check the source and revision in `skills-lock.json`. Commit it with the complete folder under `.agents/skills/`. If a required licence notice lives outside the folder, include it separately from the same revision. Keep project-specific instructions outside the installed folder.

## Update skills

```sh
npx skills@latest check -p
```

Review the proposed changes. If a source check failed or a skill has local edits, stop. Updating can overwrite your changes.

```sh
npx skills@latest update -p
```

Review and commit the changed folders, notices and lockfile together. Restore them together to roll back.

## Use a skill

Open the project root in a fresh session. Look for the skill with `$` in [Codex](https://learn.chatgpt.com/docs/build-skills) or `/` in [GitHub Copilot in VS Code](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference). If it doesn't appear, ask the agent to read `.agents/skills/<name>/SKILL.md` and its references directly.

[Personal ChatGPT setup](chatgpt.md) · [Catalogue](../README.md)
