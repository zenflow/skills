# Start a skill repository

You’ll create a standalone Git repository for one agent skill, test the skill in a separate project and set up Zenflow’s shared release workflow.

The example skill, `check-test-totals`, helps release managers spot missing test results. “Does this report add up?” should trigger it. “Put this report in a table” shouldn’t.

For your own skill, pick an audience and two requests that define its scope. Replace `check-test-totals` throughout with your [skill name](https://agentskills.io/specification#name-field) and adapt both examples.

## Create the six files

Start in an empty directory with Git, Node.js, npm and a recent [GitHub CLI](https://cli.github.com/manual/gh_skill_publish).

```sh
git init -b main check-test-totals
cd check-test-totals
```

Create directories as needed. Copy these four files, then add the two examples below.

| File | What to put in it |
| --- | --- |
| `AGENTS.md` | Copy the [maintainer template](../templates/AGENTS.md) unchanged. Append skill-specific checks under a new heading. Here, verify the agent asks for final outcomes if retries count a test twice. |
| `LICENSE` | Use [Zenflow’s MIT licence](../LICENSE) for Zenflow skills. Elsewhere, choose your licence, copyright notice and matching `license` field. |
| `skills/check-test-totals/LICENSE.txt` | Copy `LICENSE` byte for byte. Include any other required notices in the skill folder. |
| `.github/workflows/release.yml` | Copy the [caller](release.md#add-the-caller). Zenflow skills trust `@main` to pick up merged changes automatically, including changes to the publisher with write access. |

### `skills/check-test-totals/SKILL.md`

[`npx skills init skills/check-test-totals`](https://github.com/vercel-labs/skills/blob/main/docs/commands.md#skills-init) creates just a generic `SKILL.md`. Skip it if you use the complete file below.

```markdown
---
name: check-test-totals
description: Check whether a test run's outcome counts add up to its reported total. Skip formatting-only requests.
license: MIT
---

# Check test totals

Compare counts from one run. If categories overlap, ask for mutually
exclusive counts before adding them.

Show the sum of the outcomes, including skips. Subtract it from the
reported total. Say how many tests are unaccounted for, how many extra
results were counted, or that the counts match. Never guess an outcome.
```

Keep [optional resources](maintain.md#keep-the-skill-self-contained) inside the skill folder and use relative links.

### `README.md`

Replace the fictional `zenflow/check-test-totals` with your GitHub repository. Keep manual alternatives in the shared guides.

````markdown
# Check test totals

Check a test report before sharing it with your release team.

> Does this report add up? 50 tests, 42 passed, 5 failed, 2 skipped.

The counts cover 49 tests. One test is unaccounted for.

> Format this report as a table only. 50 tests, 42 passed, 5 failed, 2 skipped.

Expect just the table with all four numbers unchanged.

## Install

Both methods follow the latest release. **Before the first release**, use `zenflow/check-test-totals#main` for the quoted source in the command and the repository line in the ChatGPT prompt.

**Codex and GitHub Copilot in VS Code** — Run from the project root.

```sh
npx skills add "zenflow/check-test-totals#stable" --project --agent codex github-copilot --copy --yes
```

Commit `.agents/skills/check-test-totals/` and `skills-lock.json` together. See the [project guide](https://github.com/zenflow/skills/blob/main/docs/project.md) for updates.

**In ChatGPT**, use the [install and update prompt](https://github.com/zenflow/skills/blob/main/docs/chatgpt.md) with `zenflow/check-test-totals` as the only repository.
````

## Try it before publishing

Run these commands from the skill repository. The dry run can warn about the missing Git remote at this stage.

```sh
npx skills add . --list
gh skill publish --dry-run
git init -b main ../trial
cd ../trial
npx skills add ../check-test-totals --project --agent codex github-copilot --copy --yes
```

1. Expect only `check-test-totals`. Verify the local source in `skills-lock.json` and compare `.agents/skills/check-test-totals/` with the original skill folder, including the licence.
2. [Invoke the installed skill](project.md#use-a-skill) for the first request.
3. Try each request in a fresh session without naming the skill. Compare the responses with the README.

## First release

For your own skill, commit all six files in the skill repository with a [Conventional Commit title](maintain.md#open-and-merge-pull-requests). [Configure the public GitHub repository](release.md#add-the-caller) and push to `main`. The first push runs checks only.

Once the revision is approved for publication, [run the workflow on main](release.md#first-publication) to publish v0.1.0. Verify the tag, `stable` and [release installs](release.md#what-ships) before sharing the README.
