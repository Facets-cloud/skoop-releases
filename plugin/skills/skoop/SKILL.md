---
name: skoop
description: Architect and ship a real app on real cloud infrastructure with the `skoop` CLI. Use whenever the user wants to build, deploy, scale, inspect or tear down an app — including any directory that holds a .skoop/app.json.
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

3. Install or refresh the CLI skill for Claude Code:

   ```sh
   skoop skills install --agent claude -o json
   ```

4. Use the `dir` path reported by that command. Read `<dir>/skoop/SKILL.md` in full. Follow that file as the source of truth. Read its companion files from `<dir>/skoop/` when its instructions call for them.
5. If the command fails, reports a conflict, or gives no Claude skill directory, explain the result and stop. Do not force an overwrite, use a bundled copy, or guess another path.
