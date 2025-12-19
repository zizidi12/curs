from __future__ import annotations

import hashlib
import time
import urllib.parse
from pathlib import Path
from typing import Any

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


class HttpClient:
    def __init__(self, cache_dir: str, rate_limit: float = 1.0) -> None:
        self.cache_dir = Path(cache_dir)
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        self.rate_limit = rate_limit
        self.last_request: dict[str, float] = {}
        self.session = requests.Session()
        retries = Retry(total=3, backoff_factor=0.5, status_forcelist=[429, 500, 502, 503, 504])
        self.session.mount("http://", HTTPAdapter(max_retries=retries))
        self.session.mount("https://", HTTPAdapter(max_retries=retries))

    def _cache_path(self, url: str) -> Path:
        digest = hashlib.sha256(url.encode("utf-8")).hexdigest()
        return self.cache_dir / f"{digest}.html"

    def _rate_limit(self, url: str) -> None:
        domain = urllib.parse.urlparse(url).netloc
        last = self.last_request.get(domain)
        if last is not None:
            elapsed = time.time() - last
            if elapsed < self.rate_limit:
                time.sleep(self.rate_limit - elapsed)
        self.last_request[domain] = time.time()

    def get(self, url: str, headers: dict[str, str] | None = None) -> str:
        cache_path = self._cache_path(url)
        if cache_path.exists():
            return cache_path.read_text(encoding="utf-8", errors="ignore")
        self._rate_limit(url)
        response = self.session.get(url, headers=headers, timeout=20)
        response.raise_for_status()
        response.encoding = response.apparent_encoding or "utf-8"
        content = response.text
        cache_path.write_text(content, encoding="utf-8")
        return content

    def head(self, url: str, headers: dict[str, str] | None = None) -> dict[str, Any]:
        self._rate_limit(url)
        response = self.session.head(url, headers=headers, timeout=20, allow_redirects=True)
        response.raise_for_status()
        return {"url": response.url, "headers": dict(response.headers)}
