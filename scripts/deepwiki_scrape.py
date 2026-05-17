#!/usr/bin/env python3

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable
from urllib.parse import urljoin, urlsplit
from urllib.request import Request, urlopen

from bs4 import BeautifulSoup
import html2text


USER_AGENT = (
    "Mozilla/5.0 (X11; Linux x86_64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/136.0 Safari/537.36"
)


@dataclass(frozen=True)
class PreviewRoot:
    org: str
    repo: str
    preview_id: str

    @property
    def base_path(self) -> str:
        return f"/{self.org}/{self.repo}/preview/{self.preview_id}"

    @property
    def base_url(self) -> str:
        return f"https://deepwiki.com{self.base_path}"


@dataclass(frozen=True)
class PageInfo:
    slug: str
    title: str
    page_id: str

    @property
    def depth(self) -> int:
        return self.page_id.count(".") if self.page_id else 0


def parse_preview_root(url: str) -> PreviewRoot:
    parts = [part for part in urlsplit(url).path.split("/") if part]
    if len(parts) < 4 or parts[2] != "preview":
        raise ValueError(f"Unsupported DeepWiki preview URL: {url}")
    return PreviewRoot(org=parts[0], repo=parts[1], preview_id=parts[3])


def fetch_html(url: str) -> str:
    req = Request(url, headers={"User-Agent": USER_AGENT})
    with urlopen(req, timeout=60) as resp:
        charset = resp.headers.get_content_charset() or "utf-8"
        return resp.read().decode(charset, errors="replace")


def extract_pages(index_html: str, root: PreviewRoot) -> list[PageInfo]:
    soup = BeautifulSoup(index_html, "lxml")
    preview_prefix = f"{root.base_path}/"
    seen: set[str] = set()
    pages: list[PageInfo] = []

    for anchor in soup.select("a[href]"):
        href = anchor.get("href", "")
        if not href.startswith(preview_prefix):
            continue

        slug = href[len(preview_prefix) :].strip("/")
        if not slug or slug in seen:
            continue

        title = normalize_space(anchor.get_text(" ", strip=True))
        if not title:
            continue

        seen.add(slug)
        pages.append(PageInfo(slug=slug, title=title, page_id=extract_page_id(slug)))

    if not pages:
        raise RuntimeError("No preview pages were discovered from the DeepWiki index page.")

    return pages


def extract_page_id(slug: str) -> str:
    match = re.match(r"^(\d+(?:\.\d+)*)", slug)
    return match.group(1) if match else ""


