# Install or update personal ChatGPT skills

Paste this into a chat with [Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) and GitHub access. List one [repository](../README.md) per line. Repeat to update.

```text
Install or update my personal ChatGPT skills from GitHub.
zenflow/spec-as-source-development
DietrichGebert/ponytail

Default to the latest stable release. Copy only the matching skill
folder and licence. Never run downloaded code. Skip unchanged copies
and conflicts. Update in place. Verify and report revisions, licences
and changes.
```

For a branch-only skill, use `owner/repo#main`. To pin a release, use a tag like `owner/repo#v1.2.3` and keep it in future requests.

## Install from a ZIP

If the release includes a skill ZIP, download it, check any published checksum and review the files. Where available, choose **Plugins → Skills → Add → Upload from your computer**.

## Try it

Suppose your app remembers the last five searches. Change only the README to say “Keep the last ten searches.” In a fresh chat with project access, type `@`, [select Spec-as-Source Development](https://learn.chatgpt.com/docs/build-skills) and send this request.

> Implement the README.

The agent should update the app to keep the last ten searches without you repeating the requirement.

## Use a project copy

In a chat with access to the [project](project.md), ask “Use this project's `<name>` skill.”
