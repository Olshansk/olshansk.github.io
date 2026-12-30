"""Preview or migrate one outstanding draft into the unified TIX archive."""

import argparse
import ast
import difflib
import json
import re
from pathlib import Path

from tix_tags import ACTIONS, tags_for

TAGS = re.compile(r"^tags[ ]*[:=]\s*(\[.*?\])[ \t]*$", re.MULTILINE | re.DOTALL)


def convert(text: str, section: str) -> str:
    """Change only the classification fields of a draft.

    How:
    1. Isolate the YAML or TOML header and read its quoted array of tags.
    2. Preserve original topics and resolve the action against the registry.
    3. Replace classification fields while keeping dates, attribution and body intact.
    """
    delimiter, _, rest = text.partition("\n")
    header, boundary, body = rest.partition(f"\n{delimiter}\n")
    if delimiter not in ("---", "+++") or not boundary:
        raise ValueError("Expected YAML or TOML front matter")
    field = TAGS.search(header)
    if not field or re.search(r"^topics\s*[:=]", header, re.M):
        raise ValueError("Expected a quoted tags array and no existing topics")
    tags = ast.literal_eval(field[1])
    if not isinstance(tags, list) or not all(isinstance(tag, str) for tag in tags):
        raise ValueError("Expected a list of tag strings")
    if section == "posts":
        labels = {tag.lower() for tag in tags}
        if not labels.intersection({"blog", "thought"}):
            raise ValueError("Expected blog or thought in tags")
        code = "TIT" if "thought" in labels else "TIB"
        topics = [tag for tag in tags if tag.lower() not in {"blog", "thought"}]
    else:
        codes = [key for key, name in ACTIONS.items() if tags == ["TIX", name]]
        if len(codes) != 1:
            raise ValueError("Expected TIX and one registered TodayI… action")
        code = codes[0]
        topics = []

    separator = ": " if delimiter == "---" else " = "
    fields = "tags" + separator + json.dumps(tags_for(code))
    if topics:
        fields += "\ntopics" + separator + json.dumps(topics, ensure_ascii=False)
    header = header[:field.start()] + fields + header[field.end():]
    header = re.sub(r'(?m)^aliases\s*[:=][ \t]*\[.*?\][ \t]*(?:\n|$)', "", header)
    if re.search(r"^aliases\s*[:=]", header, re.M):
        raise ValueError("Review multiline aliases before migrating")
    return delimiter + "\n" + header.removesuffix("\n") + boundary + body


def migrate(path: Path, apply: bool) -> Path:
    """Preview the destination or write it safely.

    How:
    1. Require a single Markdown file in a writing section.
    2. Validate the conversion and check for filename collisions even in preview mode.
    3. Create the new file before deleting the original, or replace a TIX header in place.
    """
    if path.is_symlink() or path.suffix != ".md" or path.name == "_index.md":
        raise ValueError("Select a single Markdown draft")
    source = path.resolve()
    section = source.parent.name
    if section not in ("posts", "tix") or source.parent.parent != Path("content").resolve():
        raise ValueError("Expected a file under content/posts or content/tix")
    target = source.parent.parent / "tix" / source.name
    original = source.read_text()
    result = convert(original, section)
    if source != target and target.exists():
        raise FileExistsError(target)
    if not apply:
        print("".join(difflib.unified_diff(
            original.splitlines(True), result.splitlines(True), str(source), str(target)
        )), end="")
    elif source == target:
        source.write_text(result)
    else:
        with target.open("x") as output:
            output.write(result)
        source.unlink()
    return target


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    try:
        destination = migrate(args.file, args.apply)
    except (OSError, SyntaxError, ValueError) as error:
        parser.error(str(error))
    print("Migrated to" if args.apply else "Would migrate to", destination)