def normalize_space(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def build_filename_map(pages: Iterable[PageInfo]) -> dict[str, str]:
    pages = list(pages)
    if not pages:
        return {}

    mapping = {pages[0].slug: "Home.md"}
    for page in pages[1:]:
        mapping[page.slug] = f"{page.slug}.md"
    return mapping


def github_link_label(href: str) -> str:
    parts = urlsplit(href)
    path_name = parts.path
    blob_match = re.match(r"^/[^/]+/[^/]+/(?:blob|tree)/[^/]+/(.+)$", path_name)
    if blob_match:
        path_name = blob_match.group(1)
    else:
        path_name = path_name.rsplit("/", 1)[-1] or path_name
    fragment = parts.fragment
    return f"{path_name}#{fragment}" if fragment else path_name


def rewrite_href(href: str, root: PreviewRoot, filename_map: dict[str, str]) -> str | None:
    if not href or href == "#":
        return None

    if href.startswith("#"):
        return href

    parsed = urlsplit(href)
    if parsed.scheme and parsed.netloc and parsed.netloc != "deepwiki.com":
        return href

    for candidate in (href, parsed.path):
        if candidate == root.base_path or candidate == f"{root.base_path}/":
            return filename_map[next(iter(filename_map))]

        preview_prefix = f"{root.base_path}/"
        if candidate.startswith(preview_prefix):
            slug = candidate[len(preview_prefix) :].strip("/")
            if slug:
                return filename_map.get(slug, f"{slug}.md")

        repo_prefix = f"/{root.org}/{root.repo}/"
        if candidate.startswith(repo_prefix):
            slug = candidate[len(repo_prefix) :].strip("/")
            if slug:
                return filename_map.get(slug, f"{slug}.md")

    if href.startswith("/"):
        return urljoin("https://deepwiki.com", href)

    return href


def cleanup_main_content(soup: BeautifulSoup, root: PreviewRoot, filename_map: dict[str, str]) -> str:
    main = soup.select_one("div.prose-custom")
    if main is None:
        raise RuntimeError("Could not find the main wiki content block in the page HTML.")

    for tag in main.select("button, svg, template"):
        tag.decompose()

    for pre in main.find_all("pre"):
        if not pre.get_text(strip=True):
            note = soup.new_tag("p")
            emphasis = soup.new_tag("em")
            emphasis.string = "DeepWiki client-side-rendered block omitted in static export."
            note.append(emphasis)
            pre.replace_with(note)

    for anchor in main.find_all("a"):
        href = anchor.get("href", "")
        new_href = rewrite_href(href, root, filename_map)

        if "github.com/" in href:
            label = github_link_label(href)
            anchor.clear()
            anchor.append(label)

        if new_href is None:
            anchor.unwrap()
            continue

        anchor["href"] = new_href

    return str(main)


def html_to_markdown(html: str) -> str:
    converter = html2text.HTML2Text()
    converter.body_width = 0
    converter.ignore_images = True
    converter.protect_links = True
    converter.single_line_break = False
    converter.wrap_links = False
    converter.mark_code = False
    markdown = converter.handle(html)
    markdown = markdown.replace("\xa0", " ")
    markdown = re.sub(
        r"\(<([^>\n]+)>\)",
        lambda match: f"(<{match.group(1).replace('\\(', '(').replace('\\)', ')')}>)",
        markdown,
    )
    markdown = re.sub(r"(?<=[A-Za-z])\s*&\s*(?=[A-Za-z])", " & ", markdown)
    markdown = re.sub(r"\n{3,}", "\n\n", markdown)
    markdown = "\n".join(line.rstrip() for line in markdown.splitlines())
    return markdown.strip() + "\n"


def render_sidebar(pages: list[PageInfo], filename_map: dict[str, str]) -> str:
    lines = []
    for page in pages:
        indent = "  " * page.depth
        lines.append(f"{indent}* [{page.title}]({filename_map[page.slug]})")
    return "\n".join(lines).rstrip() + "\n"


def write_page(output_dir: Path, filename: str, content: str) -> None:
    path = output_dir / filename
    path.write_text(content, encoding="utf-8")


def scrape_preview(preview_url: str, output_dir: Path) -> list[tuple[str, str]]:
    root = parse_preview_root(preview_url)
    index_html = fetch_html(root.base_url)
    pages = extract_pages(index_html, root)
    filename_map = build_filename_map(pages)

    written: list[tuple[str, str]] = []
    for page in pages:
        page_url = f"{root.base_url}/{page.slug}"
        page_html = fetch_html(page_url)
        page_soup = BeautifulSoup(page_html, "lxml")
        cleaned_html = cleanup_main_content(page_soup, root, filename_map)
        markdown = html_to_markdown(cleaned_html)
        filename = filename_map[page.slug]
        write_page(output_dir, filename, markdown)
        written.append((page.slug, filename))

    write_page(output_dir, "_Sidebar.md", render_sidebar(pages, filename_map))
    return written


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(
        description="Scrape a DeepWiki preview tree into markdown wiki files."
    )
    parser.add_argument("preview_url", help="DeepWiki preview root URL")
    parser.add_argument(
        "-o",
        "--output-dir",
        default=".",
        help="Directory where markdown files will be written",
    )
    args = parser.parse_args(argv)

    output_dir = Path(args.output_dir).resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    try:
        written = scrape_preview(args.preview_url, output_dir)
    except Exception as exc:  # pragma: no cover - CLI error path
        print(f"error: {exc}", file=sys.stderr)
        return 1

    print(f"Wrote {len(written)} pages to {output_dir}")
    for slug, filename in written:
        print(f"{slug} -> {filename}")
    print("_Sidebar.md -> _Sidebar.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
