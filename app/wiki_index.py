"""Markdown wiki indexer and backlink graph."""

from __future__ import annotations

from pathlib import Path
import re
from typing import Dict, List


class WikiIndex:
    def __init__(self, root_dir: str) -> None:
        self.root = Path(root_dir)
        self.pages: Dict[str, str] = {}
        self.backlinks: Dict[str, List[str]] = {}
        if self.root.is_dir():
            self.scan()

    def scan(self) -> None:
        self.pages.clear()
        self.backlinks.clear()
        for md in self.root.glob("*.md"):
            self.pages[md.stem] = md.read_text(encoding="utf-8")
        for name, content in self.pages.items():
            for target in re.findall(r"\[\[([^\]]+)\]\]", content):
                self.backlinks.setdefault(target, []).append(name)

    def search(self, query: str) -> List[str]:
        q = query.lower()
        return [name for name, text in self.pages.items() if q in text.lower() or q in name.lower()]
