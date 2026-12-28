# Maintain a skill

Use these instructions alongside the skill repository's `AGENTS.md`. Keep skill-specific rules and test cases in that repository.

## Keep the skill self-contained

- Keep instructions and resources in the [skill directory](../README.md#write-a-skill) so an installed copy works without repository docs or another skill.
- Update README usage, examples and installation when they change. Link to skill rules instead of copying them. Keep project records in their own projects.
- Verify changing requirements against primary sources. Link them where they affect decisions and distinguish requirements from recommendations.

## Evaluate behaviour changes

Before changing a rule, distinguish missing, unclear or conflicting guidance from ignored instructions, unavailable tools or missing evidence. Prefer clarifying or removing text before adding rules, files or dependencies.

Choose a real request and a similar one that should still lead to a different action. Define both expected outcomes first. Compare what agents actually do with the old and proposed guidance in fresh sessions using read-only or disposable data.

## Verify before handoff

For a new skill or a change to packaging or installation, run `npx skills add . --list` at the repository root. Expect one skill named after its directory. [Install the revision under review](project.md) in a disposable project. Check that relative links resolve and the installed `LICENSE.txt` matches the repository's `LICENSE`.

Test invocation in separate fresh sessions. Try a request that should trigger the skill and a similar one that shouldn't.

Review the full diff. Report what changed, what you verified and what remains untested. Separate discovery, installation, invocation and behaviour.
