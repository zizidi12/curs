from src.utils.dedupe import dedupe_by_title


def test_dedupe_by_title_similarity():
    items = [
        {"title": "MVNO для бизнеса: разбор"},
        {"title": "MVNO для бизнеса — разбор"},
        {"title": "Совсем другая тема"},
    ]
    result = dedupe_by_title(items, threshold=0.92)
    titles = [item["title"] for item in result]
    assert "MVNO для бизнеса: разбор" in titles
    assert "Совсем другая тема" in titles
    assert len(result) == 2
