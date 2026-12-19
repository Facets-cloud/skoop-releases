# Skoop for Claude Code and Codex

The Skoop plugin gives Claude Code and Codex access to the Skoop CLI skill for building, deploying, inspecting, and managing apps on cloud infrastructure.

## What you need

- Claude Code or Codex
- The `skoop` CLI installed and logged in
- A Skoop account with an active trial or plan

Skoop is in beta. The plan starts with a 7-day free trial and requires a card. Cancel before the trial ends to avoid the US$9/month plan charge. The plan includes US$5 of cloud usage each month; additional cloud usage may require funds. See the [Skoop website](https://skoop.facets.cloud) for current details.

## Install the Skoop CLI

Install the CLI with the command shown on the [Skoop setup page](https://skoop.facets.cloud/docs) for your system.

Then create an account or sign in at [skoop.facets.cloud](https://skoop.facets.cloud), start the trial or plan, and authenticate in a terminal:

```sh
skoop login
```

The [Skoop documentation](https://skoop.facets.cloud/docs) has the setup guide and CLI reference.

## Data and privacy

This plugin runs the `skoop` CLI you installed. The CLI sends your app's code,
configuration and the secrets you set to the Skoop API (skoop.facets.cloud),
which builds and hosts the app on Google Cloud that Facets operates. Your
account keeps your name and email from your sign-in provider. See the
[Privacy Policy](https://skoop.facets.cloud/privacy) and
[Terms](https://skoop.facets.cloud/terms). Support: support@facets.cloud.

## Install this plugin

After the plugin is available in Claude's directory, install it from Claude Code's `/plugin` Discover screen. To load a local checkout in Claude Code, run this from the repository root:

```sh
claude --plugin-dir ./plugin
```

Install the Skoop CLI separately before using the plugin. With access to the
Facets marketplace, you can install the plugin in Claude Code using:

```text
/plugin marketplace add Facets-cloud/claude-plugin
/plugin install facets-skoop@facets-marketplace
```

In Codex, configure GitHub authentication for Git over HTTPS if the marketplace
repository is private, then run:

```sh
codex plugin marketplace add Facets-cloud/claude-plugin
codex plugin add facets-skoop@facets-marketplace
```

## Skill source

When the skill is invoked, its loader at `skills/skoop/SKILL.md` runs `skoop skills install` for the active host. It uses the `claude` target in Claude Code and the `agents` target in Codex. If the CLI reports a conflict, the loader stops and reports it before reading the installed skill. The CLI supplies the full skill and its companion files.
