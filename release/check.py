"""Read-only validation of the caller or clean installs of its published skill."""
import json
import os
import re
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import unquote, urlsplit

import yaml
from markdown_it import MarkdownIt

from plan import TITLE
from publish import check_commit_title, git, release_files, require, rev


def document(content):
    match = re.fullmatch(r"---\n(.*?)\n---\n(.*)", content.replace("\r\n", "\n"), re.S)
    require(match, "Expected YAML frontmatter in SKILL.md")
    header, body = match.groups()
    return yaml.safe_load(header), body.lstrip("\n").removesuffix("\n")


def check_links(skill):
    parser = MarkdownIt().enable("table")
    for path in skill.rglob("*.md"):
        text = path.read_text()
        if path == skill / "SKILL.md":
            _, text = document(text)
        for block in parser.parse(text):
            for token in block.children or []:
                link = token.attrGet("href") or token.attrGet("src")
                if not link:
                    continue
                url = urlsplit(link)
                if url.scheme or url.netloc or not url.path:
                    continue
                target = (path.parent / unquote(url.path)).resolve()
                require(target.is_relative_to(skill.resolve()) and target.is_file(),
                        f"{path}: missing or external resource {link}")


def package():
    paths = git("ls-files", "-z").decode().split("\0")[:-1]
    definitions = [p for p in paths if Path(p).name.lower() == "skill.md"]
    require(len(definitions) == 1 and re.fullmatch("skills/[^/]+/SKILL[.]md", definitions[0]),
            "Expected exactly one skills/<name>/SKILL.md")
    skill = Path(definitions[0]).parent
    for path in map(Path, paths):
        if not path.is_relative_to("skills"):
            continue
        require(path.is_relative_to(skill) and path.is_file() and not path.is_symlink(),
                f"Unexpected package entry {path}")
        if path.suffix.lower() in (".md", ".markdown"):
            require(path.suffix == ".md", f"{path}: use .md for packaged Markdown")
        # Root checkout filters don't travel with the ZIP or the generated branch.
        require(path.read_bytes() == git("show", f"HEAD:{path.as_posix()}"),
                f"Git checkout changed {path}. Check .gitattributes and line endings.")
    for path in ("README.md", "LICENSE"):
        require(Path(path).is_file() and not Path(path).is_symlink(), f"Expected a regular {path}")
    licence = Path("LICENSE").read_bytes()
    require(licence.strip() and licence == (skill / "LICENSE.txt").read_bytes(), "Licence mismatch")
    metadata, body = document((skill / "SKILL.md").read_text())
    require(metadata["name"] == skill.name and metadata["description"].strip() and body.strip(),
            "Check skill name, description and instructions")
    check_links(skill)
    template = Path(".github/plugin-template.json")
    require(not template.is_symlink(), "Expected a regular plugin template")
    if template.exists():
        require(json.loads(template.read_text())["name"] == skill.name, "Wrong plugin template")
    for path in map(Path, [".agents/plugins/marketplace.json", ".claude-plugin/marketplace.json"]):
        if path.exists():
            plugin, = json.loads(path.read_text())["plugins"]
            source = plugin["source"]
            repo = os.environ["GITHUB_REPOSITORY"]
            require(template.exists() and plugin["name"] == skill.name and source["ref"] == "plugins"
                    and (source.get("repo") == repo or source.get("url") == f"https://github.com/{repo}.git"),
                    f"{path} must point to this repository's released plugin")
    return skill


def contents(folder):
    return {p.relative_to(folder).as_posix(): p.read_bytes() for p in folder.rglob("*") if p.is_file()}


def skills_install(skill, ref=None, commit=None):
    repo = os.environ["GITHUB_REPOSITORY"]
    source = f"{repo}#{ref}" if ref else str(Path.cwd())
    with TemporaryDirectory() as tmp:
        env = dict(os.environ, DISABLE_TELEMETRY="1")
        env.pop("GH_TOKEN", None)
        subprocess.run(["npx", "--yes", "skills@1", "add", source, "--skill", "*",
                        "--project", "--agent", "codex", "--copy", "--yes"], cwd=tmp, env=env, check=True)
        lock = json.loads(Path(tmp, "skills-lock.json").read_text())["skills"]
        require(list(lock) == [skill.name], "Unexpected Skills CLI discovery")
        if ref:
            entry = lock[skill.name]
            require((entry["source"], entry["ref"], entry["commit"]) == (repo, ref, commit),
                    f"Skills CLI did not install {source} at {commit}")
        require(contents(Path(tmp, ".agents/skills")) == contents(skill.parent), "Skills CLI files differ")


def github_install(skill, tag, pinned):
    repo = os.environ["GITHUB_REPOSITORY"]
    with TemporaryDirectory() as tmp:
        pin = ["--pin", tag] if pinned else []
        subprocess.run(["gh", "skill", "install", repo, skill.name, *pin, "--dir", tmp], check=True)
        expected = contents(skill)
        actual = contents(Path(tmp, skill.name))
        front, body = document(expected.pop("SKILL.md").decode())
        # gh reserializes YAML, normalizes the first blank lines and adds tracking fields.
        tracking = front.setdefault("metadata", {})
        tracking.update({"github-repo": f"https://github.com/{repo}", "github-ref": f"refs/tags/{tag}",
                         "github-repo-id": os.environ["GITHUB_REPOSITORY_ID"], "github-path": str(skill),
                         "github-tree-sha": rev(f"HEAD:{skill}")})
        if pinned:
            tracking["github-pinned"] = tag
        require(document(actual.pop("SKILL.md").decode()) == (front, body),
                f"GitHub CLI content or provenance differs for {tag} (pinned={pinned})")
        require(actual == expected, "GitHub CLI supporting files differ")


def check_title():
    if os.environ["GITHUB_EVENT_NAME"] == "pull_request":
        require(TITLE.fullmatch(os.environ["PR_TITLE"]), "Use a Conventional Commit title, e.g. fix: clarify setup")
    elif os.environ["GITHUB_EVENT_NAME"] == "push":
        check_commit_title()


if __name__ == "__main__":
    skill = package()
    if sys.argv[1] == "local":
        check_title()
        subprocess.run(["gh", "skill", "publish", "--dry-run"], check=True)
        release_files("HEAD", skill.name, "preview")
        skills_install(skill)
    else:
        tag = os.environ["TAG"]
        skills_install(skill, "plugins", os.environ["PLUGINS"])
        skills_install(skill, tag, rev("HEAD"))
        github_install(skill, tag, False)
        github_install(skill, tag, True)
