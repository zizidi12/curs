from __future__ import annotations

import json
import re
from dataclasses import dataclass

from bs4 import BeautifulSoup

from src.parsing.cleaners import clean_text, truncate_sentences
from src.utils.dates import parse_date


@dataclass
class ExtractedContent:
    title: str
    subtitle_or_first_paragraph: str
    date: str | None
    jsonld_types: list[str]
    breadcrumbs: list[str]
    meta: dict[str, str]


def _extract_jsonld_types(soup: BeautifulSoup) -> list[str]:
    types: list[str] = []
    for script in soup.find_all("script", type="application/ld+json"):
        try:
            data = json.loads(script.string or "{}")
        except json.JSONDecodeError:
            continue
        entries = data if isinstance(data, list) else [data]
        for entry in entries:
            item_type = entry.get("@type")
            if not item_type:
                continue
            if isinstance(item_type, list):
                types.extend(str(t) for t in item_type)
            else:
                types.append(str(item_type))
    return list({t.lower() for t in types})


def _extract_breadcrumbs(soup: BeautifulSoup) -> list[str]:
    crumbs = []
    for selector in ["nav.breadcrumbs a", "ul.breadcrumbs a", "nav.breadcrumb a"]:
        for node in soup.select(selector):
            text = node.get_text(strip=True)
            if text:
                crumbs.append(text.lower())
    return crumbs


def _extract_meta(soup: BeautifulSoup) -> dict[str, str]:
    meta = {}
    for tag in soup.find_all("meta"):
        name = tag.get("name") or tag.get("property")
        content = tag.get("content")
        if name and content:
            meta[name.lower()] = content
    return meta


def _extract_title(soup: BeautifulSoup, meta: dict[str, str]) -> str:
    title = ""
    h1 = soup.find("h1")
    if h1:
        title = h1.get_text(strip=True)
    if not title:
        title = meta.get("og:title", "")
    return clean_text(title)


def _extract_lead(soup: BeautifulSoup, meta: dict[str, str]) -> str:
    for key in ("og:description", "description"):
        if key in meta and len(meta[key]) > 40:
            return clean_text(meta[key])
    for selector in [".lead", ".article__lead", ".post__lead", ".summary", ".intro"]:
        node = soup.select_one(selector)
        if node:
            text = node.get_text(" ", strip=True)
            if text:
                return clean_text(text)
    for node in soup.find_all("p"):
        text = node.get_text(" ", strip=True)
        text = clean_text(text)
        if len(text) >= 120:
            return text
    return ""


def _extract_date(soup: BeautifulSoup, meta: dict[str, str]) -> str | None:
    for key in ("article:published_time", "og:pubdate", "pubdate", "date"):
        if key in meta:
            parsed = parse_date(meta[key])
            if parsed:
                return parsed
    time_tag = soup.find("time")
    if time_tag:
        value = time_tag.get("datetime") or time_tag.get_text(strip=True)
        parsed = parse_date(value)
        if parsed:
            return parsed
    text = soup.get_text(" ", strip=True)
    match = re.search(r"\b(\d{1,2}[./]\d{1,2}[./]\d{2,4})\b", text)
    if match:
        return parse_date(match.group(1))
    return None


def extract_content(html: str) -> ExtractedContent:
    soup = BeautifulSoup(html, "lxml")
    meta = _extract_meta(soup)
    title = _extract_title(soup, meta)
    lead = _extract_lead(soup, meta)
    lead = truncate_sentences(lead)
    date = _extract_date(soup, meta)
    jsonld_types = _extract_jsonld_types(soup)
    breadcrumbs = _extract_breadcrumbs(soup)
    return ExtractedContent(
        title=title,
        subtitle_or_first_paragraph=lead,
        date=date,
        jsonld_types=jsonld_types,
        breadcrumbs=breadcrumbs,
        meta=meta,
    )
