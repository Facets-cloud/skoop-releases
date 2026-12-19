# Skoop for Claude Code and Codex

The Skoop plugin gives Claude Code and Codex access to the Skoop CLI skill for building, deploying, inspecting, and managing apps on cloud infrastructure.

## What you need

- Claude Code or Codex
- The `skoop` CLI installed and logged in
- A Skoop account with an active trial or plan

Skoop is in beta. The plan starts with a 7-day free trial and requires a card. Cancel before the trial ends to avoid the US$9/month plan charge. The plan includes US$5 of cloud usage each month; additional cloud usage may require funds. See the [Skoop website](https://skoop.facets.cloud) for current details.

## Install the Skoop CLI

Follow the [plugin-mode CLI setup in the Skoop Quickstart](https://skoop.facets.cloud/docs#install-for-the-skoop-plugin).

Then create an account or sign in at [skoop.facets.cloud](https://skoop.facets.cloud), start the trial or plan, and authenticate in a terminal:

```sh
skoop login
```

In plugin mode, `skoop login` only signs you in. Run `skoop update --check` to see whether a binary update is available, and `skoop update` to install it manually. The plugin provides the skill.

The [Skoop documentation](https://skoop.facets.cloud/docs) has the setup guide and CLI reference.

## Data and privacy

This plugin runs the `skoop` CLI you installed. The CLI sends your app's code,
configuration and the secrets you set to the Skoop API (skoop.facets.cloud),
which builds and hosts the app on Google Cloud that Facets operates. Your
account keeps your name and email from your sign-in provider. On your
machine, the CLI writes `~/.skoop/` (your sign-in token in `config.json`, a
command history in `history.jsonl`, and the saved plugin mode), and links an app
folder with `.skoop/app.json`. In plugin mode, the CLI writes no skill files. See the
[Privacy Policy](https://skoop.facets.cloud/privacy) and
[Terms](https://skoop.facets.cloud/terms). Support: support@facets.cloud.

## Install this plugin

In Claude Code:

```text
/plugin marketplace add Facets-cloud/facets-marketplace
/plugin install skoop@facets
```

In Codex:

```sh
codex plugin marketplace add Facets-cloud/facets-marketplace
codex plugin add skoop@facets
```

In Claude's plugin directory, the same plugin is listed as `facets-skoop`. Install it from one place only, so Claude doesn't load the skill twice.

To load a local checkout in Claude Code, run this from the repository root:

```sh
claude --plugin-dir ./plugin
```

Before using the plugin, follow the [plugin-mode CLI setup](#install-the-skoop-cli) above.

## Skill source

The plugin ships the full Skoop skill as static files in `skills/skoop/`: `SKILL.md`, `conventions.md`, `report.md`, `blog.md` and `reference.md`. It does not download or install anything, and it reads nothing from outside the plugin folder. The only program it runs is the `skoop` CLI you installed.
