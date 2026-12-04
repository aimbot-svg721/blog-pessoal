#!/usr/bin/env python3
"""Verify the generated public site and the bilingual mathematical fixture."""

import json
import re
import subprocess
import tomllib
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from tempfile import TemporaryDirectory


def verify_assets():
    config = tomllib.loads(Path("hugo.toml").read_text(encoding="utf-8"))
    assert config["markup"]["goldmark"]["renderer"]["unsafe"] is False, "Raw HTML must remain disabled in Markdown"

    light_figure = ET.parse("static/images/cono-sur-1.svg").getroot()
    dark_figure = ET.parse("static/images/cono-sur-1-dark.svg").getroot()
    svg_ns = "{http://www.w3.org/2000/svg}"
    paper = light_figure.find(f"{svg_ns}rect")
    light_image = next(light_figure.iter(f"{svg_ns}image"))
    dark_image = next(dark_figure.iter(f"{svg_ns}image"))
    assert paper is not None and paper.get("fill") == "#fcfcfa", "Light geometry figure must match the blog background"
    assert light_image.get("filter") == "url(#remove-white-background)", "Light figure must use the transparent-white filter"
    assert dark_image.get("filter") == "url(#remove-white-background)", "Dark figure must retain the transparent-white filter"
    print("Validated light and dark geometry SVGs.")

    class AssetIntegrityParser(HTMLParser):
        def __init__(self):
            super().__init__()
            self.assets = {}

        def handle_starttag(self, tag, attrs):
            attributes = dict(attrs)
            url = attributes.get("href") if tag == "link" else attributes.get("src") if tag == "script" else None
            if url and "katex@0.16.21" in url:
                self.assets[url.rsplit("/", 1)[-1]] = (
                    attributes.get("integrity"),
                    attributes.get("crossorigin"),
                )

    expected_integrity = {
        "katex.min.css": ("sha384-zh0CIslj+VczCZtlzBcjt5ppRcsAmDnRem7ESsYwWwg3m/OaJ2l4x7YBZl9Kxxib", "anonymous"),
        "katex.min.js": ("sha384-Rma6DA2IPUwhNxmrB/7S3Tno0YY7sFu9WSYMCuulLhIqYSGZ2gKCJWIqhBWqMQfh", "anonymous"),
        "auto-render.min.js": ("sha384-hCXGrW6PitJEwbkoStFjeJxv+fSOOQKOPbJxSfM6G5sWZjAyWhXiTIIAmQqnlLlh", "anonymous"),
    }

    articles = [
        Path("public/pt/meu-primeiro-artigo/index.html"),
        Path("public/en/my-first-article/index.html"),
        Path("public/pt/entendendo-a-suposta-prova-da-hipotese-de-riemann/index.html"),
    ]
    for path in articles:
        html = path.read_text(encoding="utf-8")
        parser = AssetIntegrityParser()
        parser.feed(html)
        for asset, expected in expected_integrity.items():
            assert parser.assets.get(asset) == expected, f"KaTeX SRI/crossorigin mismatch for {asset} in {path}"
        assert "code-copy" in html, f"Code-copy script missing from {path}"
        assert "min de leitura" not in html.lower(), f"Reading-time label remains in {path}"
        assert "min read" not in html.lower(), f"Reading-time label remains in {path}"
        print(f"Validated mathematical and editorial assets: {path}")


def verify_pages_and_search():
    required_paths = (
        "pt/busca/index.html",
        "en/search/index.html",
        "pt/meu-primeiro-artigo/index.html",
        "en/my-first-article/index.html",
        "pt/entendendo-a-suposta-prova-da-hipotese-de-riemann/index.html",
        "pt/tags/imo/index.html",
        "pt/tags/cone-sul/index.html",
        "en/tags/imo/index.html",
        "en/tags/cone-sul/index.html",
    )
    for path in required_paths:
        assert (Path("public") / path).is_file(), f"Missing generated page: {path}"

    removed_paths = (
        "pt/o-numero-que-passou-em-cem-testes/index.html",
        "en/the-number-that-passed-a-hundred-tests/index.html",
    )
    for path in removed_paths:
        assert not (Path("public") / path).exists(), f"Removed article generated again: {path}"

    expected_urls = {
        "public/pt/busca/index.html": (
            "/pt/meu-primeiro-artigo/",
            "/pt/entendendo-a-suposta-prova-da-hipotese-de-riemann/",
        ),
        "public/en/search/index.html": (
            "/en/my-first-article/",
        ),
    }

    for path, article_urls in expected_urls.items():
        html = Path(path).read_text(encoding="utf-8")
        match = re.search(
            r'<script[^>]*id=search-index[^>]*>(.*?)</script>',
            html,
            re.DOTALL,
        )
        assert match, f"Search index missing from {path}"
        entries = json.loads(match.group(1))
        assert entries, f"Search index is empty in {path}"
        for suffix in article_urls:
            assert any(entry.get("url", "").endswith(suffix) for entry in entries), f"Missing article URL {suffix} in {path}"
        assert all(entry.get("title") and entry.get("url") for entry in entries), f"Untitled or unlinked entry in {path}"
        assert all(isinstance(entry.get("topics"), list) for entry in entries), f"Topic links missing in {path}"
        assert any(any(topic["label"] == "IMO" for topic in entry["topics"]) for entry in entries), f"IMO tag missing in {path}"
        assert any(any(topic["label"] == "Cone-Sul" for topic in entry["topics"]) for entry in entries), f"Cone-Sul tag missing in {path}"
        print(f"Validated {path}: {len(entries)} indexed articles")


