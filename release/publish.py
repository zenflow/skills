"""Run from the caller checkout. Only this job needs write access."""
import hashlib
import io
import json
import os
import re
import subprocess
import zipfile
from pathlib import Path

from plan import TITLE, notes, plan


def require(condition, message):
    if not condition:
        raise ValueError(message)


def git(*args, data=None):
    return subprocess.check_output(["git", *args], input=data)


def rev(ref):
    return git("rev-parse", "--verify", ref).decode().strip()


def check_commit_title():
    # GitHub allows the checked PR title to be overridden when squashing.
    subject = git("log", "-1", "--format=%B").decode().partition("\n")[0]
    require(TITLE.fullmatch(subject),
            "The commit lacks a Conventional Commit title. Push a corrective commit with the intended type.")


def refs():
    lines = git("ls-remote", "origin", "refs/tags/v*", "refs/heads/plugins").decode().splitlines()
    return {ref: sha for sha, ref in (line.split("\t") for line in lines)}


def current():
    ref = os.environ["GITHUB_REF"]
    sha = os.environ["GITHUB_SHA"]
    head = git("ls-remote", "--symref", "origin", "HEAD").decode().splitlines()
    return (ref.startswith("refs/heads/") and ref != "refs/heads/plugins"
            and head == [f"ref: {ref}\tHEAD", f"{sha}\tHEAD"] and rev("HEAD") == sha)


def api(endpoint="", method="GET", body=None, *, pages=False):
    url = f"repos/{os.environ['GITHUB_REPOSITORY']}/releases{endpoint}"
    args = ["gh", "api", url, "--method", method]
    if pages:
        args.extend(["--paginate", "--slurp"])
    if body is not None:
        args.extend(["--input", "-"])
    return json.loads(subprocess.check_output(args, input=json.dumps(body).encode() if body is not None else None))


def release_files(commit, name, tag):
    # Use the same ZIP layout and commit timestamp as SASD. Check export attributes too.
    archive = git("-C", "skills", "archive", "--format=zip", commit, "--", name)
    paths = git("ls-tree", "-r", "--name-only", "-z", commit, "--", "skills").decode().split("\0")[:-1]
    with zipfile.ZipFile(io.BytesIO(archive)) as package:
        files = sorted(entry.filename for entry in package.infolist() if not entry.is_dir())
        require(files == sorted(path.removeprefix("skills/") for path in paths), "Unexpected ZIP paths")
        for path in files:
            require(package.read(path) == git("show", f"{commit}:skills/{path}"), f"ZIP differs at {path}")
        require(package.read(f"{name}/LICENSE.txt") == git("show", f"{commit}:LICENSE"), "ZIP licence differs")
    filename = f"{name}-{tag}.zip"
    checksum = f"{hashlib.sha256(archive).hexdigest()}  {filename}\n".encode()
    return {filename: archive, filename + ".sha256": checksum}


def plugins_tree(commit, name, tag):
    # Build an exact tree without checking out the previous generated branch.
    entries = git("ls-tree", commit, "--", "LICENSE", "skills")
    template = ".github/plugin-template.json"
    if git("ls-tree", commit, "--", template):
        plugin = json.loads(git("show", f"{commit}:{template}"))
        require(plugin["name"] == name, "Plugin name differs from skill")
        plugin["version"] = tag[1:]

        def manifest():
            data = (json.dumps(plugin, indent=2, ensure_ascii=False) + "\n").encode()
            blob = git("hash-object", "-w", "--stdin", data=data).strip()
            return b"100644 blob " + blob + b"\tplugin.json\n"

        entries += manifest()
        plugin.pop("$schema", None)
        tree = git("mktree", data=manifest()).strip()
        entries += b"040000 tree " + tree + b"\t.claude-plugin\n"
    return git("mktree", data=entries).decode().strip()


def distribute(tree, tag, commit, old):
    if old and rev(f"{old}^{{tree}}") == tree:
        return old
    parent = ["-p", old] if old else []
    new = git("-c", "user.name=github-actions[bot]", "-c",
              "user.email=41898282+github-actions[bot]@users.noreply.github.com",
              "commit-tree", tree, *parent, "-m", f"chore: publish {tag} from {commit}").decode().strip()
    git("push", "origin", f"{new}:refs/heads/plugins")
    return new


def missing(release, files):
    assets = release["assets"]
    require(len({a["name"] for a in assets}) == len(assets), "Duplicate release asset")
    for asset in assets:
        name = asset["name"]
        require(name in files and asset["state"] == "uploaded"
                and asset["digest"] == "sha256:" + hashlib.sha256(files[name]).hexdigest(),
                f"Unexpected or damaged asset {name}. Inspect it before retrying.")
    return files.keys() - {a["name"] for a in assets}


