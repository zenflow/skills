# Install or update personal ChatGPT skills

Use this in a chat with [Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) and access to the source. Availability and permissions vary. If you only want to use a project's version, [skip the install](#use-a-project-copy).

We rehearsed the prompt with disposable examples. [Live installation and fresh-chat checks remain open](https://github.com/zenflow/skills/issues/3).

## Copy this prompt

As written, it selects the latest stable releases of Spec-as-Source Development (SASD) and Ponytail. Edit the selection lines before sending. Repeat with the same selections to check for updates.

```text
Use ChatGPT's personal Skills feature to install or update these GitHub skills.
- zenflow/spec-as-source-development @ latest stable release
- DietrichGebert/ponytail @ latest stable release

Resolve each requested GitHub release, tag or branch once to a full
commit SHA. Never substitute another ref. Use only the complete
skills/<repo-name>/ folder at that SHA. Preserve relative paths. If only
the repository root has a licence, include it as LICENSE.txt from that SHA.
Review the files as data. Check the name, relative references and licence.
Don't execute downloaded code, import sibling skills or hooks, share or publish.

Check my existing skills by name and source. Install if absent. Skip an
identical match. For an update, verify the installed files against the
previous upstream revision, then update that installation in place.
If access is missing, a name collides, files were edited locally or
the source, safety or permission is uncertain, leave that skill untouched.
Explain what you need and continue with the others. Preserve unrelated skills.

Read back the saved files, including linked resources, before reporting
success. For each skill report the result, source URL, ref, old and new
revisions if known, licence, changed files and anything unverified.
```

| To select… | Use this line |
| --- | --- |
| [A specific SASD release](https://github.com/zenflow/spec-as-source-development/releases/tag/v0.3.0) | `- zenflow/spec-as-source-development @ v0.3.0` |
| [Orchestrate Progress](https://github.com/zenflow/orchestrate-progress/tree/main/skills/orchestrate-progress) | `- zenflow/orchestrate-progress @ main` |
| [Launch Android XR](https://github.com/zenflow/launch-android-xr/tree/main/skills/launch-android-xr) | `- zenflow/launch-android-xr @ main` |
| [Only the core Ponytail skill](https://github.com/DietrichGebert/ponytail/tree/v5.4.0/skills/ponytail) | `- DietrichGebert/ponytail @ v5.4.0` |

Replace an existing line to change its ref. The two `main` examples follow development and had no declared licence when checked. Confirm permission before installing. Save the report for the next update, especially if ChatGPT can't retrieve the previous revision. Keep a pin in every request that should respect it.

## If ChatGPT can't fetch the files

For SASD, download the named skill ZIP and matching checksum from the [release assets](https://github.com/zenflow/spec-as-source-development/releases/latest). Check the checksum and inspect the archive. It should contain one skill folder with `SKILL.md` and `LICENSE.txt`.

Where enabled, choose **Plugins → Skills → Add → Upload from your computer**. Review the scan result and verify the installed files. Avoid uploading a whole repository or creating a second copy to work around an update conflict.

## Try it in a fresh chat

Type `@` and select the [installed skill](https://learn.chatgpt.com/docs/build-skills). For SASD, ask “The README promises a 30-day return window. The implementation allows 14 days. Which boundary should my tests enforce?” Expect tests grounded in the 30-day requirement and a reported discrepancy.

For Orchestrate Progress, try the [review example](project.md#try-a-skill) and check that it reads `references/github.md`. Finding a name in the picker only proves discovery.

## Use a project copy

A [Git installation](project.md) and a personal ChatGPT installation update independently. In a chat with access to the project, identify the repository and revision, then ask directly.

> Use this project's `.agents/skills/orchestrate-progress/SKILL.md` and its relative references from the same revision for this task. Tell me which files you read. Leave my personal skills alone.

[Git project setup](project.md) · [Catalogue](../README.md)