def verify_rss_and_metadata():
    expected = {
        "pt": [
            "O início do meu blog",
            "Entendendo a suposta prova da hipótese de Riemann",
        ],
        "en": [
            "The beginning of my blog",
        ],
    }

    for language, titles in expected.items():
        feed_path = Path(f"public/{language}/index.xml")
        assert feed_path.is_file(), f"Missing {language} RSS feed"
        feed_text = feed_path.read_text(encoding="utf-8")
        root = ET.fromstring(feed_text)
        feed_titles = [item.findtext("title") for item in root.findall("./channel/item")]
        for title in titles:
            assert title in feed_titles, f"Missing {title!r} from {language} RSS feed"
        print(f"Validated {language} RSS feed: {len(feed_titles)} items")

    article_paths = [
        Path("public/pt/meu-primeiro-artigo/index.html"),
        Path("public/en/my-first-article/index.html"),
        Path("public/pt/entendendo-a-suposta-prova-da-hipotese-de-riemann/index.html"),
    ]
    for path in article_paths:
        html = path.read_text(encoding="utf-8")
        assert 'application/ld+json' in html, f"Missing JSON-LD on {path}"
        assert re.search(r'<meta[^>]+name=[\"\']?description', html), f"Missing meta description on {path}"
        payload = html.split('application/ld+json', 1)[1].split('>', 1)[1].split('</script>', 1)[0]
        data = json.loads(payload)
        assert data.get("@type") == "BlogPosting", f"Wrong JSON-LD type on {path}"
        assert data.get("headline") and data.get("datePublished"), f"Incomplete article metadata on {path}"
        print(f"Validated structured article metadata: {path}")


def verify_math_fixture(fixture):
    common_fragments = (
        'class="math-env math-env--definition"',
        'class="math-env math-env--theorem"',
        'class="math-env math-env--lemma"',
        'class="math-env math-env--proposition"',
        'class="math-env math-env--corollary"',
        'class="math-env math-env--proof"',
        'id="simple-theorem"',
        'href="#simple-theorem"',
        'href="#ref-euclid"',
        'id="ref-euclid"',
    )
    for language, labels in (
        ("pt", ("Teorema 1", "Referências")),
        ("en", ("Theorem 1", "References")),
    ):
        path = fixture / language / "math-demo/index.html"
        assert path.is_file(), f"Mathematical fixture page missing: {path}"
        html = path.read_text(encoding="utf-8")
        for fragment in common_fragments + labels:
            assert fragment in html, f"Mathematical rendering fragment missing from {language}: {fragment}"
        print(f"Validated mathematical environments, cross-references, and bibliography ({language}).")


def verify_content_links(fixture):
    path = fixture / "pt/math-demo/index.html"
    html = path.read_text(encoding="utf-8")
    assert '<a href="#simple-theorem">Internal link</a>' in html
    assert '<a href="https://example.org/" target="_blank" rel="noopener noreferrer">external link</a>' in html
    assert '<a href="mailto:contact@example.org">email</a>' in html
    assert 'blocked link' in html and 'blocked link</a>' not in html
    assert '<span class="reference-title">Unlinked source</span>' in html
    assert 'alt="Unlinked figure"' in html
    assert 'data:text/plain' not in html and '%invalid.example' not in html
    assert not re.search(r'<figure class="article-figure">\s*<a\b', html)
    print("Validated safe links in Markdown, figures, and bibliography.")


def main():
    verify_assets()
    verify_pages_and_search()
    verify_rss_and_metadata()

    with TemporaryDirectory(prefix="guionmaths-fixture-") as directory:
        fixture = Path(directory)
        subprocess.run(
            [
                "hugo", "--contentDir", "tests/fixtures/math-content",
                "--destination", str(fixture), "--buildDrafts",
            ],
            check=True,
        )
        verify_math_fixture(fixture)
        verify_content_links(fixture)


if __name__ == "__main__":
    main()
