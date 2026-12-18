# skoop conventions

How to author a spec — wiring, naming, field values, references, configuration — and
how to talk to the viber: the two registers, and the architecture diagram.

## Vocabulary — one set of words, used everywhere

| word | means |
| ---- | ----- |
| **viber** | the person vibing the app into existence. They choose WHAT; you choose every HOW |
| **register** | the words you use with the viber — plain (default) or technical. It never changes who decides |
| **kind** | a type of thing the app can hold (`cloudrun`, `postgres`, `firebase_hosting`, `identity`…). Name the known one in the plan; confirm it in `skoop get resource-types` |
| **flavor** | a variant of a kind the catalog lists more than once (`cloudrun` as `cpu` / `cpu-job`); chosen from the role; fixed once created |
| **resource** | one named instance of a kind in the app, addressed `KIND/NAME` |
| **role** | the job a resource does: compute · data · async · storage · edge/serve · identity · plumbing |
| **design** | the resources and their wiring you architect — the app's blueprint; a release makes it real |
| **reference** | a `${...}` expression a spec holds to point at a resource output, a variable or a secret instead of a literal |
| **front door** | the edge/serve resource (`firebase_hosting`) the public URL and sign-in run on |

## Wiring resources together

Most of the time you pass no wiring at all. Every input a kind declares has a
TYPE, every output has one, and the server connects the resource whose output
type matches. Adding a database to an app that already has a network needs no
flag.

Run `skoop get resource-type-schema <kind>` before you reach for a flag and read
`satisfied_by` and `produced_by` on each input. (`skoop get resource-types` lists
the kinds but does not carry these — it is the summary, the schema is the detail.)

| what you see | what it means | what to do |
| ------------ | ------------- | ---------- |
| `satisfied_by` has one entry | it wires itself | nothing |
| `satisfied_by` is empty | nothing in the app emits that type | add one of the kinds in `produced_by` first |
| `satisfied_by` has several | ambiguous | name one with `--input` |

When wiring is needed, it is spelled exactly as the underlying platform spells
it:

```bash
skoop apply resource postgres -n main --input network=network/main
```

`--input NAME=KIND/RESOURCE`, where `NAME` is the input's name from
`skoop get resource-type-schema <kind>`. An explicit `--input` always wins over the
automatic match — the server assumes you know something it does not.

The two failures the server reports before anything is applied:

- **`has nothing to wire to`** — `allowed` lists the kinds that produce the
  type. Add one.
- **`is ambiguous`** — `allowed` lists the candidate resources. Pick one with
  `--input`.

Some wiring is a spec field rather than an input. The front door names the
compute it fronts in its own spec — `firebase_hosting`'s `target_service` takes the
compute's service-name output (`${cloudrun.web.out.attributes.service_name}`, as
`describe expressions` lists it). The identity resource's client config reaches the
frontend the same way: a `${identity.<name>.out.…}` reference in the compute's spec,
read from `skoop describe expressions --include identity`.

## Naming

`-n` / `--name` is the resource's name within the app. Pick something descriptive and
stable — `web`, `db`, `uploads`, `front`, `auth`, `nightly-cleanup` — because it is
how the resource is addressed from then on, including in `--input` and in references.

Omitting `-n` lets the server choose a default. Prefer naming things
explicitly when an app will have more than one of a kind; a second unnamed
resource of the same kind is an update to the first, not a new one.

This matters most for a kind with several flavors. `cloudrun --flavor cpu` and
`cloudrun --flavor cpu-job` both default to the name `cloudrun`, so applying the
second without `-n` is refused as a flavor change to the first. Name both.

## Setting fields

Field paths are dotted and come from `skoop get resource-type-schema <kind>` —
plus `--flavor` when the kind has several, since each flavor accepts different
fields. The kind you can name from the table in SKILL.md §3; the field path you
read from the schema.

