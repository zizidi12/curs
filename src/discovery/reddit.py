from __future__ import annotations

import urllib.parse

from bs4 import BeautifulSoup

from src.discovery.base import BaseDiscovery, DiscoveryResult


class RedditDiscovery(BaseDiscovery):
    base_url = "https://www.reddit.com"
    search_url = "https://www.reddit.com/search/"

    def search(self, keyword: str, per_keyword: int) -> list[DiscoveryResult]:
        query = f"{keyword} Russia MVNO"
        params = {"q": query}
        url = f"{self.search_url}?{urllib.parse.urlencode(params)}"
        html = self.http.get(url, headers={"User-Agent": "Mozilla/5.0"})
        soup = BeautifulSoup(html, "lxml")
        results: list[DiscoveryResult] = []
        for link in soup.select("a[data-click-id='body']"):
            href = link.get("href")
            if not href:
                continue
            results.append(DiscoveryResult(url=self._join(self.base_url, href), source="reddit"))
            if len(results) >= per_keyword:
                break
        return results
