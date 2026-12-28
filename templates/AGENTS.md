# Maintaining this skill

Read `README.md` and the skill's `SKILL.md` on the current branch before editing. Preserve unrelated work. Treat examples as test cases unless the user asks for real action.

## Keep one source for each decision

- Say when to use the skill in its `description`. Keep instructions and resources in the skill directory so the installed copy works without repository docs or another skill.
- Keep README usage, examples and installation current. Link to skill rules instead of copying them.
- Keep maintenance guidance here and project records in their own projects. Never commit credentials or private data.
- Verify changing requirements against primary sources. Link them where they affect decisions and distinguish requirements from recommendations.

## Evaluate behaviour changes

Before changing a rule, distinguish missing, unclear or conflicting guidance from ignored instructions, unavailable tools or missing evidence. Prefer clarifying or removing text before adding rules, files or dependencies.

Choose a real request and a similar one that should still lead to a different action. Define both expected outcomes first. Compare what agents actually do with the old and proposed guidance in fresh sessions using read-only or disposable data.

## Verify before handoff

After packaging or installation changes, run `npx skills add . --list` at the repository root. Expect one skill named after its directory. Test installation in a disposable project. Check that relative links resolve and the installed `LICENSE.txt` matches the repository's `LICENSE`.

Review the full diff. Report what changed, what you verified and what remains untested. Separate discovery, installation, invocation and behaviour.

## Pull requests and releases

Follow the [release rules](https://github.com/zenflow/skills/blob/main/docs/release.md#choose-when-to-release) when opening or merging PRs. Choose a PR title that signals the intended version change.

Squash approved PRs with the checked PR title as the commit title. Include only intentional release highlights and footers in the body. Verify the resulting commit and release run. If it fails, follow the [recovery guide](https://github.com/zenflow/skills/blob/main/docs/release.md#recover-a-failed-run).
