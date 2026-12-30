# AGENTS.md

Project-specific instructions for AI agents working on olshansky.info.

## Makefile First

**Always run `make help` before performing any operation manually.** The Makefile provides helpers for common tasks including content creation, tagging, resume generation, and more. Use these targets instead of running commands or creating files by hand.

## Resume Guidelines

- **Resume must never exceed 1 page** - When updating `cv/DanielOlshanskyResume.tex`, ensure the compiled PDF fits on a single page
- Run `make resume_generate` after changes to verify page count
- If content overflows, reduce descriptions or remove less relevant entries rather than shrinking fonts

## Media Files for Posts/Thoughts

### Location
- Posts: `static/images/posts/`
- Thoughts: `static/images/thoughts/`

### Naming Convention
- Format: `{YYYY-MM-DD}-{slug}-{description}.{ext}`
- Example: `2026-01-20-mad-scientists-quadrants.webp`
- The date prefix should match the date in the post or thought's filename

### Renaming Posts/Thoughts
Apply the publication-date workflow below in place to keep filenames, URLs,
and asset references stable. For an explicitly requested rename, update all of:
1. Filename: `content/tix/{date}-{slug}.md`
2. Frontmatter: `date:` field in the markdown
3. Media files: Rename in `static/images/{posts,thoughts}/`
4. References: Update image/video paths in the markdown content
5. Git: Unstage old filenames if they were previously staged

## Quotes and TIX Captures

- Use `make add_quote TEXT="..." AUTHOR="..." DATE=YYYY-MM-DD`; do not edit `content/quotes.md` directly.
- Use `make add_tix TEXT="..." TITLE="..." DATE=YYYY-MM-DD`; do not edit `content/ideas.md` directly.
- Pass dates explicitly in ISO format so cloud-runner timezones cannot change the intended date.
- Preserve quote text verbatim and never invent an attribution.
- Organize TIX voice/text captures in the `add-tix` skill; the Make target only performs deterministic insertion.
- Routine capture pull requests must change only their corresponding destination file.

## Today I X and reading excerpts

- For a supplied reading excerpt and source URL, use `make new_reading TITLE="..."` to create an individual entry under `content/tix/`, tagged `["TIX", "TIR", "TodayIRead"]`.
- Preserve the excerpt verbatim and link the source with its author(s). Set frontmatter `author` to the credited source author(s), not Daniel.
- Check for duplicate excerpt/source pairs first. Add commentary only when requested.
- The user's standing instruction is to create blog and TIX/reading content with `draft: false`, so it publishes when its PR is merged. Existing unrelated drafts are not part of a selected publishing batch.
- `/index.xml` includes all published content. `/tix/index.xml` includes all individual entries. Full action feeds such as `/tags/todayiblogged/index.xml` and `/tags/todayiread/index.xml` include only that action.
- Use `make new_blog`, `make new_quote`, `make new_excerpt` or `make new_tix ACTION=TIT` for new captures. Each target commits only its entry on an isolated branch and opens a separate draft PR. Never merge automatically.
- Store exactly three classification tags on each entry in `content/tix/`. Use `TIX`, the code and the full action from `data/tix.json`, in that order. For example, use `["TIX", "TIB", "TodayIBlogged"]` for blogs and `["TIX", "TIT", "TodayIThought"]` for thoughts. Ideas use TII and excerpts use TIR.
- Store tags without `#`. Render the two action badges with `#` and show all three tags in the article footer. Store subject terms separately as `topics`. Do not add a second classification field.
- When resuming an old draft, update its branch against main, then preview `make migrate_draft FILE="content/posts/example.md"`. Review the destination and add `APPLY=1` to migrate only the selected entry. Check links and media before committing.
- Running logs at `/ideas/` and `/quotes/` remain separate. Keep their metadata intact and use the log helpers above.

## Close out reviewed content

- For an explicitly requested proofreading and PR close-out batch, use
  [close-out-tix](.agents/skills/close-out-tix/SKILL.md). Verify the selected
  posts against the local tracker, proofread, validate, squash-merge, remove
  their exact local and remote branches, and finish on updated `main`.
- When Daniel asks to squash-merge a blog or TIX draft for publication, save
  the original start date as `started: "YYYY-MM-DD"` before setting
  `date` to the publication decision date in America/Los_Angeles. Preserve an
  existing `started` value or use the original draft date. Include the time
  and offset when known. TIX articles and listings box the publication date
  and show the italicized "Started" date after reading time and word count.
- Set `draft: false`, keep the existing filename, URL, and assets, and verify
  the article, listing, and feed in a normal production build. Follow this
  publication workflow unless Daniel explicitly requests an exception.
- Inspection and push-only requests do not authorize merging, publication,
  or cleanup. Leave unrelated drafts untouched.

## Python (uv)

- All Python in this repo runs through `uv`; never call `python3`, `pip`, or a `.venv/bin` binary directly.
- Run scripts with `uv run python scripts/<name>.py` and tools with `uv run <tool>` (for example `uv run pytest`).
- `make test` runs the capture tests; `make py_sync` rebuilds the environment from `uv.lock`.
- Commit `uv.lock`; CI installs with `uv sync --locked` so a stale lockfile fails the build instead of silently resolving.
- Capture scripts in `scripts/` are deliberately stdlib-only — add a dependency only if it is genuinely needed.
- Legacy one-offs in `migration_scripts/` need the optional group: `uv run --group migration python migration_scripts/<name>.py`.

## Book Notes Workflow (Snipd Exports)
- When consolidating Snipd exports in `book_notes/`, unzip nested `ExportBlock-...-Part-1.zip` files before parsing.
- Consolidate into a single markdown file (example: `book_notes/breaking-history-consolidated.md`).
- Include source transcript under each snip as blockquotes with quoted lines: `> "..."`; preserve blank lines as `> ""` to keep paragraph breaks.
- After consolidation, it is safe to delete the raw zip exports, `Private & Shared*` folders, and the `extracted/` staging directory.
