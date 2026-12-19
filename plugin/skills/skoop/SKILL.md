---
name: skoop
description: Architect and ship a real app on real cloud infrastructure with the `skoop` CLI. Use whenever the user wants to build, deploy, scale, inspect or tear down an app, including any directory that holds a .skoop/app.json.
---

# Skoop CLI skill loader

This plugin loads Skoop's current CLI skill. It does not carry a copy of that skill.

1. Check whether `skoop` is installed in the current shell (`command -v skoop`, or `Get-Command skoop` in PowerShell).
2. If it is missing, send the user to the Skoop setup page, https://skoop.facets.cloud/docs, to install the CLI with the command shown there. Do not run an install command yourself. Stop before using Skoop.

3. Install or refresh the CLI skill for the host running this session. Run only the matching command. If you cannot determine the host, stop and ask the user which host they are using.

   - Claude Code: `skoop skills install --agent claude -o json`
   - Codex: `skoop skills install --agent agents -o json`

4. Parse stdout as a JSON array of host results before reading any installed files.

   - If the command exits nonzero, stdout is not a valid result array, or there is no single result whose `host` matches the chosen `--agent` target, report the failure and stop.
   - A nonempty `conflicts` array signals a conflict even with exit code 0. Report the conflict messages and stop before reading any skill files.
   - If the matching result has no usable `dir`, or `<dir>/skoop/SKILL.md` is missing, explain the problem and stop. Do not force an overwrite, use a bundled copy, or guess another path.

5. Read `<dir>/skoop/SKILL.md` in full using the matching result's `dir`. Follow that file as the source of truth and read its companion files from `<dir>/skoop/` when instructed.
