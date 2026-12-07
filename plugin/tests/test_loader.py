"""Regression checks for the instructions consumed by the two agent hosts."""

from pathlib import Path
import re
import unittest


PLUGIN = Path(__file__).resolve().parents[1]
SKILL = (PLUGIN / "skills/skoop/SKILL.md").read_text(encoding="utf-8")
README = (PLUGIN / "README.md").read_text(encoding="utf-8")


class LoaderInstructionsTest(unittest.TestCase):
    def test_install_targets_match_the_current_host(self):
        commands = re.findall(
            r"(Claude Code|Codex): `(skoop skills install --agent \w+ -o json)`",
            SKILL,
        )
        self.assertEqual(
            commands,
            [
                ("Claude Code", "skoop skills install --agent claude -o json"),
                ("Codex", "skoop skills install --agent agents -o json"),
            ],
        )

    def test_json_conflict_stops_before_skill_is_read_even_with_exit_zero(self):
        guard = re.search(
            r"(?im)^\s*- .*nonempty `conflicts`.*exit code 0.*\bstop\b",
            SKILL,
        )
        self.assertIsNotNone(guard, "The JSON conflicts field must gate loading")
        read = SKILL.index("Read `<dir>/skoop/SKILL.md`")
        self.assertLess(guard.start(), read)

    def test_readme_explains_what_the_loader_runs(self):
        self.assertIn("runs `skoop skills install`", README)
        self.assertIn("active host", README)


if __name__ == "__main__":
    unittest.main()
