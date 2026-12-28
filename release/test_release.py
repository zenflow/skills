"""Exercise the publisher against a bare Git remote and a disposable release service."""
import hashlib
import io
import json
import os
import shutil
import subprocess
import unittest
import zipfile
from contextlib import chdir
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import check
import publish
from plan import TITLE, plan
from publish import git, rev

SKILL = Path("skills/example")
LICENCE = (Path(__file__).parents[1] / "LICENSE").read_bytes()


class ReleaseTests(unittest.TestCase):
    def setUp(self):
        root = Path(self.enterContext(TemporaryDirectory()))
        git("init", "-q", "--bare", "-b", "trunk", root / "remote")
        git("init", "-q", "-b", "trunk", root / "caller")
        self.enterContext(chdir(root / "caller"))
        git("remote", "add", "origin", str(root / "remote"))
        git("config", "user.name", "Test")
        git("config", "user.email", "test@example.com")
        self.enterContext(patch.dict(os.environ, GITHUB_REPOSITORY="owner/example",
                                     GITHUB_REF="refs/heads/trunk", GITHUB_EVENT_NAME="push"))
        (SKILL / "references").mkdir(parents=True)
        Path("README.md").write_text("Example skill")
        Path("LICENSE").write_bytes(LICENCE)
        (SKILL / "LICENSE.txt").write_bytes(LICENCE)
        (SKILL / "SKILL.md").write_text("---\nname: example\ndescription: Use for examples.\n---\n"
                                        "See [details][ref].\n\n[ref]: references/help.md#start\n")
        (SKILL / "references/help.md").write_text("# Start\n")
        self.commit("feat: historical change")
        self.commit("ci: add the workflow")
        self.releases = []
        self.enterContext(patch.object(publish, "api", self.api))
        self.enterContext(patch.object(publish, "upload", self.upload))

    def commit(self, message):
        git("add", ".")
        git("commit", "-q", "--allow-empty", "-m", message)
        git("push", "-q", "origin", "HEAD:trunk")
        os.environ["GITHUB_SHA"] = rev("HEAD")

    def api(self, endpoint="", method="GET", body=None, *, pages=False):
        if pages:
            return [self.releases]
        if method == "POST":
            self.releases.append(dict(body, id=len(self.releases) + 1, assets=[], immutable=False))
            return self.releases[-1]
        if endpoint == "/latest":
            return next(r for r in reversed(self.releases) if not r["draft"])
        release = self.releases[int(endpoint[1:]) - 1]
        if method == "PATCH":
            self.assertEqual(len(release["assets"]), 2)
            self.assertTrue(release["draft"])
            tag = release["tag_name"]
            git("tag", tag, release["target_commitish"])
            git("push", "-q", "origin", f"refs/tags/{tag}")
            release.update(body)
        return release

    def upload(self, release, name, data):
        assets = release["assets"]
        self.assertNotIn(name, [a["name"] for a in assets])
        assets.append(dict(name=name, state="uploaded", data=data,
                           digest="sha256:" + hashlib.sha256(data).hexdigest()))

    def first(self):
        os.environ["GITHUB_EVENT_NAME"] = "workflow_dispatch"
        return publish.publish()

    def test_first_publication_and_next_bump(self):
        self.assertIsNone(publish.publish())
        self.assertFalse(self.releases)
        result = self.first()
        self.assertEqual(result["tag"], "v0.1.0")
        self.assertEqual(publish.refs()["refs/heads/stable"], rev("v0.1.0"))
        self.assertEqual(git("ls-remote", "origin", "refs/heads/plugins"), b"")
        archive, checksum = self.releases[0]["assets"]
        self.assertEqual(checksum["data"], f"{hashlib.sha256(archive['data']).hexdigest()}  example-v0.1.0.zip\n".encode())
        with zipfile.ZipFile(io.BytesIO(archive["data"])) as package:
            self.assertEqual(package.read("example/LICENSE.txt"), LICENCE)
            self.assertEqual(package.read("example/references/help.md"), b"# Start\n")
        os.environ["GITHUB_EVENT_NAME"] = "push"
        self.commit("docs: help")
        self.assertEqual(publish.publish(), result)
        self.commit("fix: repair examples")
        self.commit("feat(skill): support more examples\n\n- Include details.")
        self.assertEqual(publish.publish()["tag"], "v0.2.0")
        self.assertEqual(publish.refs()["refs/heads/stable"], rev("v0.2.0"))
        for fragment in ("repair examples", "Include details.", "v0.1.0...v0.2.0", "owner/example#v0.2.0",
                         "--pin v0.2.0", "/blob/v0.2.0/README.md", "example-v0.2.0.zip.sha256"):
            self.assertIn(fragment, self.releases[1]["body"])

    def test_resume_after_upload_and_after_publication(self):
        def interrupted(*args):
            self.upload(*args)
            raise TimeoutError

        with patch.object(publish, "upload", interrupted), self.assertRaises(TimeoutError):
            self.first()
        self.assertTrue(self.releases[0]["draft"])
        self.assertEqual(len(self.releases[0]["assets"]), 1)
        with patch.object(publish, "update_stable", side_effect=TimeoutError), self.assertRaises(TimeoutError):
            self.first()
        self.assertFalse(self.releases[0]["draft"])
        self.assertNotIn("refs/heads/stable", publish.refs())
        result = self.first()
        self.releases[0]["assets"].pop()
        self.assertEqual(self.first(), result)
        self.assertEqual(len(self.releases[0]["assets"]), 2)
        self.assertEqual(self.first(), result)
        self.assertEqual(len(self.releases), 1)

    def test_adopt_existing_release_name_and_installation(self):
        first = self.first()
        original = self.releases[0]["body"]
        self.assertIn("owner/example#readme", original)
        Path(".github").mkdir()
        notes = Path(".github/release-notes.md")
        installation = "Use [the guide](https://example.org/setup#install)."
        notes.write_text(f"# Example Tool\n\n{installation}\n")
        self.commit("ci: adopt shared releases")
        self.assertEqual(self.first(), first)
        self.assertEqual(self.releases[0]["body"], original)

        self.commit("fix: correct the example")
        notes.write_text("# Uncommitted name\n\nUncommitted instructions.\n")
        self.assertEqual(self.first()["tag"], "v0.1.1")
        release = self.releases[1]
        self.assertEqual(release["name"], "Example Tool v0.1.1")
        for fragment in ("correct the example", "owner/example#v0.1.1", "example --pin v0.1.1",
                         "/blob/v0.1.1/README.md", "example-v0.1.1.zip.sha256", installation):
            self.assertIn(fragment, release["body"])
        self.assertNotIn("owner/example#readme", release["body"])

    def test_invalid_release_notes_stop_before_drafting(self):
        Path(".github").mkdir()
        notes = Path(".github/release-notes.md")
        for text in ("", "No heading\n\nInstall.", "#  \n\nInstall.", "# Title\n"):
            with self.subTest(text=text):
                notes.write_text(text)
                self.commit("ci: edit release notes")
                with self.assertRaisesRegex(ValueError, "release-notes.md"):
                    self.first()
                self.assertFalse(self.releases)
        notes.unlink()
        notes.symlink_to("../README.md")
        self.commit("ci: link release notes")
        with self.assertRaisesRegex(ValueError, "regular"):
            self.first()
        self.assertFalse(self.releases)

    def test_retry_restores_exact_release_and_leaves_legacy_branch_alone(self):
        git("push", "-q", "origin", "HEAD~:refs/heads/plugins")
        legacy = git("ls-remote", "origin", "refs/heads/plugins")
        first = self.first()
        (SKILL / "references/help.md").unlink()
        (SKILL / "SKILL.md").write_text("unreleased")
        self.commit("chore: unfinished")
        git("push", "-q", "origin", ":refs/heads/stable")
        for _ in range(2):
            self.assertEqual(self.first(), first)
            self.assertEqual(publish.refs()["refs/heads/stable"], rev("v0.1.0"))
            self.assertEqual(git("ls-remote", "origin", "refs/heads/plugins"), legacy)
        self.assertEqual(len(self.releases), 1)

    def test_conflicting_stable_branch_stops_before_publication(self):
        other = git("commit-tree", "HEAD^{tree}", "-m", "other history").decode().strip()
        git("push", "-q", "origin", f"{other}:refs/heads/stable")
        with self.assertRaisesRegex(ValueError, "fast-forward"):
            self.first()
        self.assertEqual(publish.refs()["refs/heads/stable"], other)
        self.assertFalse(self.releases)

    def test_stale_and_unauthorized_runs(self):
        os.environ["GITHUB_REF"] = "refs/heads/other"
        self.assertIsNone(self.first())
        os.environ["GITHUB_REF"] = "refs/heads/trunk"
        git("push", "-q", "origin", "HEAD~:refs/heads/other")
        git("--git-dir=../remote", "symbolic-ref", "HEAD", "refs/heads/other")
        self.assertIsNone(self.first())
        git("--git-dir=../remote", "symbolic-ref", "HEAD", "refs/heads/trunk")
        old = rev("HEAD")
        self.commit("feat: newer")
        git("checkout", "-q", "--detach", old)
        os.environ["GITHUB_SHA"] = old
        self.assertIsNone(self.first())
        os.environ["GITHUB_EVENT_NAME"] = "pull_request"
        with self.assertRaises(ValueError):
            publish.publish()
        self.assertFalse(self.releases)

    def test_lookup_failure_and_conflicting_tag(self):
        with patch.object(publish, "api", side_effect=TimeoutError), self.assertRaises(TimeoutError):
            self.first()
        with patch.object(publish, "api", return_value=[{}]), self.assertRaisesRegex(ValueError, "listing"):
            self.first()
        git("push", "-q", "origin", "HEAD~:refs/tags/v0.1.0")
        with self.assertRaisesRegex(ValueError, "Conflicting tag"):
            self.first()
        self.assertFalse(self.releases)
        self.assertEqual(publish.refs()["refs/tags/v0.1.0"], rev("HEAD~"))

    def test_failed_latest_lookup_is_not_a_first_release(self):
        self.first()
        self.commit("feat: more")
        with patch.object(publish, "api", side_effect=[[self.releases], TimeoutError]), self.assertRaises(TimeoutError):
            self.first()
        self.assertEqual(len(self.releases), 1)

    def test_branch_advances_during_upload(self):
        def advance(*args):
            self.upload(*args)
            git("push", "-q", "origin", "HEAD:refs/heads/other")
            git("--git-dir=../remote", "symbolic-ref", "HEAD", "refs/heads/other")

        with patch.object(publish, "upload", advance), self.assertRaisesRegex(ValueError, "Stale"):
            self.first()
        self.assertTrue(self.releases[0]["draft"])
        self.assertFalse(publish.refs())

    def test_do_not_overwrite_damaged_assets_or_unrelated_draft(self):
        with patch.object(publish, "upload", side_effect=TimeoutError), self.assertRaises(TimeoutError):
            self.first()
        draft = self.releases[0]
        draft["name"] = "unrelated"
        with self.assertRaisesRegex(ValueError, "Conflicting draft"):
            self.first()
        draft["name"] = "example v0.1.0"
        self.first()
        draft["assets"][0]["digest"] = "wrong"
        with self.assertRaisesRegex(ValueError, "damaged asset"):
            self.first()
        self.assertEqual(draft["assets"][0]["digest"], "wrong")

    def test_package_checks(self):
        self.assertEqual(check.package(), SKILL)
        resource = SKILL / "references/help.md"
        resource.write_text("[outside](../../../README.md)")
        self.commit("docs: link outside the package")
        with self.assertRaisesRegex(ValueError, "resource"):
            check.package()
        resource.unlink()
        with self.assertRaisesRegex(ValueError, "package entry|resource"):
            check.package()
        resource.write_text("ok")
        (SKILL / "LICENSE.txt").write_text("wrong")
        self.commit("chore: change the packaged licence")
        with self.assertRaisesRegex(ValueError, "Licence"):
            check.package()

    def test_local_discovery_and_install(self):
        subprocess.run(["gh", "skill", "publish", "--dry-run"], check=True)
        check.skills_install(check.package())

    def test_actual_squash_subject_is_checked_after_merge(self):
        with patch.dict(os.environ, GITHUB_EVENT_NAME="pull_request", PR_TITLE="fix: repair install"):
            check.check_title()
        self.commit("Repair install (#17)")
        with self.assertRaisesRegex(ValueError, "commit"):
            check.check_title()
        self.commit("fix: repair install (#17)")
        check.check_title()

    def test_repair_first_release_with_a_legacy_title(self):
        self.commit("Legacy setup")
        with patch.object(publish, "update_stable", side_effect=TimeoutError), self.assertRaises(TimeoutError):
            self.first()
        self.assertEqual(self.first()["tag"], "v0.1.0")
        self.assertEqual(len(self.releases), 1)
        self.assertEqual(publish.refs()["refs/heads/stable"], rev("v0.1.0"))

    def test_manual_retry_cannot_publish_a_rejected_tip(self):
        first = self.first()
        self.assertEqual(first["tag"], "v0.1.0")
        self.commit("feat: pending change")
        (SKILL / "references/help.md").write_text("# Start\nUse JSON only.\n")
        self.commit("Remove YAML support (#12)")
        with patch.dict(os.environ, GITHUB_EVENT_NAME="push"):
            with self.assertRaisesRegex(ValueError, "Conventional Commit"):
                check.check_title()
        with self.assertRaisesRegex(ValueError, "Conventional Commit"):
            publish.publish()
        self.assertEqual(len(self.releases), 1)
        self.assertEqual(publish.refs()["refs/heads/stable"], first["commit"])
        self.commit("fix!: remove YAML support")
        self.assertEqual(publish.publish()["tag"], "v1.0.0")

    def test_checkout_must_match_packaged_bytes(self):
        Path(".gitattributes").write_text("skills/**/help.md text eol=crlf\n")
        self.commit("ci: change checkout line endings")
        git("clone", "-q", "../remote", "../runner")
        with chdir("../runner"):
            self.assertEqual((SKILL / "references/help.md").read_bytes(), b"# Start\r\n")
            with self.assertRaisesRegex(ValueError, "checkout.*help.md"):
                check.package()

    def test_packaged_markdown_uses_lowercase_md(self):
        for suffix in (".MD", ".markdown"):
            resource = SKILL / "references" / ("other" + suffix)
            resource.write_text("[Missing](absent.md)")
            self.commit("docs: add a Markdown reference")
            with self.subTest(suffix=suffix), self.assertRaisesRegex(ValueError, r"use \.md"):
                check.package()
            resource.unlink()

    def test_github_cli_accepts_windows_line_endings(self):
        text = (SKILL / "SKILL.md").read_text()
        self.assertEqual(check.document(text.replace("\n", "\r\n")), check.document(text))

    def test_same_files_from_wrong_ref_or_commit(self):
        def fallback(args, **kwargs):
            tmp = Path(kwargs["cwd"])
            shutil.copytree(SKILL, tmp / ".agents" / SKILL)
            entry = dict(source="owner/example", ref=ref, commit=sha)
            (tmp / "skills-lock.json").write_text(json.dumps({"skills": {"example": entry}}))

        commit = rev("HEAD")
        for ref, sha in [("trunk", commit), ("stable", rev("HEAD~"))]:
            with self.subTest(ref=ref), patch("check.subprocess.run", side_effect=fallback):
                with self.assertRaisesRegex(ValueError, "Skills CLI"):
                    check.skills_install(SKILL, "stable", commit)


