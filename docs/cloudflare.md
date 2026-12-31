# Cloudflare previews and releases

For one static page, reuse an existing site's previews, release checks and rollback if you can.

## Choose a skill

| Task | Use |
| --- | --- |
| Maintain a project with a Wrangler config | [wrangler](https://github.com/cloudflare/skills/tree/main/skills/wrangler) |
| Start a Worker or use `cloudflare.config.ts` | [cf-cli](https://github.com/cloudflare/skills/tree/main/skills/cf-cli) |
| Review custom Worker code | [workers-best-practices](https://github.com/cloudflare/skills/tree/main/skills/workers-best-practices) |

Keep these optional. Check what your host and any installed [Cloudflare plugin](https://chatgpt.com/plugins/cloudflare) already provide. [Manage Skills](https://github.com/zenflow/manage-skills#manage-your-installations) can install individual skills without Cloudflare credentials.

> Install `wrangler` from `cloudflare/skills` for me personally. Follow `main` when I request updates. Keep the repository's [Apache licence](https://github.com/cloudflare/skills/blob/main/LICENSE) from the same revision.

> Update my personal `wrangler` skill from `cloudflare/skills`.

## Start a project

> Set up PR previews for this project. Keep one deployment path. Show me the exact revision to review, how to follow new changes and how to undo a release. Test locally first. Ask before connecting accounts or deploying.

Keep an existing deployment workflow. For a new public site, [Workers Builds](https://developers.cloudflare.com/workers/ci-cd/builds/) can post [PR checks and preview links](https://developers.cloudflare.com/workers/ci-cd/builds/git-integration/github-integration/) without a custom workflow.

Check [build permissions](https://developers.cloudflare.com/workers/ci-cd/builds/configuration/#api-token) first. The generated token can edit other Workers, storage and routes. Restrict it or use [GitHub Actions](https://developers.cloudflare.com/workers/previews/examples/) with [Editor on the existing Worker](https://developers.cloudflare.com/workers/authorization/workers/). Even that role can publish to production. Run untrusted changes without credentials.

### Example for a new static site

Put only public files in `public/`. Run `npm install --save-dev --save-exact cf` and commit the lockfile. In [cloudflare.config.ts](https://developers.cloudflare.com/cf/projects/cloudflare-config/), use your Worker name and today's date.

```ts
import { defineConfig } from "cf/config"

export default defineConfig({
  worker: { name: "preview-rehearsal", compatibilityDate: "2026-12-01" }
})
```

Run [`npx cf deploy ./public --dry-run`](https://developers.cloudflare.com/cf/ci/) to check the build. A preview dry run checks arguments only.

Once ready to publish, connect the GitHub repository in Workers Builds. Enable preview builds and set these commands. **Every push to the production branch can publish**, including a direct push.

| Build | Command |
| --- | --- |
| Preview | `npx cf previews deploy ./public` |
| Production (`main`) | `npx cf deploy ./public` |

## Prove it works

1. Open a test PR with [separate test resources](https://developers.cloudflare.com/workers/previews/resources/). Check the preview against the PR head and confirm production stayed unchanged. [Previews](https://developers.cloudflare.com/workers/previews/) are public by default. Test private access controls on every URL with synthetic content first.
2. Push a visible change. The branch URL should follow it. Review the exact deployment URL, or a protected link that rejects stale revisions. Check what happens to old links when the review closes.
3. Before merging, compare the combined release with the approved candidate. Get fresh approval for changed output. Record the previous [version for rollback](https://developers.cloudflare.com/workers/versions-and-deployments/rollbacks/), then verify the live files after release.
