# Olshansky's Personal Site <!-- omit in toc -->

- [Source Code](#source-code)
- [Deployment](#deployment)
- [Development](#development)
  - [Finish a branch](#finish-a-branch)
- [Today I X](#today-i-x)
- [Resources](#resources)
  - [TODO / Ideas](#todo--ideas)
  - [General](#general)
  - [Blogs](#blogs)
  - [Personal](#personal)
    - [Videos](#videos)
- [TV \& Movies](#tv--movies)
  - [Inspiration](#inspiration)
  - [Things I want to change:](#things-i-want-to-change)
    - [About page:](#about-page)

## Source Code

[github.com/Olshansk/olshansk.github.io](https://github.com/Olshansk/olshansk.github.io)

## Deployment

Live site: [olshansky.info](https://olshansky.info)

Deployed by **Vercel** on every push to `main`; pull requests get preview deployments.

- Dashboard: [vercel.com/olshansky/olshansk-github-io](https://vercel.com/olshansky/olshansk-github-io)
- Build config: [`vercel.json`](vercel.json) — this is the source of truth for `HUGO_VERSION`.

GitHub Pages is no longer used. When bumping Hugo, update `vercel.json` and
`.github/workflows/capture.yaml` together so CI validates the version production builds.

## Development

```bash
hugo server
```

### Finish a branch

For a reviewed blog/TIX batch, follow the repository's
[close-out-tix skill](.agents/skills/close-out-tix/SKILL.md). It covers the final
proofreading pass, publishable frontmatter, exact PR/branch mapping, validation,
squash merge, local and remote cleanup, and pulling main. It also handles
shared unpublished local-main commits without dropping their changes.

From a clean feature branch, with its commits pushed and an existing PR targeting `main`:

```bash
make finish-branch-online
```

Requires Bash, Git, and an authenticated GitHub CLI (`gh`).
The command requires an open, non-draft PR with its head matching the local commit.
It squash-merges the PR into one commit, verifies the merge on `origin/main`,
switches to `main`, fast-forwards it, then deletes the local and remote feature branch.
GitHub CLI supplies the squash commit message.

Required checks, reviews, and Git hooks still apply. Fork PRs are unsupported.
A queued merge stops before cleanup and retains the feature branch. Once GitHub
merges it, verify `origin/main` and finish cleanup manually.
Local main with unpublished commits is rejected before merging.
If the merge completes but local cleanup fails, follow the reported error before
retrying cleanup. A remote branch that changed after merging is retained.
Remote deletion uses an exact-commit lease; main is never force-pushed.
Merging into `main` triggers the site's Vercel deployment.

To finish locally while offline:

```bash
make finish-branch-offline
```

Optionally set the single commit's subject:

```bash
make finish-branch-offline MESSAGE="feat: describe the finished change"
```

- `MESSAGE` is optional and applies only to `finish-branch-offline`. It defaults to the latest
  feature commit's subject and is passed literally through the environment.
- Offline mode needs Bash and Git 2.38 or later, committed work, and local `main`.
  It checks for conflicts, creates one squash commit on the existing local main,
  and deletes only the local feature branch. No remote or GitHub CLI is required.
- It does not fetch, push, merge a PR, or delete a remote branch. Local main may
  differ from GitHub. Standard local Git hooks still run.
- Conflicts stop before switching branches. A failed commit retains the source
  branch and staged squash on main; fix and commit, or run `git reset --merge HEAD`
  and switch back to the retained feature branch.
- Offline commits are unpublished. When online, fetch and reconcile with
  `origin/main` before publishing through a PR. The original remote feature branch
  and PR, if present, require separate review and cleanup.

Run `make test-finish-branch` to test offline squashes with network commands blocked,
plus PR merge verification and cleanup with a local bare remote and mocked GitHub CLI.
These checks also run as part of `make test` and CI.

## Today I X

- **One archive** at `/tix/` includes blogs, thoughts, quotes and every other individual entry.
- **Previous and Next** follow the full archive order on every TIX entry, including quotes and readings.
  The first and last entries link to their one neighbor.
- **Four pinned filters** show all entries (TIX), quotes (TIQ), blogs (TIB) and thoughts (TIT).
  More tags lists the remaining published actions.
- **Three stored tags** identify each entry, e.g. `["TIX", "TIT", "TodayIThought"]`.
  The two action badges filter the archive. Keep subjects in `topics`.
- **Buttondown signup** appears above the footer on every page, directly below the profile buttons on the homepage.
  TIX and its filtered archives also offer signup above the filters.
  Buttondown forms stay out of Markdown exports and feeds.

[The action registry](data/tix.json) supplies codes, full names and pinned order to both Hugo and the capture tools.
Add a unique code and full name there before introducing a new action.
Never reassign an existing code. For example, Tweeted uses TITw because Thought uses TIT.

| Contents | RSS |
|---|---|
| Everything published, including reviews and running logs | `/index.xml` |
| Individual writing entries | `/tix/index.xml` |
| Blogs | `/tags/todayiblogged/index.xml` |
| Thoughts | `/tags/todayithought/index.xml` |
| Quotes | `/tags/todayiquoted/index.xml` |
| Reading notes and excerpts | `/tags/todayiread/index.xml` |

Retire the old writing routes and feeds without redirects.
Keep the standalone quotes and ideas logs separate.
When migrating, check that the full archive and each filtered feed contain exactly the expected published entries, with original prose, dates, sources and assets intact.
One dated source yields one article. Drafts stay out of production.

Each new capture target creates its own branch from `origin/main`, commits only its entry, runs capture tests and a production Hugo build, and opens a custom draft PR.
Requires authenticated `gh`, Git push access, Hugo, and uv.
The working checkout is left on its current branch. Each run reports its retained PR worktree for follow-up edits or failure recovery.
The targets never merge PRs. All new entries use `draft: false` so they publish when merged; GitHub PRs remain draft for review. The close-out skill converts selected content to `draft: false` and checks its page in a normal production build before merging. Unrelated existing drafts remain untouched.

Create a blog entry from a Markdown body file (without frontmatter):

```bash
make new_blog TITLE="My post" BODY_FILE=/absolute/path/body.md
```

Capture a quote (AUTHOR and SOURCE are optional; never invent them):

```bash
make new_quote TITLE="A quote worth keeping" TEXT="Exact words" AUTHOR="Credited author" DATE=2026-10-17
```

Capture a sourced excerpt (SOURCE and AUTHOR are required):

```bash
make new_excerpt TITLE="An excerpt worth keeping" BODY_FILE=/absolute/path/excerpt.txt SOURCE="https://example.com/article" AUTHOR="Source author" DATE=2026-10-17
```

`TEXT` and `BODY_FILE` are alternatives. A body file avoids shell escaping for long text.
Dates default to the current day in America/Los_Angeles; pass `DATE` explicitly when capturing another day.
Quotes and excerpts preserve the supplied text as blockquotes with linked attribution and source author metadata.
Do not add commentary unless requested.
Use `new_reading` for a local template. The `add_quote` and `add_tix` helpers update the standalone logs.
Use any registered code for the generic command.

```bash
make new_tix ACTION=TIT TITLE="A thought" TEXT="Complete text" DATE=2026-10-17
```

**Resuming an existing draft**

1. Update the selected draft branch against main and review any conflicts.
2. Preview `make migrate_draft FILE="content/posts/my-draft.md"`. Older two-tag TIX files can also be upgraded in place.
3. Repeat with `APPLY=1` to write the converted file. Check its diff, attribution, links, date and draft flag.
4. Run `make test` and `make test_workflow` before updating that draft PR.

Hugo produces `/llms.txt` and `/llms-full.txt` on each build from published pages. Run `make llms` to inspect them in `public/`.

When an agent invokes a PR target, attach the returned PR URL to the chat.

**Verification**

- `make test` compares the published articles with the filters, feeds, metadata and local links.
- The Saving Human Intelligence fixture pins the reviewed July blog to the original Markdown hash. Update that fixture only when intentionally editing the source.
- For the optional browser replay, use Node with Playwright and Chrome installed. Start Hugo on loopback and pass its origin as the first argument. The replay intercepts signup requests, including a failure and retry. Set `TIX_SCREENSHOTS` to a temporary directory to capture the layouts.

```bash
node tests/replay_tix.cjs http://127.0.0.1:4188
```

## Resources

Platform: [gohugo.io](https://gohugo.io/)
Theme: [hugo-coder](https://github.com/luizdepra/hugo-coder) \* [Configurations](Reference: https://github.com/luizdepra/hugo-coder/blob/main/docs/configurations.md)

### TODO / Ideas

### General

- [ ] Add search using LLMs or Algolia
- [ ] Filters by tag

### Blogs

- [ ] Export everything from substack and embed
- [ ] Export everything from medium and embed

### Personal

- [ ] Link to strava (exercise)
- [ ] Link to alltrails (hiking)
- [ ] Link to Apple Health (heart rate)
- [ ] Link to autosleep (sleep)

#### Videos

- [ ] Get control of my videos and upload to a personal channel

## TV & Movies

- [ ] Show the number of words in my review
- [ ] Make it look prettier

### Inspiration

https://howisfelix.today/?

### Things I want to change:

#### About page:

- [ ] Rename it to the now page:
  - Shorter paragraphs
  - Make it easier to read
  - Link to bluskey, mastodon, etc...
  - References:
    - https://now.page/
    - https://sive.rs/nowff
- [ ] Add a subscribe button that'll mirror the RSS feed
  - Notify people of book review
  - Notify people of movie reviews
