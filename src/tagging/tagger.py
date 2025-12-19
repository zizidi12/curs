from __future__ import annotations

import re

from src.tagging.patterns import get_tag_patterns


def tag_text(text: str) -> str:
    tags = []
    lower = text.lower()
    for tag, patterns in get_tag_patterns():
        for pattern in patterns:
            if re.search(pattern, lower, flags=re.IGNORECASE):
                if tag not in tags:
                    tags.append(tag)
                break
    return ", ".join(tags)
