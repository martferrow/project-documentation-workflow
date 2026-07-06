from __future__ import annotations

import importlib.util
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

REPO_ROOT = Path(__file__).resolve().parents[1]
SKILL_SOURCE = REPO_ROOT / "skills" / "project-documentation-workflow"


def run_script(script: Path, root: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-B", str(script), "--root", str(root)],
        text=True,
        encoding="utf-8",
        errors="replace",
        capture_output=True,
        check=False,
    )


class SkillPackageTests(unittest.TestCase):
    def test_skill_metadata(self) -> None:
        content = (SKILL_SOURCE / "SKILL.md").read_text(encoding="utf-8")
        match = re.match(r"^---\n(?P<body>.*?)\n---", content, re.DOTALL)
        self.assertIsNotNone(match, "SKILL.md needs YAML frontmatter")

        fields: dict[str, str] = {}
        for line in match.group("body").splitlines():
            key, separator, value = line.partition(":")
            self.assertTrue(separator, f"invalid frontmatter line: {line}")
            fields[key.strip()] = value.strip()

        self.assertEqual({"name", "description"}, set(fields))
        self.assertRegex(fields["name"], r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
        self.assertLessEqual(len(fields["name"]), 64)
        self.assertTrue(fields["description"])
        self.assertLessEqual(len(fields["description"]), 1024)
        self.assertNotRegex(fields["description"], r"[<>]")

        self.assertFalse(
            (SKILL_SOURCE / "agents" / "openai.yaml").exists(),
            "Antigravity branch must not ship Codex-only UI metadata",
        )
        readme = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("~/.gemini/config/skills/project-documentation-workflow", readme)
        self.assertIn(".agents/skills/project-documentation-workflow", readme)
        self.assertIn(".agents/rules/project-documentation-workflow.md", readme)
        self.assertIn("What skills are available?", readme)

    def test_installed_layout_bootstrap_is_additive_and_guarded(self) -> None:
        with tempfile.TemporaryDirectory(prefix="skill smoke ") as temp:
            project = Path(temp) / "project with spaces"
            installed = (
                project
                / ".agents"
                / "skills"
                / "project-documentation-workflow"
            )
            project.mkdir(parents=True)
            (project / ".gitignore").write_text("node_modules/\n", encoding="utf-8")
            shutil.copytree(SKILL_SOURCE, installed)

            bootstrap = installed / "scripts" / "bootstrap_docs.py"
            guard = installed / "scripts" / "docs_guard.py"

            first = run_script(bootstrap, project)
            self.assertEqual(0, first.returncode, first.stdout + first.stderr)
            self.assertTrue((project / "docs" / "AI" / "BOOTSTRAP.md").is_file())
            self.assertTrue(
                (project / "docs" / "AI" / "_meta" / "registry.yaml").is_file()
            )
            self.assertEqual(
                ["node_modules/", "/docs/"],
                (project / ".gitignore").read_text(encoding="utf-8").splitlines(),
            )

            bootstrap_page = project / "docs" / "AI" / "BOOTSTRAP.md"
            bootstrap_page.write_text("custom project instructions\n", encoding="utf-8")
            second = run_script(bootstrap, project)
            self.assertEqual(0, second.returncode, second.stdout + second.stderr)
            self.assertEqual(
                "custom project instructions\n",
                bootstrap_page.read_text(encoding="utf-8"),
            )
            self.assertEqual(
                1,
                (project / ".gitignore")
                .read_text(encoding="utf-8")
                .splitlines()
                .count("/docs/"),
            )

            valid = run_script(guard, project)
            self.assertEqual(0, valid.returncode, valid.stdout + valid.stderr)

            broken_plan = (
                project
                / "docs"
                / "Plans"
                / "In_progress"
                / "broken-checkpoint.md"
            )
            broken_plan.write_text(
                "# Broken\n\nStatus: in_progress\n\n- [ ] STEP-01\n",
                encoding="utf-8",
            )
            invalid = run_script(guard, project)
            self.assertEqual(1, invalid.returncode)
            self.assertIn("must have exactly one CURRENT marker", invalid.stderr)

            broken_plan.write_text(
                "# Fixed\n\nStatus: in_progress\n\n- [ ] STEP-01 ← CURRENT\n",
                encoding="utf-8",
            )
            fixed = run_script(guard, project)
            self.assertEqual(0, fixed.returncode, fixed.stdout + fixed.stderr)

    def test_linked_worktree_fails_closed_without_git(self) -> None:
        spec = importlib.util.spec_from_file_location(
            "docs_guard", SKILL_SOURCE / "scripts" / "docs_guard.py"
        )
        self.assertIsNotNone(spec)
        self.assertIsNotNone(spec.loader)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)

        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / ".git").write_text("gitdir: elsewhere\n", encoding="utf-8")
            with mock.patch.object(module.shutil, "which", return_value=None):
                tracked, problem = module.tracked_docs(root)
        self.assertEqual([], tracked)
        self.assertIn("git executable is required", problem)


if __name__ == "__main__":
    unittest.main()