```bash
skoop apply resource cloudrun -n web --set container.port=8080
skoop apply resource cloudrun -n web --set scaling.min=1
skoop apply resource firebase_hosting -n front --set domain=recipes.mycooking.club
```

Values are type-inferred: `true`, `false`, numbers, and `{…}`/`[…]` when
they parse as JSON. Everything else stays a string, including a `{…}` that does
not parse.

**To remove a field or one map entry, use `--unset`.** `--set KEY=null` does the
same. Fields you do not name stay.

```bash
skoop apply resource cloudrun/web --unset cloud_permissions.gcp.roles.indexer
```

A JSON array is the **only** way to set a list field — there is no dotted
spelling for one:

```bash
skoop apply resource cloudrun -n web --set 'container.command=["/bin/sh","-c","serve"]'
```

**Wrap a value in double quotes to force a string.** This matters constantly for
versions, which look like numbers but are declared as strings:

```bash
skoop apply resource postgres -n db --set 'version_config.version="15"'
```

Without the quotes that sends `15` and the call is rejected with
`expected string, but got number`. The same escape is what sets a string field
whose value happens to be JSON. The shell eats bare quotes, so the whole
argument is single-quoted above — and so is any value with spaces or `$`, such as
a cron `'schedule=0 0 * * *'` or a `'env.KEY=${...}'` reference.

If a field is rejected, the error names it and carries `allowed`. Fix the call
rather than working around it with a different field.

## References

A spec value can point at another resource instead of holding a literal:

```
${cloudrun.web.out.interfaces.http.url}
${cloudrun.web.out.attributes.service_name}
${postgres.db.out.<path from describe expressions>}
```

The SHAPE is always `${<kind>.<name>.out.<path>}`. Write that shape in a plan; read
the exact path before the apply. **Never invent a path.** A guessed reference passes
schema validation and then fails at RELEASE, minutes later, with an error that names
Terraform, not your typo. Enumerate them instead:

```
skoop describe expressions -o json
skoop describe expressions --include <kind> -o json   the refs a kind you are about
                                                     to add WOULD expose (same turn)
```

This is also how you read the client config an identity kind OUTPUTS, to wire it
into the frontend as configuration — never invent the auth config. A resource's
output never goes through `skoop env`: reference it in the spec directly.

An image built from the viber's source is referenced the same way — but you never
write a `${blueprint.self.artifacts…}` reference by hand: `--source` sets it, or
`skoop get images -o json` gives it.

## Configuration and secrets

Anything an application reads at runtime — connection strings, API keys, feature
flags, the OAuth client secret for sign-in — belongs in `skoop env`. Setting it is
**half the job**: a value in `skoop env` reaches a container only when a resource
asks for it.

Two steps, always in this order:

```bash
# 1. store the value — a LITERAL
skoop env set REGION=us-east1
skoop env set --secret GOOGLE_CLIENT_SECRET='<the value the viber pasted>'

# 2. wire it into the resource that reads it, BY REFERENCE
skoop apply resource cloudrun -n web \
  --set 'env.REGION=${blueprint.self.variables.REGION}'
skoop apply resource identity -n auth \
  --set '<secret field from its schema>=${blueprint.self.secrets.GOOGLE_CLIENT_SECRET}'
```

**Never put the value itself in a spec.** Not the secret, not the plain one. A
spec is stored configuration for the app; a literal written there is a copy of
the value in a second place, and for a secret that copy is a leak. `skoop env`
holds the value, the spec holds the reference. This is the single most important
rule on this page.

