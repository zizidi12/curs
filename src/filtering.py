from __future__ import annotations

import re
from dataclasses import dataclass

from src.config import (
    MIN_LEAD_LENGTH,
    MIN_RELEVANCE_SCORE,
    NAVIGATION_PATTERNS,
    NEWS_BREADCRUMB_PATTERNS,
    NEWS_LEAD_CLICHES,
    NEWS_URL_PATTERNS,
    PAYMENT_PATTERNS,
    RELEVANCE_RULES,
    SIP_PATTERNS,
    VACANCY_PATTERNS,
)


@dataclass
class FilterDecision:
    skip: bool
    reason: str | None = None


def _matches_patterns(text: str, patterns: list[str]) -> bool:
    for pattern in patterns:
        if re.search(pattern, text, flags=re.IGNORECASE):
            return True
    return False


def is_news(url: str, breadcrumbs: list[str], jsonld_types: list[str], lead: str) -> bool:
    if _matches_patterns(url, NEWS_URL_PATTERNS):
        return True
    if any("newsarticle" in t for t in jsonld_types):
        return True
    for crumb in breadcrumbs:
        if _matches_patterns(crumb, NEWS_BREADCRUMB_PATTERNS):
            return True
    lead_hits = sum(1 for cliche in NEWS_LEAD_CLICHES if cliche in lead.lower())
    if lead_hits >= 2:
        return True
    return False


def relevance_score(title: str, lead: str) -> int:
    text = f"{title} {lead}".lower()
    score = 0
    for anchor in RELEVANCE_RULES["strong_anchors"]:
        if anchor in text:
            score += 3
    for anchor in RELEVANCE_RULES["b2b_anchors"]:
        if anchor in text:
            score += 2
    return score


def should_skip_item(
    url: str,
    title: str,
    lead: str,
    breadcrumbs: list[str],
    jsonld_types: list[str],
) -> FilterDecision:
    if _matches_patterns(url, NAVIGATION_PATTERNS):
        return FilterDecision(True, "disallowed_url_pattern")
    if _matches_patterns(title.lower(), PAYMENT_PATTERNS) or _matches_patterns(lead.lower(), PAYMENT_PATTERNS):
        return FilterDecision(True, "payment_topic")
    if _matches_patterns(title.lower(), VACANCY_PATTERNS):
        return FilterDecision(True, "vacancy_or_promo")
    if _matches_patterns(title + lead, SIP_PATTERNS) and not re.search(r"mvno|мвно|esim|sim", title + lead, re.IGNORECASE):
        return FilterDecision(True, "sip_ip_telephony_topic")
    if is_news(url, breadcrumbs, jsonld_types, lead):
        return FilterDecision(True, "news_or_press")
    if len(lead) < MIN_LEAD_LENGTH:
        return FilterDecision(True, "lead_too_short")
    score = relevance_score(title, lead)
    if score < MIN_RELEVANCE_SCORE:
        return FilterDecision(True, "low_score")
    return FilterDecision(False)
