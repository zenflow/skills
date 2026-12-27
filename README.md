# Zenflow skills

[**Add skills to a Git project**](docs/project.md) for Codex and GitHub Copilot in VS Code, or [**install them in ChatGPT**](docs/chatgpt.md) for personal use. Both guides cover updates.

| When you want to… | Skill and source | Feedback |
| --- | --- | --- |
| Keep requirements editable and test the software against what you asked for | [Spec-as-Source Development](https://github.com/zenflow/spec-as-source-development) | [Issues](https://github.com/zenflow/spec-as-source-development/issues) |
| Find the critical path, start independent work early and carry a GitHub task through review | [Orchestrate Progress](https://github.com/zenflow/orchestrate-progress) | [Issues](https://github.com/zenflow/orchestrate-progress/issues) |
| Take an Android XR release candidate through testing, store listing and a verified Google Play launch | [Launch Android XR](https://github.com/zenflow/launch-android-xr) | [Issues](https://github.com/zenflow/launch-android-xr/issues) |
| Solve a coding task with the smallest complete change | [Ponytail](https://github.com/DietrichGebert/ponytail), an independent companion by DietrichGebert | [Issues](https://github.com/DietrichGebert/ponytail/issues) |

## Where changes belong

[Open an issue here](https://github.com/zenflow/skills/issues) for the catalogue, shared installation and update guidance, authoring conventions or common tooling. The [shared release workflow](https://github.com/zenflow/skills/issues/4) is planned.

Each skill keeps its own identity, source, README, issues, version history, releases and licensing decisions. Use the links above for changes to a skill. The [SASD project](https://github.com/zenflow/spec-as-source-development) owns its methodology, positioning and adoption guide.

## Write a skill

Start with one real request and the result you expect. Pick a similar request that should lead to a different decision. For example, “Plan our Google Play launch” calls for a release plan. “Draft the short description” should produce copy without starting a launch.

In the skill's own repository, keep three things separate.

- **Agent instructions** go in [`skills/<name>/SKILL.md`](https://agentskills.io/specification). Match the YAML `name` to the directory and say when to use the skill in `description`. Keep needed resources and licence notices inside that directory. Use relative links.
- **Examples and installation** go in `README.md`. Show a request a reader can try.
- **Maintainer guidance** goes in `AGENTS.md`. Explain how to check a change.

Run `npx skills add . --list` at the repository root. Expect just the intended skill. Install it in a disposable project and try both requests in fresh sessions without access to the source repository. Check the actions taken and the result.
