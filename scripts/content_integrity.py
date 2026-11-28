#!/usr/bin/env python3
"""Validate editorial metadata and local image references in date-based posts."""
from __future__ import annotations

import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
POSTS = ROOT / "content"


def frontmatter(path: Path) -> tuple[dict, str]:
    source = path.read_text(encoding="utf-8")
    match = re.match(r"\A(\+\+\+|---)\s*\n(.*?)\n\1\s*\n(.*)\Z", source, re.S)
    if not match:
        raise ValueError(f"{path.relative_to(ROOT)}: front matter ausente ou inválido")
    delimiter, raw, body = match.groups()
    if delimiter == "+++":
        return tomllib.loads(raw), body

    # The repository has both TOML and YAML front matter. Parse the simple
    # scalar and inline-list fields used by its date-bundle articles.
    metadata: dict = {}
    for line in raw.splitlines():
        item = re.match(r"^([A-Za-z][A-Za-z0-9_-]*):\s*(.*?)\s*$", line)
        if not item:
            continue
        key, value = item.groups()
        if value.startswith("[") and value.endswith("]"):
            metadata[key] = re.findall(r"""["']([^"']*)["']""", value)
        elif value.lower() in ("true", "false"):
            metadata[key] = value.lower() == "true"
        else:
            metadata[key] = value.strip().strip('"').strip("'")
    return metadata, body


def image_targets(body: str):
    patterns = [
        r"!\[[^\]]*\]\(([^)\s]+)(?:\s+[^)]*)?\)",
        r"<img\b[^>]*?\bsrc=[\"']([^\"']+)[\"']",
    ]
    for pattern in patterns:
        yield from re.findall(pattern, body, re.I)


def resolve_image(source: Path, target: str) -> Path | None:
    target = target.split("#", 1)[0].split("?", 1)[0]
    if not target or target.startswith(("http://", "https://", "data:", "mailto:", "//")):
        return None
    if target.startswith("/"):
        return ROOT / "static" / target.lstrip("/")
    return source.parent / target


def main() -> int:
    failures: list[str] = []
    keys: dict[tuple[str, str], Path] = {}
    posts = sorted(POSTS.glob("[0-9][0-9][0-9][0-9]/[0-9][0-9]/[0-9][0-9]/*/index*.md"))

    for path in posts:
        try:
            meta, body = frontmatter(path)
        except (ValueError, tomllib.TOMLDecodeError) as error:
            failures.append(str(error))
            continue

        if meta.get("draft", False):
            continue
        if not meta.get("title"):
            failures.append(f"{path.relative_to(ROOT)}: título ausente")
        if not str(meta.get("description", "")).strip():
            failures.append(f"{path.relative_to(ROOT)}: description ausente")
        if not meta.get("date"):
            failures.append(f"{path.relative_to(ROOT)}: date ausente")
        if not meta.get("categories"):
            failures.append(f"{path.relative_to(ROOT)}: categoria ausente")
        if not meta.get("tags"):
            failures.append(f"{path.relative_to(ROOT)}: tags ausentes")

        key = meta.get("translationKey")
        lang = "en" if path.name.endswith(".en.md") else "pt"
        if key:
            identity = (lang, str(key))
            if identity in keys:
                failures.append(f"{path.relative_to(ROOT)}: translationKey duplicada ({key})")
            keys[identity] = path

        for target in image_targets(body):
            image = resolve_image(path, target)
            if image is not None and not image.is_file():
                failures.append(f"{path.relative_to(ROOT)}: imagem local não encontrada: {target}")

    if failures:
        print("\n".join(failures), file=sys.stderr)
        return 1
    print(f"Integridade editorial aprovada: {len(posts)} arquivos de artigo verificados.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
