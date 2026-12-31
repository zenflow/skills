# Maintain a skill

Use these instructions alongside the skill repository's `AGENTS.md`. Keep skill-specific rules and test cases in that repository.

## Keep the skill self-contained

- Keep instructions and resources in the [skill directory](../README.md#write-a-skill) so an installed copy works without repository docs or another skill. Use lowercase `.md` for Markdown files.
- Update README usage, examples and installation when they change. Link to skill rules instead of copying them. Keep project records in their own projects.
- Verify changing requirements against primary sources. Link them where they affect decisions and distinguish requirements from recommendations.

## Evaluate behaviour changes

Before changing a rule, distinguish missing, unclear or conflicting guidance from ignored instructions, unavailable tools or missing evidence. Prefer clarifying or removing text before adding rules, files or dependencies.

Choose a real request and a similar one that should still lead to a different action. Define both expected outcomes first. Compare what agents actually do with the old and proposed guidance in fresh sessions using read-only or disposable data.

## Verify before handoff

For a new skill or a change to packaging or installation, [test the checkout in a disposable project](starter.md#test-the-installed-skill). Expect one skill named after its directory. Check that relative links resolve and the installed `LICENSE.txt` matches the repository's `LICENSE`.

Test invocation in separate fresh sessions. Try a request that should trigger the skill and a similar one that shouldn't.

Review the full diff. Report what changed, what you verified and what remains untested. Separate discovery, installation, invocation and behaviour.

## Open and merge pull requests

Choose a [Conventional Commit](https://www.conventionalcommits.org/en/v1.0.0/) title that describes the change for users. Optional scopes work with every type. Prefer `!` for breaking changes so a title-only squash preserves them. Put optional release highlights in Markdown bullets in the squash body.

| Squash subject or footer | Effect |
| --- | --- |
| `feat!: change the format` or a `BREAKING CHANGE:` / `BREAKING-CHANGE:` footer | Major, even before 1.0 |
| `feat: add a reference` | Minor |
| `fix:`, `perf:`, `revert:` | Patch |
| `build:`, `chore:`, `ci:`, `docs:`, `refactor:`, `style:`, `test:` | No bump on their own |

A breaking footer can span paragraphs. Put examples of `BREAKING CHANGE:` in fenced code blocks to keep them out of the release decision.

Check the squash title before confirming the merge. The workflow validates the PR title and the pushed commit title separately. A different valid title can change the bump.

Before the [first approved release](release.md#first-publication), pushes check the skill without publishing it. After that, each default-branch push or manual run can publish automatically. Both check the latest commit title before publishing new changes.

The largest bump across all non-merge commits since the latest stable release applies once. A `docs:` push after an unreleased `feat:` still moves v0.1.0 to v0.2.0.

If a stable release exists, confirm the expected version and that [latest and pinned installs](release.md#what-ships) passed. If the run failed, follow the [recovery steps](release.md#recover-a-failed-run) before retrying.

## After a new stable release

After verifying a new stable release for `@zenflow`, [update and verify](https://github.com/zenflow/manage-skills/blob/stable/skills/manage-skills/SKILL.md#install-or-update-skills) their existing personal copy on the current host. This standing approval applies only if that copy follows this repository’s stable releases. Preserve host settings, pins and project copies.

Report the result or any blocker. Remind `@zenflow` to check the other hosts they use (ChatGPT, Codex and GitHub Copilot in VS Code) and update any remaining personal copies that follow stable releases.
