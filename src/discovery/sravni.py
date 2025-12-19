from __future__ import annotations

import urllib.parse

from bs4 import BeautifulSoup

from src.discovery.base import BaseDiscovery, DiscoveryResult


class SravniDiscovery(BaseDiscovery):
    base_url = "https://www.sravni.ru"
    search_url = "https://www.sravni.ru/search/"

    def search(self, keyword: str, per_keyword: int) -> list[DiscoveryResult]:
        params = {"query": keyword}
        url = f"{self.search_url}?{urllib.parse.urlencode(params)}"
        html = self.http.get(url)
        soup = BeautifulSoup(html, "lxml")
        results: list[DiscoveryResult] = []
        for link in soup.select("a.search__result-title, a.search-result__link"):
            href = link.get("href")
            if not href:
                continue
            results.append(DiscoveryResult(url=self._join(self.base_url, href), source="sravni"))
            if len(results) >= per_keyword:
                break
        return results
