# Release one skill from its own repository

The [shared workflow](../.github/workflows/release.yml) targets public GitHub.com repositories with [one self-contained skill](../README.md#write-a-skill). Keep the repository licence in `LICENSE` and an identical copy in `skills/<name>/LICENSE.txt`. Use relative Markdown links for packaged resources. The checks follow links and images in the package, including reference links. They cannot infer dependencies from prose or scripts.

## Add the caller

Save this as `.github/workflows/release.yml`. Replace `<sha>` with the full reviewed commit SHA from [zenflow/skills](https://github.com/zenflow/skills/commits/main/). Adjust the push branch if your default branch has a different name.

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
    uses: zenflow/skills/.github/workflows/release.yml@<sha>
```

The caller sets the [maximum token permissions](https://docs.github.com/en/actions/reference/workflows-and-actions/reusing-workflow-configurations). Only the publication job gets write access. PR checks and installation verification use read access. No additional secrets are needed. Allow Actions to create releases and tags and push to the reserved `plugins` branch. Keep one publisher per repository.

To upgrade, review the changes between pins and replace the SHA in a PR. The workflow loads [its own revision](https://docs.github.com/en/actions/reference/workflows-and-actions/contexts#job-context) of the helpers. To roll back the automation, restore the prior pin. Keep published versions intact.

## Choose when to release

- **New repository** — Merging the caller runs checks. Even a history full of features waits for approval. To publish **v0.1.0**, select **Actions → Check and release → Run workflow** on the current default branch. This dispatch releases the checked snapshot regardless of earlier commit titles.
- **Existing releases** — Inspect commits since the latest stable GitHub release before enabling pushes. Once a release exists, pushes and manual runs both process all outstanding non-merge commits. A setup commit alone needs no bump.
- **Every PR** — Use a [Conventional Commit](https://www.conventionalcommits.org/en/v1.0.0/) title and keep it as the squash subject. Optional scopes work with every type. Add highlights as Markdown bullets in the commit body.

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
