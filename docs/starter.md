# Start a skill repository

You’ll create a standalone Git repository for one agent skill, test the skill in a separate project and set up Zenflow’s shared release workflow.

The example skill, **Story Turns**, lets you and an agent take turns telling a story. “Let’s make up a story together” should trigger it. “Tell me a bedtime story” shouldn’t.

## Ask an agent

Fill in the repository, audience and goal.

```text
Follow docs/starter.md in zenflow/skills to build a skill in <repository URL>
that helps <audience> <goal>. Choose two requests that show when to use it
and when to leave it alone. Test both and open a PR.

Wait for my approval to merge and to publish. Verify the release, then
open the catalogue PR and offer to install the skill in ChatGPT and in
projects I choose. Flag any steps that need my access or a decision.
```

## Choose a starting point

For local testing, use Git, Node.js, npm and a recent [GitHub CLI](https://cli.github.com/manual/gh_skill_publish).

**To try Story Turns locally**, run this in an empty directory. Keep the example names, URLs and licence. Stop after [testing](#test-the-installed-skill).

```sh
git init -b main story-turns
cd story-turns
```

**For a new Zenflow skill**, replace `story-turns` throughout with your [skill name](https://agentskills.io/specification#name-field). Decide who it helps, when it should take over and where it should stop. Adapt the instructions and both requests accordingly.

1. Start with a public GitHub repository named after the skill. Include a README when creating it. If it’s empty, make an initial README commit with permission so the PR has a base.
2. Confirm access to add workflows, [configure squash merges](release.md#set-up-squash-merges) and [start the first release](release.md#first-publication). Decide whether to enable release immutability before publishing. Ask the owner for help where access is missing.
3. In a clone, read the repository instructions and branch from the latest default branch. Preserve existing work. If a publisher or release already exists, [review the migration first](release.md#add-the-caller).

## Create the six files

Create directories as needed. Reuse these four files, then write the two below.

| File | What to put in it |
| --- | --- |
| `AGENTS.md` | Copy the [maintainer template](../templates/AGENTS.md) unchanged. Append skill-specific checks under a new heading. For Story Turns, check that the agent can switch from taking turns to finishing the story. |
| `LICENSE` | Use [Zenflow’s MIT licence](../LICENSE) for Zenflow skills. Elsewhere, choose your licence, copyright notice and matching `license` field. |
| `skills/story-turns/LICENSE.txt` | Copy `LICENSE` byte for byte. Include any other required notices in the skill folder. |
| `.github/workflows/release.yml` | Copy the [caller](release.md#add-the-caller), adjusting the default branch if needed. Zenflow skills trust `@main` to pick up merged changes automatically, including changes to the publisher with write access. |

### `skills/story-turns/SKILL.md`

[`npx skills init skills/story-turns`](https://github.com/vercel-labs/skills/blob/main/docs/commands.md#skills-init) creates just a generic `SKILL.md`. Skip it if you use the complete file below.

```markdown
---
name: story-turns
description: Take turns making up a story with the user. Use for collaborative storytelling. Skip requests for a complete story.
license: MIT
---

# Story Turns

Build on the storyteller’s ideas. Keep the details they invent.

On each turn, add one sentence, ask one open question about what
happens next, then stop. Leave the next choice to the storyteller.

If they ask you to finish, write the ending without another question.
```

Keep [optional resources](maintain.md#keep-the-skill-self-contained) inside the skill folder and use relative links.

### `README.md`

Use your own repository in place of the fictional `zenflow/story-turns`. The release link and `#stable` will work after the first release. To try a merged skill sooner, use the default branch as the source in either method, for example `zenflow/story-turns#main`.

````markdown
# Story Turns

Make up a story together, one turn at a time.

> Let’s take turns telling a story about a dragon who’s afraid of birthday candles.

Expect one sentence and a question. The next move is yours.

> Tell me a bedtime story about a dragon who’s afraid of birthday candles.

Expect a complete story.

## Install

Both methods follow the latest [release](https://github.com/zenflow/story-turns/releases/latest). To pin a version, use its tag, for example `zenflow/story-turns#v0.1.0`.

### In a project

With Node.js and Git installed, run this from the project root for Codex and GitHub Copilot in VS Code.

```sh
npx skills add "zenflow/story-turns#stable" --project --agent codex github-copilot --copy --yes
```

Commit `.agents/skills/story-turns/` and `skills-lock.json` together. See the [project guide](https://github.com/zenflow/skills/blob/main/docs/project.md#update-skills) for updates.

### In ChatGPT

Use the [install and update prompt](https://github.com/zenflow/skills/blob/main/docs/chatgpt.md) with `zenflow/story-turns` as the only repository.
````

## Test the installed skill

Start in the skill repository. Choose an unused directory for `../trial` and adjust `../story-turns` to match your checkout folder. A missing remote warning is normal for the local example.

```sh
npx skills add . --list
gh skill publish --dry-run
git init -b main ../trial
cd ../trial
npx skills add ../story-turns --project --agent codex github-copilot --copy --yes
```

1. Expect only `story-turns`. Verify the local source in `skills-lock.json` and compare `.agents/skills/story-turns/` with the original skill folder, including the licence.
2. [Invoke the installed skill](project.md#use-a-skill) for the first request. For Story Turns, follow up with “Now finish it.” Expect an ending without another prompt for your turn.
3. Try each request in a fresh session without naming the skill. Compare the responses with the README. Record whether the host showed the skill loading. If you can’t tell, mark automatic selection as unverified.

## Release and list a Zenflow skill

1. Back in the skill repository, commit on your branch. Open a PR with a [Conventional Commit title](maintain.md#open-and-merge-pull-requests) and the test results. Once checks pass and the owner approves merging, squash with that title. Verify the setup run passed without publishing.
2. With separate approval for the current revision, [run the workflow](release.md#first-publication) to publish v0.1.0. Verify the tag and `stable` point to that commit, the ZIP matches its checksum and [latest and pinned installs](release.md#what-ships) pass. Later merges can publish automatically.
3. Open a separate PR in `zenflow/skills` adding one row to the [catalogue](../README.md). Describe when to use the skill. Link its repository, `/releases/latest` and `/issues`. Check all three links. Keep the skill files in their own repository.
4. Offer to [install the release in ChatGPT](chatgpt.md) and [add it to selected projects](project.md). With permission, install it where requested. Use a PR per project for the skill folder and lockfile. Verify the revision and try the installed skill in a fresh session.
