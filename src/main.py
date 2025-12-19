from __future__ import annotations

import argparse
import logging
from collections import Counter
from pathlib import Path

import pandas as pd

from src.config import MIN_RELEVANCE_SCORE, SEED_KEYWORDS
from src.discovery.banki import BankiDiscovery
from src.discovery.habr import HabrDiscovery
from src.discovery.otzovik import OtzovikDiscovery
from src.discovery.reddit import RedditDiscovery
from src.discovery.sravni import SravniDiscovery
from src.discovery.tadviser import TadviserDiscovery
from src.discovery.vc import VCDiscovery
from src.filtering import should_skip_item
from src.parsing.extract import extract_content
from src.tagging.tagger import tag_text
from src.utils.dates import within_range
from src.utils.dedupe import dedupe_by_title, dedupe_by_url
from src.utils.http import HttpClient
from src.utils.playwright_fetch import fetch_with_playwright

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
logger = logging.getLogger(__name__)


DISCOVERY_MAP = {
    "banki": BankiDiscovery,
    "vc": VCDiscovery,
    "reddit": RedditDiscovery,
    "habr": HabrDiscovery,
    "sravni": SravniDiscovery,
    "otzovik": OtzovikDiscovery,
    "tadviser": TadviserDiscovery,
}


def run(args: argparse.Namespace) -> None:
    http = HttpClient(cache_dir=args.cache)
    discoveries = {key: cls(http) for key, cls in DISCOVERY_MAP.items()}
    all_candidates = []
    per_source_counts = Counter()

    for source, discovery in discoveries.items():
        for keyword in SEED_KEYWORDS:
            results = discovery.search(keyword, args.per_keyword)
            per_source_counts[source] += len(results)
            all_candidates.extend(results)
            if len([c for c in all_candidates if c.source == source]) >= args.max_results_per_source:
                break

    candidates = [{"url": c.url, "source": c.source} for c in all_candidates]
    candidates = dedupe_by_url(candidates)

    accepted = []
    rejection_reasons = Counter()

    for item in candidates:
        url = item["url"]
        source = item["source"]
        try:
            html = http.get(url)
            if not html or len(html) < 500:
                html = fetch_with_playwright(url, headless=args.headless)
        except Exception as exc:
            logger.warning("Failed to fetch %s: %s", url, exc)
            rejection_reasons["fetch_error"] += 1
            continue

        extracted = extract_content(html)
        decision = should_skip_item(
            url=url,
            title=extracted.title,
            lead=extracted.subtitle_or_first_paragraph,
            breadcrumbs=extracted.breadcrumbs,
            jsonld_types=extracted.jsonld_types,
        )
        if decision.skip:
            rejection_reasons[decision.reason or "skip"] += 1
            continue

        if not within_range(extracted.date, args.since, args.until):
            rejection_reasons["date_out_of_range"] += 1
            continue

        tags = tag_text(f"{extracted.title} {extracted.subtitle_or_first_paragraph}")
        accepted.append(
            {
                "title": extracted.title,
                "subtitle_or_first_paragraph": extracted.subtitle_or_first_paragraph,
                "lex_patterns": tags,
                "source": source,
                "url": url,
                "date": extracted.date or "",
            }
        )

    accepted = dedupe_by_title(accepted)

    if len(accepted) < 50:
        logger.info("Недостаточно строк: %s", len(accepted))
        logger.info("Кандидаты по источникам: %s", dict(per_source_counts))
        logger.info("Причины фильтрации: %s", dict(rejection_reasons))

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    df = pd.DataFrame(accepted)
    df.to_csv(output_path.with_suffix(".csv"), index=False)
    df.to_excel(output_path.with_suffix(".xlsx"), index=False)
    logger.info("Saved %s rows", len(df))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="MVNO B2B dataset scraper")
    parser.add_argument("--max-results-per-source", type=int, default=200)
    parser.add_argument("--per-keyword", type=int, default=30)
    parser.add_argument("--since", type=str, default=None)
    parser.add_argument("--until", type=str, default=None)
    parser.add_argument("--output", type=str, default="./output/mvno_b2b_ru.xlsx")
    parser.add_argument("--headless", action="store_true")
    parser.add_argument("--cache", type=str, default="./cache")
    args = parser.parse_args()
    run(args)
