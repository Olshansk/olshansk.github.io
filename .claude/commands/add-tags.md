---
description: Update TIX topics or tag other content
---

Read the `.file` file to get the path of the target content file, then read that content file and analyze it.

## TIX entries

For `content/tix/`, preserve the three classification tags in order.
Use `TIX`, the action code and its full name from `data/tix.json`, e.g. `tags: ["TIX", "TIB", "TodayIBlogged"]`.
Store values without `#`.
Add relevant subject labels to `topics`, keeping existing topics and avoiding duplicates.
Preserve the body and other frontmatter.

Leave the running logs in `content/ideas.md` and `content/quotes.md` untouched.
The remaining rules apply to other content.

## Rules

- Use title case for tags (e.g., "Machine Learning" not "machine-learning")
- Keep tags concise (1-3 words each) and relevant
- Aim for 3-7 content tags
- Only update the `tags` field — do not modify any other content or frontmatter
- Apply the edit directly to the file using the Edit tool

## Type tag (always include exactly one)

In addition to content tags, the first tag MUST classify the piece by length:

- `"Thought"` — short-form: under ~200 words of body content (excluding frontmatter), or essentially a link + one-liner.
- `"Post"` — long-form: ~200 words or more of body content, multi-section, or has any `##` headings.

Edge cases:

- If a file has multiple `##` headings, classify as `"Post"` even if total words are low.
- If unsure between the two, prefer `"Thought"` for link-drops and quick reactions; prefer `"Post"` for anything with a structured argument.

Put the type tag first, then content tags. Example: `tags: ["Post", "AI", "Education", "Cryptoeconomics"]`.
