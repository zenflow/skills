# Set up and operate skill releases

For routine changes, see [PR titles and version bumps](maintain.md#open-and-merge-pull-requests).

The [shared workflow](../.github/workflows/release.yml) targets public GitHub.com repositories with [one self-contained skill](../README.md#write-a-skill). Use relative Markdown links for packaged resources. The checks follow links and images in the package, including reference links. They cannot infer dependencies from prose or scripts.

Keep the repository licence in `LICENSE` and an identical copy in `skills/<name>/LICENSE.txt`. For Zenflow’s own skills, copy [this repository’s MIT licence](../LICENSE) and set [`license: MIT`](https://agentskills.io/specification#license-field) in the `SKILL.md` frontmatter.

The checked-out skill files must match their committed bytes. If `.gitattributes` changes line endings on checkout, adjust it for the skill directory before publishing.

## Add the caller

If the repository already has a stable release, review all commits since that release before enabling pushes. The first push can publish outstanding changes. Keep one publisher per repository.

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

The caller sets the [maximum token permissions](https://docs.github.com/en/actions/reference/workflows-and-actions/reusing-workflow-configurations). Only the publication job gets write access. PR checks and installation verification use read access. No additional secrets are needed. Allow Actions to create releases and tags and push to the reserved `stable` branch.

GitHub [requires a ref](https://docs.github.com/en/actions/how-tos/reuse-automations/reuse-workflows#calling-a-reusable-workflow) across repositories. Choose who approves workflow updates.

- **Shared review** — Use `@main` for Zenflow skills that trust this repository to change their publisher. Each new run picks up merged updates automatically, including changes to the job with write access.
- **Independent review** — Replace `main` after the `@` with a [reviewed 40-character commit SHA](https://github.com/zenflow/skills/commits/main/). Upgrade or roll back by changing that SHA in a PR.

Both options load the helpers from the [exact workflow commit](https://docs.github.com/en/actions/reference/workflows-and-actions/contexts#job-context). Published skill versions stay tied to their own tags.

## Set up squash merges

Under **Settings → General → Pull Requests**, [allow squash merging](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/configuring-commit-squashing-for-pull-requests) and set the default commit message to **Pull request title**. Otherwise a one-commit PR can inherit that commit's title. For a squash-only repository, disable merge commits and rebase merging.

Use the [maintainer template](../templates/AGENTS.md) as the starting point for the skill repository's root `AGENTS.md`.

## First publication

To lock published tags and assets, [enable release immutability](https://docs.github.com/en/code-security/how-tos/secure-your-supply-chain/establish-provenance-and-integrity/prevent-release-changes) before publishing. It only applies to future releases. The GitHub CLI checks tag rulesets separately, so `gh skill publish --dry-run` can still warn about missing tag protection.

With no stable release, merging the caller runs checks only. After approval, select **Actions → Check and release → Run workflow** on the current default branch. This publishes the checked snapshot as **v0.1.0** regardless of earlier commit titles.

## What ships

The publisher checks the live default branch and commit, stages a ZIP and SHA-256 file on a [draft release](https://docs.github.com/en/code-security/concepts/supply-chain-security/immutable-releases), verifies both asset digests, then publishes. The ZIP contains `<name>/SKILL.md`, the licence and all supporting files. Release notes link to the README, assets and pinned installation commands.

By default, the release title uses the skill directory name and the current installation link opens the repository README. To keep an established project name and setup instructions, add `.github/release-notes.md`. Start with `# Project name` on the first line. The publisher appends the tag to that name and uses the remaining Markdown in place of the default installation link. Use absolute links. The pinned commands, tagged README and downloads stay automatic.

After verifying the release, the publisher creates or fast-forwards `stable` to the tagged commit. [Skills CLI installs](project.md) following `#stable` get that release even when the default branch has newer work. Marketplace distribution requires a separate decision and approval for each platform.

Verification installs latest and pinned copies with both the Skills CLI and [GitHub CLI](https://cli.github.com/manual/gh_skill_install). It compares the package, lockfile refs and commits, and GitHub CLI tracking metadata, including the tag and skill tree. Successful installation alone says nothing about agent invocation or behaviour.

## Recover a failed run

1. Inspect the failed step, current default branch, releases (including drafts), tag target and assets. A failed lookup stops publication. A stale run skips publication or stops before the next write.
2. Resolve the cause before retrying. For a malformed push title, push a corrective commit with the intended type. If the branch advanced during a draft, check its target before discarding it. Investigate any conflicting draft or tag, wrong digest or incomplete upload marked `starter`. Remove only a confirmed failed upload from an unpublished draft. Never move a tag, overwrite a published asset or hand-edit `stable`. Ship a correction in a new release if necessary.
3. Rerun the workflow on the current default branch. It resumes a matching draft, fills in missing assets on a mutable release and recreates a missing `stable` at the tagged commit. It never force-pushes a divergent branch.

If GitHub rejects creation of `stable` because the release contains an older workflow file, a maintainer can create the missing branch at the verified release tag and retry. Keep the workflow permissions unchanged.

## Test a workflow change

From this repository with Python 3.11+, Git, npm and a recent authenticated `gh` that supports `gh skill`, run the following in a virtual environment.

```sh
python3 -m pip install -r release/requirements.txt
python3 -B -m unittest discover -s release -v
```

The tests create a disposable Git remote, simulate GitHub release operations and run real local CLI checks. [The first caller](https://github.com/zenflow/skills/issues/5) tracks live publication separately.