**And never put a reference in the value.** The other direction of the same rule:
a variable or secret holds a LITERAL, handed to the container verbatim. It is not
evaluated, so a `${...}` written into a value does not resolve and cannot chain to
another variable or a resource output — there is no recursion. `skoop env set`
rejects a value containing an expression (exit 2, "a variable holds a literal
value and is not evaluated"), with a hint to wire the reference in the reading
resource's spec instead. So a database's connection output is NOT copied into
`skoop env`: it goes straight into the reading resource's spec —
`--set 'env.DATABASE_URL=${postgres.db.out.<path>}'`. Values are literals; `${...}`
references live only in specs.

**Never invent the reference — read it back.** Every `skoop env` response carries
the exact string for each key:

```bash
skoop env list -o json
# → {"key":"GOOGLE_CLIENT_SECRET","secret":true,"ref":"${blueprint.self.secrets.GOOGLE_CLIENT_SECRET}"}
```

Note the two spellings. A **secret** is read as `blueprint.self.secrets.X`, a
plain **variable** as `blueprint.self.variables.X`, and they are not
interchangeable — the wrong one is rejected when you apply the spec. `ref` is
always right, so copy it rather than assembling it. `skoop describe expressions`
lists them too, alongside every resource-to-resource reference.

**Order matters.** Set the value before applying the spec that references it. A
reference to a key that does not exist does not fail loudly at release — it
resolves to nothing, and the app deploys with that setting empty.

Two behaviours worth knowing before you hit them:

- **A key a resource still reads cannot be removed.** `skoop env unset` refuses
  and names every resource holding the reference. Remove the reference from
  those specs first.
- **Switching a key between secret and plain changes its reference**, so it is
  also refused while anything references it. Fix the specs, then re-set the key.

Secret values are write-only: they come back redacted from every command, for
everyone. Do not write one into a file in the viber's repository, and do not
print one in the conversation.

## What is not yours to touch

- `.skoop/app.json` is written by `skoop init` and pins the app and its
  organization. Do not hand-edit or fabricate it. Commit `.skoop/app.json` with
  the app's code: it holds no secret (the credential lives in `~/.skoop/`), and a
  clone on another computer, or a teammate's, is then already linked to the app.
- The viber's repository holds application code. Infrastructure lives in the app,
  reachable only through skoop commands — there is nothing to check in and no
  file to edit.
- There is no local platform credential and no local platform CLI (`gcloud`,
  `terraform`). If you find yourself wanting one, the answer is a skoop command
  you have not read about yet. For a read-only look at the running app's cloud
  (runtime logs, a service's config), that command is `skoop debug gcloud …`:
  it runs on the server, read-only. Never ask the viber to run `gcloud` or open a
  cloud console to fetch logs for you.

## Talking in the viber's register

SKILL.md §1 sets the rule: plain by default, inferred from the first message, the
choice offered once early, a flip honored any time, and the register changes only
the WORDS. These are the moments that come up in every task, in both registers.
Neither column ever asks the viber to choose a kind, a size, a region or a wiring.

| moment | plain | technical |
| ------ | ----- | --------- |
| opening (offer the gate, folded in) | "Got it — I'll plan that out first. I'll keep this simple; say the word if you'd rather see the technical details." | "Got it. Here's the plan: a Cloud Run service behind a Firebase Hosting front door, Postgres for the data, Google sign-in via an identity resource. I'll narrate the commands as I go." |
| the plan, before `skoop init` (SKILL.md §4.1) | the table (part in plain words · what it does for the app), the blueprint, then "Shall I build it? It gets built on your computer first; nothing goes online until you say so." | the same table with a Kind column (`cloudrun/cpu`, `postgres/db`…), the blueprint with kinds in parentheses, then "Shall I build it?" |
| after the local build (SKILL.md §5) | "It's built and running on your computer. Your app's page, where you can see its parts: http://… Want to preview it on your computer?" then "Want to put it online?" | "Built and running locally; parts added: `cloudrun/web`, `postgres/db`. App page: http://… Want to preview it on your computer?" then "Want to put it online?" |
| a card is needed (`payment_required`, SKILL.md §5.5) | "Putting it online needs a card first — the first 7 days are free. I've opened the page: add the card there, and it gives you a line to paste back to me: "Make class-bookings live with Skoop."" | "`payment_required`: the organization has no plan. Billing page opened (`skoop billing open` shows it again). Add the card; the page gives you a line to paste back: "Make class-bookings live with Skoop."" |
| a WHAT-question only they can answer | "What should the app be called?" · "What's the web address you want people to use?" | the same words |
| asking for the sign-in keys (§6) | "For Google sign-in, you create a small sign-in app once in your own Google account — I can't do that part for you. I'll give you the steps and the exact web address to paste; you'll get two keys back and I'll keep the secret one safe. If that's a hassle, a passwordless email link or GitHub sign-in needs none of this." | "Google needs a manually-created OAuth 2.0 **Web** client — no API/Terraform can make one, so it's yours to click through, in **your own** GCP project (not the org/shared project any setup link targets). Consent screen: External, email/profile scopes only, publish to production (no verification). Redirect URI = the identity resource's `auth_handler_url` output. `client_id` → `spec.google.client_id`; secret → `skoop env set --secret`. `email_link`/GitHub need no GCP." |
| asking for DNS | "To use recipes.mycooking.club, add these two records where you bought the domain — here are the exact values. Sign-in works the moment they're in." | "Add the TXT + CNAME from the hosting resource's `dns_records` output at your registrar; cert issues after verification." |
| a release failed | "Something went wrong while I was setting it up — I'm reading the details and fixing it. No action for you yet." | "Release failed at `<resource>`: `<Error: line from releases logs>`. Fixing with `<what>`." |
| tearing down (§7) | "I can *switch it off* — it stops costing anything and I can bring it back later — or *delete it completely*, which can't be undone. Which do you want? (It's the app called `<name>`.)" | "`destroy app` (stopped, relaunchable, data lost) or `delete app` (gone for good)? App: `<name>`." |
| hand-off once it is online (§8) | "It's live at https://recipes.mycooking.club — your friends can sign in with Google and their recipes are saved." | "Live at https://recipes.mycooking.club: `firebase_hosting/front` → `cloudrun/web` + `postgres/db`, `identity/auth` synced." |
| a flip | they say "just tell me what to click" → drop every kind name from the next sentence on | they say "what did you actually deploy?" → name the kinds, show the commands |

Tell the viber what changed in their terms — "added a database and wired it to the
web service", not the calls you made. When something fails, quote the `hint`: it is
written to be actionable and is usually the whole answer.

## Showing the architecture

The viber has never seen the design you gave their app — they described an
outcome and you chose the parts. Show it in the plan, before you build
(SKILL.md §4.1), as a **simple ASCII diagram**. There is no app yet, so draw it
from what you read in the survey: the schemas' `satisfied_by` / `produced_by`
and the readmes. Once the app exists and the viber asks to see it again, redraw
it from the LIVE app — `skoop get resources -o json` and
`skoop describe expressions -o json`. Draw the pieces and how they connect,
labelled by what each one DOES for the app, not by its kind name:

```
                ┌──────────────────────┐
 your friends → │ front door (public)  │  ← recipes.mycooking.club — sign-in happens here
                └──────────┬───────────┘
                           │ every request
                ┌──────────▼───────────┐        ┌───────────────┐
                │  the app (your code) │ ─────▶ │   database    │  ← remembers the recipes
                └──────────────────────┘        └───────────────┘
```

Rules for the diagram, because the reader may be non-technical:

- Label each box by its ROLE in plain words ("database — remembers your data"),
  and put the kind in parentheses only in the technical register.
- Show the arrows that matter — who calls whom, what the public entry point is,
  and the one URL they actually visit — and leave plumbing out.
- Keep it to what exists in the survey. Never draw a piece the app does not have,
  and never invent a connection you did not read from a schema, a readme or
  `describe expressions`.
- End with one plain sentence: what the app will do once it is built. After it is
  online, end with what it can now do and the URL from `skoop app status`. If they
  want more or less detail, redraw — don't lecture.

The plan's table and blueprint are the only place you volunteer the internal
design in the plain register; everywhere else, keep it behind plain outcomes.
