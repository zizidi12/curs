from __future__ import annotations

import urllib.parse

from bs4 import BeautifulSoup

from src.discovery.base import BaseDiscovery, DiscoveryResult


class TadviserDiscovery(BaseDiscovery):
    base_url = "https://www.tadviser.ru"
    search_url = "https://www.tadviser.ru/index.php"

    def search(self, keyword: str, per_keyword: int) -> list[DiscoveryResult]:
        params = {"search": keyword}
        url = f"{self.search_url}?{urllib.parse.urlencode(params)}"
        html = self.http.get(url)
        soup = BeautifulSoup(html, "lxml")
        results: list[DiscoveryResult] = []
        for link in soup.select("div.searchresults a"):
            href = link.get("href")
            if not href:
                continue
            results.append(DiscoveryResult(url=self._join(self.base_url, href), source="tadviser"))
            if len(results) >= per_keyword:
                break
        return results
