import json
from pathlib import Path


def test_precision_tallies_are_marked_provisional():
    for path in [
        Path("docs/research/precision-2026-11-16.json"),
        Path("data/research/precision-2026-11-16.json"),
    ]:
        data = json.loads(path.read_text(encoding="utf-8"))
        assert data["provisional"] is True
        assert data["human_verified"] is False
        assert "AI" in data["coding"]
        assert data["limitations"]
        assert all(term.get("human_verified") is False for term in data["terms"])
        assert all("coding" in term for term in data["terms"])