# Release one skill from its own repository

The [shared workflow](../.github/workflows/release.yml) targets public GitHub.com repositories with [one self-contained skill](../README.md#write-a-skill). Keep the repository licence in `LICENSE` and an identical copy in `skills/<name>/LICENSE.txt`. Use relative Markdown links for packaged resources. The checks follow links and images in the package, including reference links. They cannot infer dependencies from prose or scripts.

## Add the caller

Save this as `.github/workflows/release.yml`. Adjust the push branch if your default branch has a different name.

```yaml
name: Check and release
on:
  pull_request:
    types: [opened, reopened, synchronize, edited]
  push:
    branches: [main]
  workflow_dispatch:

jobs:
  skill:
    permissions:
      contents: write
    uses: zenflow/skills/.github/workflows/release.yml@main
```

The caller sets the [maximum token permissions](https://docs.github.com/en/actions/reference/workflows-and-actions/reusing-workflow-configurations). Only the publication job gets write access. PR checks and installation verification use read access. No additional secrets are needed. Allow Actions to create releases and tags and push to the reserved `plugins` branch. Keep one publisher per repository.

GitHub [requires a ref](https://docs.github.com/en/actions/how-tos/reuse-automations/reuse-workflows#calling-a-reusable-workflow) across repositories. Choose who approves workflow updates.

- **Shared review** — Use `@main` for Zenflow skills that trust this repository to change their publisher. Each new run picks up merged updates automatically, including changes to the job with write access.
- **Independent review** — Replace `main` after the `@` with a [reviewed 40-character commit SHA](https://github.com/zenflow/skills/commits/main/). Upgrade or roll back by changing that SHA in a PR.

Both options load the helpers from the [exact workflow commit](https://docs.github.com/en/actions/reference/workflows-and-actions/contexts#job-context). Published skill versions stay tied to their own tags.

## Set up squash merges

Under **Settings → General → Pull Requests**, [allow squash merging](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/configuring-commit-squashing-for-pull-requests) and set the default commit message to **Pull request title**. Otherwise a one-commit PR can inherit that commit's title. For a squash-only repository, disable merge commits and rebase merging.

Include this in the skill repository's `AGENTS.md` so a fresh agent sees it when asked to merge.

```md
Follow the [release rules](https://github.com/zenflow/skills/blob/main/docs/release.md#choose-when-to-release)
when opening or merging PRs. Squash approved PRs with the checked PR title
as the commit title. Include only intentional release highlights and footers
in the body. Verify the resulting commit and release run.
```

The check validates the PR title and then the actual tip of each push. A malformed squash title stops that run before publication. Push a corrective commit with the intended type. A different but valid title can still change the bump, so check the title before confirming the merge.

## Choose when to release

- **New repository** — Merging the caller runs checks. Even a history full of features waits for approval. To publish **v0.1.0**, select **Actions → Check and release → Run workflow** on the current default branch. This dispatch releases the checked snapshot regardless of earlier commit titles.
- **Existing releases** — Inspect commits since the latest stable GitHub release before enabling pushes. Once a release exists, pushes and manual runs both process all outstanding non-merge commits. A setup commit alone needs no bump.
- **Every PR** — Use a [Conventional Commit](https://www.conventionalcommits.org/en/v1.0.0/) title. Optional scopes work with every type. Prefer `!` in the title for breaking changes so a title-only squash preserves them. Add optional highlights as Markdown bullets in the commit body.

| Squash subject or footer | Effect |
| --- | --- |
| `feat!: change the format` or a `BREAKING CHANGE:` / `BREAKING-CHANGE:` footer | Major, even before 1.0 |
| `feat: add a reference` | Minor |
| `fix:`, `perf:`, `revert:` | Patch |
| `build:`, `chore:`, `ci:`, `docs:`, `refactor:`, `style:`, `test:` | No bump on their own |

The largest bump wins once. A feature followed by two fixes moves v0.1.0 to v0.2.0. A later docs change keeps v0.2.0.

## What ships

The publisher checks the live default branch and commit, stages a ZIP and SHA-256 file on a [draft release](https://docs.github.com/en/code-security/concepts/supply-chain-security/immutable-releases), verifies both asset digests, then publishes. The ZIP contains `<name>/SKILL.md`, the licence and all supporting files. Release notes link to the README, assets and pinned installation commands.

The generated `plugins` branch serves [stable Skills CLI installs](project.md) even for skills without a plugin. It contains only the released `skills/` and `LICENSE`, plus two manifests if the released commit has a [plugin template](https://github.com/zenflow/spec-as-source-development/blob/v0.3.0/.github/plugin-template.json). Optional marketplace catalogues must point to that branch. Leave directory submissions and skill-specific evaluations to the skill repository.

Verification installs latest and pinned copies with both the Skills CLI and [GitHub CLI](https://cli.github.com/manual/gh_skill_install). It compares the package, lockfile refs and commits, and GitHub CLI tracking metadata, including the tag and skill tree. Successful installation alone says nothing about agent invocation or behaviour.

## Recover a failed run

1. Inspect the failed step, current default branch, releases (including drafts), tag target and assets. A failed lookup stops publication. A stale run skips publication or stops before the next write.
2. Once the failure is resolved, run the workflow on the current default branch. It resumes a matching draft and uploads only missing files. After publication it can restore missing assets on a mutable release and rebuild the generated branch from the tagged commit. With no new releasable commits, repeated success leaves the version and branch unchanged.
3. If the draft was interrupted and the branch advanced, inspect the draft before discarding it. A conflicting draft, incomplete upload marked `starter`, wrong digest or conflicting tag needs investigation. Remove only a confirmed failed upload from an unpublished draft. Never move a tag, overwrite a published asset or hand-edit `plugins`. Ship a correction in a new release if necessary.

## Test a workflow change

From this repository with Python 3.11+, Git, npm and a recent authenticated `gh` that supports `gh skill`, run the following in a virtual environment.

```sh
python3 -m pip install -r release/requirements.txt
python3 -B -m unittest discover -s release -v
```

The tests create a disposable Git remote, simulate GitHub release operations and run real local CLI checks. [The first caller](https://github.com/zenflow/skills/issues/5) tracks live publication separately.