class PlannerTests(unittest.TestCase):
    def test_breaking_footer_with_migration_instructions(self):
        for footer in ("BREAKING CHANGE", "BREAKING-CHANGE"):
            message = f"fix: remove YAML support\n\n{footer}: Use JSON instead."
            for details in ("\n\nSee the migration guide.", "\n```json\n{}\n```"):
                with self.subTest(footer=footer, details=details):
                    version, notes = plan("v0.1.0", [message + details])
                    self.assertEqual(version, "v1.0.0")
                    self.assertIn("Use JSON instead.", notes)

    def test_only_breaking_footers_trigger_a_major_release(self):
        for body in ("```text\nBREAKING CHANGE: demo\n```", "Example\nBREAKING-CHANGE: demo",
                     "Example: syntax\n~~~\nBREAKING CHANGE: demo\n~~~",
                     "```text\n\nBREAKING CHANGE: demo\n\n```\n\nThat was an example."):
            self.assertEqual(plan("v0.2.3", ["docs: explain syntax\n\n" + body]), (None, ""))
        message = "fix: update\n\nDetails.\n\nRefs #17\n  and #18\nBREAKING CHANGE: migrate\n\nCo-authored-by: Alice"
        self.assertEqual(plan("v0.2.3", [message]), ("v1.0.0", "- **Breaking** update\n  - migrate"))

    def test_conventions(self):
        for title in ("new feature", "feat:", "fix:  ", "bad: title"):
            self.assertIsNone(TITLE.fullmatch(title))
        for message in ("fix: repair", "perf: speed up", "revert: restore"):
            self.assertEqual(plan("v0.2.3", [message])[0], "v0.2.4")
        for message in ("chore(api)!: drop format", "refactor: change\n\nBREAKING CHANGE: migrate",
                        "fix: change\n\nBREAKING-CHANGE: migrate"):
            self.assertEqual(plan("v0.2.3", [message, "feat: add"])[0], "v1.0.0")
        self.assertEqual(plan("v0.2.3", ["ci: check", "docs: help", "other"]), (None, ""))
        with self.assertRaises(ValueError):
            plan("v1.0.0-beta", [])
