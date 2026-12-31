# Zenflow skills

Use [Manage Skills](https://github.com/zenflow/manage-skills#install) to install, update and check skills.

> Update all my personal skills from the zenflow/skills catalogue.

Match installed skills by [name and source](https://github.com/zenflow/manage-skills#specify-a-source-or-minimum-version). Only the named skills in a repository are part of the catalogue.

Zenflow skills follow the [Agent Skills standard](https://agentskills.io/specification). For a direct install, use the [Skills CLI](https://github.com/vercel-labs/skills) or [upload a skill ZIP to ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt). Find the ZIP under **Latest release** below.

Install a personal copy to reuse it across projects. Commit a project copy when everyone needs the same revision. To require skills in a project, see the [`AGENTS.md` example](https://github.com/zenflow/manage-skills#require-skills-in-a-project).

| When you want to… | Skill and source | Feedback |
| --- | --- | --- |
| Install, update or check the skills a project requires | [Manage Skills](https://github.com/zenflow/manage-skills) · [Latest release](https://github.com/zenflow/manage-skills/releases/latest) | [Issues](https://github.com/zenflow/manage-skills/issues) |
| Keep human intent authoritative while making implementation regenerable | [Spec-as-Source Development](https://github.com/zenflow/spec-as-source-development) · [Latest release](https://github.com/zenflow/spec-as-source-development/releases/latest) | [Issues](https://github.com/zenflow/spec-as-source-development/issues) |
| Find the critical path, start independent work early and carry a GitHub task through review | [Orchestrate Progress](https://github.com/zenflow/orchestrate-progress) · [Latest release](https://github.com/zenflow/orchestrate-progress/releases/latest) | [Issues](https://github.com/zenflow/orchestrate-progress/issues) |
| Set up Android tools, build apps and debug WebXR on Android devices | [Develop Android](https://github.com/zenflow/develop-android) · [Latest release](https://github.com/zenflow/develop-android/releases/latest) | [Issues](https://github.com/zenflow/develop-android/issues) |
| Take an Android XR release candidate through testing, store listing and a verified Google Play launch | [Launch Android XR](https://github.com/zenflow/launch-android-xr) · [Latest release](https://github.com/zenflow/launch-android-xr/releases/latest) | [Issues](https://github.com/zenflow/launch-android-xr/issues) |
| Set up GitHub PR previews and automatic releases on Cloudflare Workers | [Deploy Web](https://github.com/zenflow/deploy-web) · [Latest release](https://github.com/zenflow/deploy-web/releases/latest) | [Issues](https://github.com/zenflow/deploy-web/issues) |
| Solve a coding task with the smallest complete change | [Ponytail](https://github.com/DietrichGebert/ponytail), an independent companion by DietrichGebert | [Issues](https://github.com/DietrichGebert/ponytail/issues) |
| Deploy or review Cloudflare Workers | [`cf-cli`](https://github.com/cloudflare/skills/tree/main/skills/cf-cli), [`wrangler`](https://github.com/cloudflare/skills/tree/main/skills/wrangler) and [`workers-best-practices`](https://github.com/cloudflare/skills/tree/main/skills/workers-best-practices) from [cloudflare/skills](https://github.com/cloudflare/skills) | [Issues](https://github.com/cloudflare/skills/issues) |

## Where changes belong

[Open an issue here](https://github.com/zenflow/skills/issues) for the catalogue, authoring conventions or common tooling. Skill maintainers can [set up shared checks and releases](docs/release.md).

Each skill keeps its own identity, source, README, issues, version history, releases and licence. Use the links above for changes to a skill. The [SASD project](https://github.com/zenflow/spec-as-source-development) owns its methodology, positioning and adoption guide.

## Write a skill

[Start a skill repository](docs/starter.md) with a worked example you can install and test locally.

- **Agent instructions** go in [`skills/<name>/SKILL.md`](https://agentskills.io/specification). Match the YAML `name` to the directory and say when to use the skill in `description`. Keep needed resources and licence notices inside that directory. Use relative links.
- **Examples and installation** go in `README.md`. Show a request a reader can try.
- **Maintainer guidance** goes in `AGENTS.md`. The [template](templates/AGENTS.md) links to the [shared instructions](docs/maintain.md). Add skill-specific checks in your repository.
