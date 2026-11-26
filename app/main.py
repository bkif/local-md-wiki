"""FastAPI routes for Local MD Wiki."""

from __future__ import annotations

import os
from fastapi import FastAPI, HTTPException
from app.wiki_index import WikiIndex

wiki = WikiIndex(os.environ.get("WIKI_DIR", "."))
app = FastAPI(title="Local MD Wiki")


@app.get("/pages")
def list_pages():
    return {"pages": sorted(wiki.pages.keys())}


@app.get("/pages/{name}")
def get_page(name: str):
    if name not in wiki.pages:
        raise HTTPException(status_code=404, detail="Page not found")
    return {
        "name": name,
        "content": wiki.pages[name],
        "backlinks": wiki.backlinks.get(name, []),
    }


@app.get("/search")
def search_pages(q: str = ""):
    return {"matches": wiki.search(q)}
