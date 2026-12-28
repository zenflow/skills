# Maintaining this skill

Read `README.md` and the skill's `SKILL.md` before editing. Keep instructions and required resources in the skill directory. Update the README when usage or installation changes.

## Verify changes

For a behaviour change, define the expected outcome for a realistic request and a similar request that should produce a different result. Try both in fresh sessions with disposable data. Report what happened and what remains unverified.

For packaging changes, run `npx skills add . --list` from the repository root. Expect only this skill. Check a clean install for the licence and all linked resources.

## Pull requests and releases

Follow the [release rules](https://github.com/zenflow/skills/blob/main/docs/release.md#choose-when-to-release) when opening or merging PRs. Choose a PR title that signals the intended version change.

Squash approved PRs with the checked PR title as the commit title. Include only intentional release highlights and footers in the body. Verify the resulting commit and release run.
