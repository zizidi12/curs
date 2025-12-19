from __future__ import annotations

from rapidfuzz import fuzz


def dedupe_by_url(items: list[dict]) -> list[dict]:
    seen = set()
    results = []
    for item in items:
        url = item.get("url")
        if not url or url in seen:
            continue
        seen.add(url)
        results.append(item)
    return results


def dedupe_by_title(items: list[dict], threshold: float = 0.92) -> list[dict]:
    results: list[dict] = []
    for item in items:
        title = item.get("title", "")
        is_duplicate = False
        for existing in results:
            score = fuzz.ratio(title, existing.get("title", "")) / 100
            if score >= threshold:
                is_duplicate = True
                break
        if not is_duplicate:
            results.append(item)
    return results
