#!/usr/bin/env python3
"""Syncs the latest Hashnode RSS articles into README.md between marker tags."""

from __future__ import annotations

import email.utils
import pathlib
import re
import urllib.request
import xml.etree.ElementTree as ET

RSS_URL = "https://azure-nvidia-ai.hashnode.dev/rss.xml"
README_PATH = pathlib.Path(__file__).resolve().parent.parent / "README.md"
START_MARKER = "<!-- HASHNODE-POSTS:START -->"
END_MARKER = "<!-- HASHNODE-POSTS:END -->"
MAX_POSTS = 5


def fetch_latest_posts() -> list[str]:
    req = urllib.request.Request(RSS_URL, headers={"User-Agent": "ReiJr-Profile-Sync/1.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        xml_bytes = resp.read()

    root = ET.fromstring(xml_bytes)
    lines: list[str] = []
    for item in root.findall(".//item")[:MAX_POSTS]:
        title = (item.findtext("title") or "").strip()
        link = (item.findtext("link") or "").strip()
        pub_raw = (item.findtext("pubDate") or "").strip()
        date_str = ""
        if pub_raw:
            try:
                dt = email.utils.parsedate_to_datetime(pub_raw)
                date_str = f" ({dt.strftime('%Y-%m-%d')})"
            except Exception:
                date_str = ""
        if title and link:
            lines.append(f"- [{title}]({link}){date_str}")
    return lines


def main() -> None:
    posts = fetch_latest_posts()
    if not posts:
        raise RuntimeError("No posts retrieved from Hashnode RSS feed")

    readme = README_PATH.read_text(encoding="utf-8")
    pattern = re.compile(
        rf"({re.escape(START_MARKER)})(.*?)({re.escape(END_MARKER)})",
        flags=re.DOTALL,
    )
    if not pattern.search(readme):
        raise RuntimeError("Markers not found in README.md")

    replacement = f"{START_MARKER}\n" + "\n".join(posts) + f"\n{END_MARKER}"
    updated = pattern.sub(replacement, readme, count=1)

    if updated != readme:
        README_PATH.write_text(updated, encoding="utf-8")
        print(f"Updated README.md with {len(posts)} posts.")
    else:
        print("README.md is already up to date.")


if __name__ == "__main__":
    main()
