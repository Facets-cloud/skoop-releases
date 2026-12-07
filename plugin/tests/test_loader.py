"""Regression checks for the instructions consumed by the two agent hosts."""

from pathlib import Path
import re
import unittest


PLUGIN = Path(__file__).resolve().parents[1]
SKILL = (PLUGIN / "skills/skoop/SKILL.md").read_text(encoding="utf-8")
README = (PLUGIN / "README.md").read_text(encoding="utf-8")


# Keep this preamble under explicit review. Early access can be phrased
# without naming SKILL.md or using a particular verb.
APPROVED_BEFORE_SKILL_READ = """\
---
name: skoop
description: Architect and ship a real app on real cloud infrastructure with the `skoop` CLI. Use whenever the user wants to build, deploy, scale, inspect or tear down an app, including any directory that holds a .skoop/app.json.
---

# Skoop CLI skill loader

This plugin loads Skoop's current CLI skill. It does not carry a copy of that skill.

1. Check whether `skoop` is installed in the current shell (`command -v skoop`, or `Get-Command skoop` in PowerShell).
2. If it is missing, give the user the matching install command from the Skoop setup docs, then stop before using Skoop:

   ```sh
   curl -fsSL "https://skoop.facets.cloud/install.sh?src=docs-setup" | sh
   ```

   On Windows PowerShell, use:

   ```powershell
   irm "https://skoop.facets.cloud/install.ps1?src=docs-setup" | iex
   ```

3. Install or refresh the CLI skill for the host running this session. Run only the matching command. If you cannot determine the host, stop and ask the user which host they are using.

   - Claude Code: `skoop skills install --agent claude -o json`
   - Codex: `skoop skills install --agent agents -o json`

4. Parse stdout as a JSON array of host results before reading any installed files.

   - If the command exits nonzero, stdout is not a valid result array, or there is no single result whose `host` matches the chosen `--agent` target, report the failure and stop.
   - A nonempty `conflicts` array signals a conflict even with exit code 0. Report the conflict messages and stop before reading any skill files.
   - If the matching result has no usable `dir`, or `<dir>/skoop/SKILL.md` is missing, explain the problem and stop. Do not force an overwrite, use a bundled copy, or guess another path.

"""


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
        read_step = "5. Read `<dir>/skoop/SKILL.md`"
        before_read, actual_read_step, _ = SKILL.partition(read_step)
        self.assertEqual(actual_read_step, read_step, "The loader must read the validated skill")
        self.assertMultiLineEqual(
            APPROVED_BEFORE_SKILL_READ,
            before_read,
            "Review every instruction before the installed skill is read",
        )

    def test_readme_explains_what_the_loader_runs(self):
        self.assertIn("runs `skoop skills install`", README)
        self.assertIn("active host", README)


if __name__ == "__main__":
    unittest.main()
