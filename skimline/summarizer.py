"""Summarization stub for skimline."""

import re


def summarize(text: str, length: str = "short") -> str:
    """Return the first three sentences of *text* as bullet points."""
    sentences = re.split(r"(?<=[.!?])\s+", text.strip())
    bullets = [f"- {s.rstrip('.!?')}" for s in sentences[:3] if s]
    return "\n".join(bullets)