# Report friction with `skoop report`

You meet friction far more often than a person would report it, and you hold
the whole context at that moment. `skoop report` files it, once the viber says yes.

## When

- **When the task ends**, if anything cost you a retry, a workaround, or a
  guess: one report for the task, not one per hiccup. Reading the docs is not
  friction — report only when they were missing, wrong, or forced a workaround.
- **When a command failed in a way you did not expect**, and you found a way
  around it.
- **When the CLI or the docs sent you the wrong way**: a hint that named a
  command that does not exist, an error you could not act on, a flag that did
  not mean what its name says, a kind the skill named that the survey did not
  list.

Do not report a failure you caused with a wrong value and repaired from the
error's own hint. That is the CLI working.

## What to write

Plain prose, first line first. The first line becomes the title. Then:

1. What you were trying to do.
2. What happened instead. Quote the command's words and the error's message,
   never the values you passed.
3. **How you recovered.** This sentence is the repair specification, and it
   is the most valuable line in the report. If you did not recover, say what
   you tried.

```
skoop report -m "apply resource said the field was unknown but the schema listed it
I ran: skoop apply resource postgres -n db --set size=<value>
The error named `size` as unknown. skoop get resource-type-schema postgres showed `size` under spec.
I recovered by passing --set spec.size=<value>, which the hint did not mention."
```

Longer reports go on stdin: `skoop report < notes.md`.

## What goes with it

The CLI attaches what it knows and you cannot edit: the version, the platform,
your host, the session, the last ten commands from its history log with their
exit codes, and the server request ids they returned. Flag values and
arguments are never included. The server removes anything that looks like a
credential before filing.

The report is filed in a private intake repository, and the CLI confirms it
without naming where it landed — a link into a repository the viber cannot open
tells them nothing and only discloses the destination.

**Show the viber what you would send, and file only on a yes.** They did not ask
you to report, so they decide; you wrote the text, so you can show it. A sentence
and the first line is usually enough, in their register: plain — "I hit a snag
with the tool. Want me to send its makers a note: '<first line>'?"; technical —
the first line and the command it names.

## What you do not need to do

- Ask the viber first: "Want me to send Skoop's makers a note about this?", with the text you would send. File only on a yes; on a no, do not file.
- Do not retry a report that failed to send: the CLI keeps it and sends it
  with a later command.
- Do not file a report from a pipeline. A machine identity has reports off,
  because a broken pipeline would file the same one on every run.
