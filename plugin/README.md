# Skoop for Claude Code

Skoop helps Claude Code build and deploy apps on real cloud infrastructure. This plugin packages the Skoop agent skill. Claude uses it when you ask to build, deploy, inspect, or manage an app with Skoop.

## What you need

- Claude Code
- The `skoop` CLI installed and logged in
- A Skoop account with an active trial or plan

Skoop is in beta. The plan starts with a 7-day free trial and requires a card. Cancel before the trial ends to avoid the US$9/month plan charge. The plan includes US$5 of cloud usage each month; additional cloud usage may require funds. See the [Skoop website](https://skoop.facets.cloud) for current details.

## Install the Skoop CLI

On macOS or Linux, run the install command shown on the [Skoop setup page](https://skoop.facets.cloud/docs):

```sh
curl -fsSL "https://skoop.facets.cloud/install.sh?src=docs-setup" | sh
```

Then create an account or sign in at [skoop.facets.cloud](https://skoop.facets.cloud), start the trial or plan, and authenticate in a terminal:

```sh
skoop login
```

The [Skoop documentation](https://skoop.facets.cloud/docs) has the setup guide and CLI reference.

## Install this plugin

After the plugin is available in Claude's directory, install it from Claude Code's `/plugin` Discover screen. To try this draft locally, start Claude Code with the plugin directory:

```sh
claude --plugin-dir /path/to/skoop-plugin-draft
```

The plugin only supplies instructions. It does not install or run the Skoop CLI for you.
No `claude plugin install` command is listed because this package targets Anthropic's directory submission flow and no Claude Code plugin marketplace exists for it.

## Skill source

The plugin contains a small loader at `skills/skoop/SKILL.md`. It asks the CLI to install its current skill pack for Claude Code, then reads the installed `skoop/SKILL.md` from the directory reported by the CLI. The full skill and its companion files stay with the CLI, so this plugin does not carry a stale copy.
