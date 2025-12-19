from __future__ import annotations

import re


CTA_PATTERNS = [
    r"поделиться",
    r"подписаться",
    r"читать далее",
    r"оставить комментарий",
]


def clean_text(text: str) -> str:
    cleaned = re.sub(r"\s+", " ", text)
    for pattern in CTA_PATTERNS:
        cleaned = re.sub(pattern, "", cleaned, flags=re.IGNORECASE)
    return cleaned.strip()


def truncate_sentences(text: str, min_len: int = 300, max_len: int = 600) -> str:
    if len(text) <= max_len:
        return text
    sentences = re.split(r"(?<=[.!?])\s+", text)
    buffer = []
    total = 0
    for sentence in sentences:
        buffer.append(sentence)
        total += len(sentence) + 1
        if total >= min_len:
            break
    result = " ".join(buffer).strip()
    if len(result) > max_len:
        result = result[:max_len].rsplit(" ", 1)[0].strip()
    return result
