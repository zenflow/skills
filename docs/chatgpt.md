# Install or update personal ChatGPT skills

Paste this into a chat with [Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) and GitHub access. List one [repository](../README.md) per line. Repeat to update.

```text
Install or update my personal ChatGPT skills from GitHub.
zenflow/spec-as-source-development
DietrichGebert/ponytail

Use the latest stable release unless I specify @tag or @branch.
Review and copy only each skill's complete folder and licence from
one commit. Never run downloaded code. Skip identical copies.
Update in place only if installed files match the previous revision
of the same source. Leave conflicts untouched. Read back saved files
and references. Report each source, revision, licence, changes and blockers.
```

For a branch-only skill, use `owner/repo@main`. To pin a release, use a tag like `owner/repo@v1.2.3` and keep it in future requests.

## Install from a ZIP

If the release includes a skill ZIP, download it, check any published checksum and review the files. Where available, choose **Plugins → Skills → Add → Upload from your computer**.

## Try it

Suppose your app remembers the last five searches. Change only the README to say “Keep the last ten searches.” In a fresh chat with project access, type `@`, [select Spec-as-Source Development](https://learn.chatgpt.com/docs/build-skills) and send this request.

> Implement the README.

The agent should update the app to keep the last ten searches without you repeating the requirement.

## Use a project copy

To use a [project skill](project.md) without changing your personal installation, ask “Use this project's `.agents/skills/<name>/SKILL.md` and its references.”
