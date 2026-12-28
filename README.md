# Zenflow skills

[**Install skills in a Git project**](docs/project.md) for Codex and GitHub Copilot in VS Code, or [**install them in ChatGPT**](docs/chatgpt.md) for personal use. Both guides cover updates.

| When you want to… | Skill and source | Feedback |
| --- | --- | --- |
| Keep human intent authoritative while making implementation regenerable | [Spec-as-Source Development](https://github.com/zenflow/spec-as-source-development) | [Issues](https://github.com/zenflow/spec-as-source-development/issues) |
| Find the critical path, start independent work early and carry a GitHub task through review | [Orchestrate Progress](https://github.com/zenflow/orchestrate-progress) · [Latest release](https://github.com/zenflow/orchestrate-progress/releases/latest) | [Issues](https://github.com/zenflow/orchestrate-progress/issues) |
| Take an Android XR release candidate through testing, store listing and a verified Google Play launch | [Launch Android XR](https://github.com/zenflow/launch-android-xr) · [Latest release](https://github.com/zenflow/launch-android-xr/releases/latest) | [Issues](https://github.com/zenflow/launch-android-xr/issues) |
| Solve a coding task with the smallest complete change | [Ponytail](https://github.com/DietrichGebert/ponytail), an independent companion by DietrichGebert | [Issues](https://github.com/DietrichGebert/ponytail/issues) |

## Where changes belong

[Open an issue here](https://github.com/zenflow/skills/issues) for the catalogue, shared installation and update guidance, authoring conventions or common tooling. Skill maintainers can [set up shared checks and releases](docs/release.md).

Each skill keeps its own identity, source, README, issues, version history, releases and licence. Use the links above for changes to a skill. The [SASD project](https://github.com/zenflow/spec-as-source-development) owns its methodology, positioning and adoption guide.

## Write a skill

[Start a skill repository](docs/starter.md) with a worked example you can install and test locally.

- **Agent instructions** go in [`skills/<name>/SKILL.md`](https://agentskills.io/specification). Match the YAML `name` to the directory and say when to use the skill in `description`. Keep needed resources and licence notices inside that directory. Use relative links.
- **Examples and installation** go in `README.md`. Show a request a reader can try.
- **Maintainer guidance** goes in `AGENTS.md`. The [template](templates/AGENTS.md) links to the [shared instructions](docs/maintain.md). Add skill-specific checks in your repository.
