# Install or update personal ChatGPT skills

Paste this into a chat with [Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) and GitHub access. You can start with Manage Skills or replace it with any [repositories](../README.md) you want, one per line. No prior installation is needed.

```text
Install or update these personal ChatGPT skills from GitHub.

zenflow/manage-skills

Use the latest stable release for new installs. Keep existing sources,
channels and pins unless specified. Review files and licences first.
Never run downloaded code.

Compare installed files with their recorded revision. Skip unchanged,
edited, conflicting or unverifiable copies. Update in place, preserving
settings. Copy only the complete matching skill folder and required
notices from one revision. Verify saved files. Record the source,
tag and commit in the installation history where supported.
Report revisions, licences, changes and skips.
```

Repeat to update, or ask Manage Skills to update a named personal skill. To pin a release, use its tag, such as `zenflow/orchestrate-progress#v0.1.1`. For a branch-only skill, name the branch, for example `owner/repo#main`.

## Install from a ZIP

If the chat can't install a new skill, use the release's skill ZIP if available. Check any published checksum and review the contents. Choose **Plugins → Skills → Add → Upload from your computer** where supported. For updates, use the existing skill's editor only if you can verify the old copy and preserve its settings.

## Try it

In a fresh chat, type `@` to [select the skill](https://learn.chatgpt.com/docs/build-skills). Try its README example. With Manage Skills and project access, ask “Which required skills can you load here? Show which copies and files you used. Stay offline and change nothing.”

## Use a project copy

Give ChatGPT access to the [project](project.md#install-a-skill), identify its root and ask it to follow `AGENTS.md`. For a standalone skill, ask “Use this project's `<name>` skill.” If personal Skills are unavailable, supply complete project copies of all required skills.

A fresh chat may lack [source or version records](https://github.com/zenflow/manage-skills/issues/1) even after installation. If the project [requires that evidence](../README.md#require-skills-in-a-project), use a copy that provides it.
