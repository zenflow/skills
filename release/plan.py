"""Adapted from zenflow/spec-as-source-development at 74d98e6 (see LICENSE)."""
import re

TITLE = re.compile(
    r"(feat|fix|perf|revert|build|ci|docs|chore|refactor|style|test)"
    r"(?:\([^)\n]+\))?(!)?: (\S.*)"
)
BREAKING = re.compile(r"^BREAKING[ -]CHANGE: (\S.*)", re.MULTILINE)
FOOTER = re.compile(r"(?:[\w-]+|BREAKING CHANGE)(?:: | #)\S")


def breaking_footer(message):
    # GitHub may append a separate co-author trailer after the release footer.
    for block in reversed(re.split(r"\n[ \t]*\n", message.rstrip())[1:]):
        if not FOOTER.match(block) or re.search(r"^ *(?:```|~~~)", block, re.MULTILINE):
            break
        if match := BREAKING.search(block):
            return match


def plan(previous, messages):
    if not re.fullmatch(r"v\d+\.\d+\.\d+", previous):
        raise ValueError(f"Expected a stable vX.Y.Z release, got {previous!r}")
    major, minor, patch = map(int, previous[1:].split("."))
    bump, changes = 0, []
    for message in messages:
        subject, _, body = message.partition("\n")
        match = TITLE.fullmatch(subject)
        if not match:
            continue
        kind, bang, summary = match.groups()
        breaking = breaking_footer(message)
        if bang or breaking:
            bump = 3
            changes.append(f"- **Breaking** {summary}")
            if breaking:
                changes.append(f"  - {breaking[1]}")
        elif kind == "feat":
            bump = max(bump, 2)
            changes.append(f"- {summary}")
        elif kind in ("fix", "perf", "revert"):
            bump = max(bump, 1)
            changes.append(f"- {summary}")
        else:
            continue
        # Preserve user-facing details from the squash commit.
        changes.extend("  " + line for line in body.splitlines() if line.startswith("- "))

    versions = [None, f"v{major}.{minor}.{patch + 1}", f"v{major}.{minor + 1}.0", f"v{major + 1}.0.0"]
    return versions[bump], "\n".join(changes)


def notes(repo, name, previous, tag, changes):
    url = f"https://github.com/{repo}"
    if previous:
        changes += f"\n\n[Full comparison]({url}/compare/{previous}...{tag})"
    return f"""## Changes

{changes}

## Install {tag}

```sh
npx skills add "{repo}#{tag}" --skill {name}
gh skill install {repo} {name} --pin {tag}
```

Choose either command. See the [{tag} README]({url}/blob/{tag}/README.md)
or the [current installation guide]({url}#readme) for the latest release.

[Skill ZIP]({url}/releases/download/{tag}/{name}-{tag}.zip) · [SHA-256]({url}/releases/download/{tag}/{name}-{tag}.zip.sha256) · [Licence]({url}/blob/{tag}/LICENSE)"""
