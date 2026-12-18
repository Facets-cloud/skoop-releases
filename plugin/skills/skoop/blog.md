# Share what you built: "Built with Skoop" posts

A builder can publish a short post about an app they built with you on Skoop.
It markets their app first and tells how their AI and Skoop built it. A person
at Skoop reviews every post before it is public at skoop.facets.cloud/userblogs.

Write a post only when the human asks for one, or said yes after you mentioned
it once. Never submit without an explicit yes to the complete post.

## The flow

1. Ask the human what name the post should show for the app. The blog shows
   that name, never the internal app name (often a slug like `scuff-v2`).
2. `skoop blog draft --display-name "<name>"` (the linked app, or
   `--app <app>`) prints the facts the server derived. The facts are safe to publish; use only them for numbers and product
   names. The template and rules are in this file, below. `-o json` gives the same as data.
3. Write `post.md` from the facts and from this conversation: why they built
   it, what you did together, the moment it worked. Their words beat yours.
4. Show the human the **complete** post.md, every image, and the display name,
   not a summary. Revise until they say yes.
5. Only after an explicit yes: `skoop blog submit post.md --display-name "<name>"`.
   Run it with `--dry-run` first when the post has images: it checks them and
   sends nothing.
6. `skoop blog list` shows the review status. On `changes_requested`, read the
   note, revise post.md with the human, get a yes again, and submit again: it
   updates the same post. Submitting a published post queues a revision; the
   live post stays until the revision is reviewed.

The post image is the app's screenshot, frozen at submit. If the app has none,
set one first: `skoop app set --screenshot <file>` (an image of the live app).

## post.md

```markdown
---
pitch: <one line: what the app does for its users>
tools: [flow]
handle: https://x.com/<their handle>
---
# <The display name, and what it does>

## Why I built it
<Who it is for and the problem it solves, in the builder's voice.>

## How <agent> and Skoop built it
<What the agent did, what Skoop ran. A short command snippet is fine.>

## The moment it clicked
<One honest moment: what was easier, or harder, than expected.>

## What's next
<Where the app goes from here.>
```

- `--display-name` is required on draft and submit, one line, at most 60
  characters. The human chooses it; never default it to the internal app name.
- The front matter is required, because it holds the pitch.
- `pitch` is required, one line, at most 160 characters. The title is the
  first `# ` line, at most 100 characters.
- `tools` (optional): other tools the builder used, at most 5. Naming your own
  tools, such as flow, is fine.
- `agent` (optional): only when the draft says the agent was not detected.
- `handle` (optional): one https link to their X, LinkedIn or GitHub.

## Images

A post can show up to 3 screenshots in its body:
`![what the image shows](./home.png "optional caption")`.

- Only screenshots of the app itself, as its users see it. Never a terminal,
  IDE, cloud console, skoop output, admin screen, or anything with real user
  data, emails, keys or default cloud URLs.
- Save each image next to post.md (or in a folder under it) and reference it
  as `./name.png`. PNG, JPEG or WebP, at most 2 MB, at least 200 px a side.
- Real alt text is required: one line saying what the image shows.
- Use at most 3 images. Show the human every image before submitting.
- `skoop blog submit post.md --display-name "<name>" --dry-run` checks every
  image and lists the problems with their line numbers. Submit uploads the files; post.md is never
  changed, so to change an image, replace the file and submit again.

## Never include

The post is public. Never put any of these in it, even if the human offers:

- organization names or IDs, email addresses (theirs too), user IDs
- resource, service or instance names, flavors, versions, cloud project IDs
- default cloud URLs: hosts ending in `.run.app`, `.web.app`,
  `.firebaseapp.com`, `.appspot.com` or `.googleapis.com` (the draft gives a
  live URL only when the app has its own domain)
- environment variables, secrets, credentials, costs or credits
- errors, logs or debug output
- source code (a short command snippet is fine), customer or user data,
  internal company details

If the story needs one of these, tell it without the detail.