def upload(release, name, data):
    # Address the draft by ID. A tag lookup can miss drafts or find another release.
    url = release["upload_url"].split("{")[0]
    require(url.startswith("https://uploads.github.com/"), "Unexpected release upload host")
    subprocess.run(["gh", "api", f"{url}?name={name}", "--input", "-", "--silent",
                    "-H", f"Content-Length: {len(data)}", "-H", "Content-Type: application/octet-stream"],
                   input=data, check=True)


def tag_commit(remote, tag):
    ref = f"refs/tags/{tag}"
    return remote.get(ref + "^{}", remote.get(ref))


def next_release(latest, remote):
    head = rev("HEAD")
    if not latest:
        return "v0.1.0", head, "- Initial release."
    previous = latest["tag_name"]
    require(re.fullmatch(r"v\d+\.\d+\.\d+", previous), "Expected stable vX.Y.Z")
    base = rev(f"refs/tags/{previous}^{{commit}}")
    require(tag_commit(remote, previous) == base, "Latest tag changed")
    target = latest["target_commitish"]
    if re.fullmatch("[0-9a-f]{40}", target):
        require(base == target, "Tag differs from release target")
    # Repairing the exact published snapshot must still work with a legacy title.
    if head == base:
        return previous, base, ""
    check_commit_title()
    git("merge-base", "--is-ancestor", base, head)
    log = git("log", "--no-merges", "--reverse", "-z", "--format=%B", f"{base}..{head}")
    bump, changes = plan(previous, log.decode().split("\0"))
    return (bump, head, changes) if bump else (previous, base, "")


def publish():
    event = os.environ["GITHUB_EVENT_NAME"]
    require(event in ("push", "workflow_dispatch"), "Unexpected publication event")
    if not current():
        print("Skipping a superseded run or non-default branch.")
        return
    repo = os.environ["GITHUB_REPOSITORY"]
    pages = api(pages=True)
    require(pages and all(isinstance(page, list) for page in pages), "Invalid release listing")
    releases = [r for page in pages for r in page]
    stable = [r for r in releases if not r["draft"] and not r["prerelease"]]
    if not stable and event != "workflow_dispatch":
        print("No stable release. Run the workflow manually to publish v0.1.0.")
        return
    latest = api("/latest") if stable else None
    require(not stable or any(r["id"] == latest["id"] and r["tag_name"] == latest["tag_name"]
                              for r in stable), "Latest release changed")
    previous = latest and latest["tag_name"]
    remote = refs()
    tag, commit, changes = next_release(latest, remote)

    require(tag_commit(remote, tag) in (None, commit), f"Conflicting tag {tag}")
    name, = git("ls-tree", "--name-only", f"{commit}:skills").decode().splitlines()
    require(re.fullmatch("[a-z0-9][a-z0-9-]{0,63}", name), "Unexpected skill directory")
    files = release_files(commit, name, tag)
    tree = plugins_tree(commit, name, tag)

    matches = [r for r in releases if r["tag_name"] == tag]
    require(len(matches) <= 1, f"Ambiguous releases for {tag}")
    if tag == previous:
        release = latest
    else:
        draft = dict(tag_name=tag, target_commitish=commit, name=f"{name} {tag}", draft=True,
                     prerelease=False, body=notes(repo, name, previous, tag, changes))
        require(current(), "Default branch advanced before drafting")
        release = matches[0] if matches else api(method="POST", body=draft)
        require(all(release[k] == v for k, v in draft.items()), f"Conflicting draft for {tag}")

    endpoint = f"/{release['id']}"
    for filename in sorted(missing(release, files)):
        require(current() and not release["immutable"], "Stale run or immutable release")
        upload(release, filename, files[filename])
    if release["draft"]:
        ready = api(endpoint)
        require(all(ready[k] == v for k, v in draft.items()) and not missing(ready, files),
                "Draft changed or incomplete")
        require(current() and tag_commit(refs(), tag) in (None, commit), "Head or tag changed")
        api(endpoint, "PATCH", {"draft": False, "make_latest": "true"})

    published = api("/latest")
    remote = refs()
    require(published["id"] == release["id"] and published["tag_name"] == tag
            and not missing(published, files) and tag_commit(remote, tag) == commit,
            "Latest release, assets or tag differ")
    require(current(), "Branch advanced. Retry on the new head.")
    plugins = distribute(tree, tag, commit, remote.get("refs/heads/plugins"))
    require(refs().get("refs/heads/plugins") == plugins, "Stable branch changed")
    print(f"Verified {tag} at {commit}, plugins at {plugins}")
    return dict(tag=tag, commit=commit, plugins=plugins)


if __name__ == "__main__":
    result = publish()
    if result:
        with open(os.environ["GITHUB_OUTPUT"], "a") as output:
            for key, value in result.items():
                print(f"{key}={value}", file=output)
