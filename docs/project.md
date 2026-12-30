# Share skills in a Git project

Once you commit a skill, everyone who checks out the project gets the same copy. No separate installation is needed.

## Install a skill

Choose a skill from the [catalogue](../README.md). Review its source and licence before sharing it. Run the [Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) from the project root with Git, Node.js and npm installed.

Use `owner/repo` for the default branch. If the repository maintains a `stable` branch for releases, append `#stable` to follow it. Use a tag like `#v1.2.3` to pin a version. This example follows the latest SASD release.

```sh
npx skills add "zenflow/spec-as-source-development#stable" --project --agent codex github-copilot --copy --yes
```

For a repository with several skills, select one explicitly. For example, replace the quoted source with `DietrichGebert/ponytail --skill ponytail`.

Check the source and revision in `skills-lock.json`. Commit it with the complete folder under `.agents/skills/`. If a required licence notice lives outside the folder, include it separately from the same revision. Keep project-specific instructions outside the installed folder.

## Migrate existing copies

1. **Find the source.** Check Git history and project instructions. Compare each whole folder with upstream, including references and licence notices. Stop if you can't explain a difference. Preserve intentional forks.
2. **Reproduce the current copies.** In a disposable clone, [install each skill](#install-a-skill) from a matching revision. If the branch has moved, use `"owner/repo#<full-commit-SHA>"`. Review the diff and generated lockfile together. Keep separately supplied notices outside the folders the CLI replaces. Point project update instructions at the lockfile.
3. **Verify before upgrading.** Commit the migration. In a fresh clone, [try the skills](#use-a-skill) without reinstalling. Check a task that should trigger a skill and a similar one that shouldn't. Run `npx skills check --project`. A commit pin won't report newer releases. Review any [switch to a release branch](#update-skills) separately.

## Update skills

Updates follow the source in `skills-lock.json`. A Git entry without a `ref` follows the default branch, which can include unreleased changes.

```sh
npx skills check --project
```

Read the [check results](https://github.com/vercel-labs/skills/blob/main/docs/commands.md#skills-check). Exit code `1` can mean an available update, a missing copy, a local edit or a failed source check. Stop on failed checks or local edits. Updating can overwrite your changes.

**To switch to releases**, rerun the [install command](#install-a-skill) for that skill with `#stable` once the branch exists. Check that the lock records `stable` and the released commit. This also replaces the retired `plugins` source for SASD and Launch Android XR.

**To keep the current sources**, run the normal update.

```sh
npx skills update --project
```

Review and commit the changed folders, notices and lockfile together. Restore them together to roll back.

## Use a skill

Open the project root in a fresh session. Look for the skill with `$` in [Codex](https://learn.chatgpt.com/docs/build-skills) or `/` in [GitHub Copilot in VS Code](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference). If it doesn't appear, ask the agent to read `.agents/skills/<name>/SKILL.md` and its references directly.

[Personal ChatGPT setup](chatgpt.md) · [Catalogue](../README.md)
