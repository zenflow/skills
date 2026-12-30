# Zenflow skills

- **For yourself**, install once in [ChatGPT](docs/chatgpt.md) or [Codex and GitHub Copilot in VS Code](docs/project.md). One update serves every project using that copy.
- **For a team or a fixed revision**, [commit a project copy](docs/project.md#install-a-skill). Everyone gets the same files on checkout, independent of personal updates.

| When you want to… | Skill and source | Feedback |
| --- | --- | --- |
| Install, update or check the skills a project requires | [Manage Skills](https://github.com/zenflow/manage-skills) · [Latest release](https://github.com/zenflow/manage-skills/releases/latest) | [Issues](https://github.com/zenflow/manage-skills/issues) |
| Keep human intent authoritative while making implementation regenerable | [Spec-as-Source Development](https://github.com/zenflow/spec-as-source-development) · [Latest release](https://github.com/zenflow/spec-as-source-development/releases/latest) | [Issues](https://github.com/zenflow/spec-as-source-development/issues) |
| Find the critical path, start independent work early and carry a GitHub task through review | [Orchestrate Progress](https://github.com/zenflow/orchestrate-progress) · [Latest release](https://github.com/zenflow/orchestrate-progress/releases/latest) | [Issues](https://github.com/zenflow/orchestrate-progress/issues) |
| Take an Android XR release candidate through testing, store listing and a verified Google Play launch | [Launch Android XR](https://github.com/zenflow/launch-android-xr) · [Latest release](https://github.com/zenflow/launch-android-xr/releases/latest) | [Issues](https://github.com/zenflow/launch-android-xr/issues) |
| Solve a coding task with the smallest complete change | [Ponytail](https://github.com/DietrichGebert/ponytail), an independent companion by DietrichGebert | [Issues](https://github.com/DietrichGebert/ponytail/issues) |

## Require skills in a project

Require a skill only when work should stop without it. Install Manage Skills and the skills you need, then adapt the [short `AGENTS.md` example](https://github.com/zenflow/manage-skills#require-skills-in-a-project). Say when each requirement applies. Routine checks are local and read-only.

Manage Skills uses your personal copy unless the project contains or tracks its own. The project copy wins even if it's older. A missing folder or required reference should stop dependent work because falling back would hide a broken checkout.

Use a name when any unambiguous match will do. `owner/repo` requires a record tying that copy to its source. A minimum like `>=0.1.1` also needs a verifiable release version. A branch or commit alone can't prove it. If evidence is missing, the agent should stop and explain why.

## Where changes belong

[Open an issue here](https://github.com/zenflow/skills/issues) for the catalogue, shared installation and update guidance, authoring conventions or common tooling. Skill maintainers can [set up shared checks and releases](docs/release.md).

Each skill keeps its own identity, source, README, issues, version history, releases and licence. Use the links above for changes to a skill. The [SASD project](https://github.com/zenflow/spec-as-source-development) owns its methodology, positioning and adoption guide.

## Write a skill

[Start a skill repository](docs/starter.md) with a worked example you can install and test locally.

- **Agent instructions** go in [`skills/<name>/SKILL.md`](https://agentskills.io/specification). Match the YAML `name` to the directory and say when to use the skill in `description`. Keep needed resources and licence notices inside that directory. Use relative links.
- **Examples and installation** go in `README.md`. Show a request a reader can try.
- **Maintainer guidance** goes in `AGENTS.md`. The [template](templates/AGENTS.md) links to the [shared instructions](docs/maintain.md). Add skill-specific checks in your repository.
