from __future__ import annotations

import abc
import urllib.parse
from dataclasses import dataclass

from bs4 import BeautifulSoup

from src.utils.http import HttpClient


@dataclass
class DiscoveryResult:
    url: str
    source: str


class BaseDiscovery(abc.ABC):
    def __init__(self, http: HttpClient) -> None:
        self.http = http

    @abc.abstractmethod
    def search(self, keyword: str, per_keyword: int) -> list[DiscoveryResult]:
        raise NotImplementedError

    @staticmethod
    def _extract_links(html: str, selector: str, source: str) -> list[DiscoveryResult]:
        soup = BeautifulSoup(html, "lxml")
        results: list[DiscoveryResult] = []
        for link in soup.select(selector):
            href = link.get("href")
            if not href:
                continue
            results.append(DiscoveryResult(url=href, source=source))
        return results

    @staticmethod
    def _join(base: str, href: str) -> str:
        return urllib.parse.urljoin(base, href)
