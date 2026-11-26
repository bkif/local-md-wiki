"""Tests for Local MD Wiki."""

from fastapi.testclient import TestClient
from app.wiki_index import WikiIndex
import app.main as main_mod


def test_wiki_backlinks_and_search(tmp_path) -> None:
    (tmp_path / "home.md").write_text("See [[notes]] for details.", encoding="utf-8")
    (tmp_path / "notes.md").write_text("Architecture notes.", encoding="utf-8")
    main_mod.wiki = WikiIndex(str(tmp_path))

    client = TestClient(main_mod.app)
    assert client.get("/pages").json()["pages"] == ["home", "notes"]
    notes = client.get("/pages/notes").json()
    assert notes["backlinks"] == ["home"]
    assert client.get("/search?q=Architecture").json()["matches"] == ["notes"]
