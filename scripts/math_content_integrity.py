#!/usr/bin/env python3
"""Check bibliography keys and internal mathematical cross-reference targets."""
from __future__ import annotations

import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
POSTS = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT / "content"
SHORTCODE = re.compile(r"\{\{[<%]\s*(/)?([a-zA-Z][\w-]*)(.*?)\s*[>%]\}\}")
ATTRIBUTE = re.compile(r'([a-zA-Z][\w-]*)="([^"]*)"')


def metadata_and_body(path: Path) -> tuple[dict, str]:
    source = path.read_text(encoding="utf-8")
    match = re.match(r"\A(\+\+\+|---)\s*\n(.*?)\n\1\s*\n(.*)\Z", source, re.S)
    if not match:
        raise ValueError(f"{path.relative_to(ROOT)}: invalid front matter")
    delimiter, raw, body = match.groups()
    if delimiter == "+++":
        return tomllib.loads(raw), body
    metadata: dict = {}
    for line in raw.splitlines():
        item = re.match(r"^([A-Za-z][A-Za-z0-9_-]*):\s*(.*?)\s*$", line)
        if item:
            key, value = item.groups()
            if value.startswith("[") and value.endswith("]"):
                metadata[key] = re.findall(r"""["']([^"']*)["']""", value)
            elif value.lower() in ("true", "false"):
                metadata[key] = value.lower() == "true"
            else:
                metadata[key] = value.strip().strip('"').strip("'")
    return metadata, body


def main() -> int:
    failures: list[str] = []
    checked = 0
    for path in sorted(POSTS.glob("[0-9][0-9][0-9][0-9]/[0-9][0-9]/[0-9][0-9]/*/index*.md")):
        try:
            metadata, body = metadata_and_body(path)
        except (ValueError, tomllib.TOMLDecodeError) as error:
            failures.append(str(error))
            continue
        if metadata.get("draft", False):
            continue
        checked += 1
        references = metadata.get("references", []) or []
        keys = [str(item.get("key", "")) for item in references if isinstance(item, dict)]
        if len(keys) != len(set(keys)):
            failures.append(f"{path.relative_to(ROOT)}: duplicate bibliography keys")
        if any(not key for key in keys):
            failures.append(f"{path.relative_to(ROOT)}: bibliography entry without key")
        if any(not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", key) for key in keys if key):
            failures.append(f"{path.relative_to(ROOT)}: bibliography keys must use lowercase letters, numbers, and hyphens")
        citation_keys = re.findall(r'\{\{<\s*cite\s+"([^"]+)"\s*>\}\}', body)
        for key in citation_keys:
            if key not in keys:
                failures.append(f"{path.relative_to(ROOT)}: citation key {key!r} has no matching reference")
        if (citation_keys or keys) and not re.search(r"\{\{<\s*bibliography\s*>\}\}", body):
            failures.append(f"{path.relative_to(ROOT)}: citations exist but bibliography shortcode is missing")

        environment_ids = set()
        for match in SHORTCODE.finditer(body):
            closing, name, raw_attrs = match.groups()
            if closing or name not in {"theorem", "lemma", "proposition", "definition", "corollary"}:
                continue
            attrs = dict(ATTRIBUTE.findall(raw_attrs))
            if attrs.get("id"):
                if attrs["id"] in environment_ids:
                    failures.append(f"{path.relative_to(ROOT)}: duplicate mathematical environment id {attrs['id']!r}")
                environment_ids.add(attrs["id"])
        for match in SHORTCODE.finditer(body):
            closing, name, raw_attrs = match.groups()
            if closing or name != "mathref":
                continue
            attrs = dict(ATTRIBUTE.findall(raw_attrs))
            target = attrs.get("id", "")
            if target not in environment_ids:
                failures.append(f"{path.relative_to(ROOT)}: mathref target {target!r} does not exist")

    if failures:
        print("\n".join(failures), file=sys.stderr)
        return 1
    print(f"Mathematical references approved: {checked} published article files checked.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
