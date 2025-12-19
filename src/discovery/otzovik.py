from __future__ import annotations

import urllib.parse

from bs4 import BeautifulSoup

from src.discovery.base import BaseDiscovery, DiscoveryResult


class OtzovikDiscovery(BaseDiscovery):
    base_url = "https://otzovik.com"
    search_url = "https://otzovik.com"

    def search(self, keyword: str, per_keyword: int) -> list[DiscoveryResult]:
        params = {"search_text": keyword}
        url = f"{self.search_url}/?{urllib.parse.urlencode(params)}"
        html = self.http.get(url)
        soup = BeautifulSoup(html, "lxml")
        results: list[DiscoveryResult] = []
        for link in soup.select("a.product-name"):
            href = link.get("href")
            if not href:
                continue
            results.append(DiscoveryResult(url=self._join(self.base_url, href), source="otzovik"))
            if len(results) >= per_keyword:
                break
        return results
