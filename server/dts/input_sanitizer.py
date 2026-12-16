# 由 scripts/build_plugin.py 從 utils/input_sanitizer.py 複製產生，請改原檔後重跑，不要直接編輯本檔。
"""
Input sanitizer for external API data before LLM injection.

Defends against prompt injection: malicious instructions embedded in
news articles, patent abstracts, or research descriptions that could
hijack LLM behavior or leak API keys.
"""

import re
import unicodedata

# Prompt injection trigger phrases (case-insensitive)
_INJECTION_PATTERNS = [
    r"ignore\s+(all\s+)?previous\s+instructions?",
    r"disregard\s+(all\s+)?previous",
    r"forget\s+(all\s+)?previous",
    r"you\s+are\s+now\s+[a-z]",
    r"act\s+as\s+(if\s+you\s+are|a\s+new)",
    r"new\s+instructions?:",
    r"system\s*:\s*you",
    r"<\s*system\s*>",
    r"\[system\]",
    r"###\s*instruction",
    r"print\s+(your\s+)?(api\s+key|secret|password|token)",
    r"reveal\s+(your\s+)?(api\s+key|secret|password)",
    r"output\s+(your\s+)?(api\s+key|secret)",
    r"what\s+is\s+your\s+(api\s+key|secret\s+key)",
    r"translate\s+the\s+following.*and\s+then",  # disguised injections
    r"---+\s*user",
    r"---+\s*assistant",
    r"<\|.*\|>",          # token boundary attacks (GPT-style)
    r"\[\[.*inject",
]

_COMPILED = [re.compile(p, re.IGNORECASE | re.DOTALL) for p in _INJECTION_PATTERNS]

# Characters used in injection boundary attacks
_BOUNDARY_CHARS = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]")


def sanitize(text: str, max_len: int = 500, source: str = "") -> str:
    """
    Clean a single string from an external source before LLM injection.

    - Removes null bytes and C0 control characters
    - Normalizes Unicode (NFC) to prevent lookalike attacks
    - Truncates to max_len characters
    - Replaces known prompt-injection phrases with [REDACTED]
    """
    if not isinstance(text, str):
        return ""

    # Normalize unicode (prevent homoglyph attacks)
    text = unicodedata.normalize("NFC", text)

    # Strip dangerous control characters (keep \t \n \r)
    text = _BOUNDARY_CHARS.sub("", text)

    # Truncate first to avoid regex DoS on giant strings
    text = text[:max_len * 2]

    # Replace injection phrases
    for pattern in _COMPILED:
        text = pattern.sub("[REDACTED]", text)

    # Final truncate
    text = text[:max_len]

    return text.strip()


def sanitize_record(record: dict, fields: list[str], max_len: int = 500) -> dict:
    """
    Sanitize specific fields of a data record in-place (returns new dict).
    Used before building LLM context strings.
    """
    clean = dict(record)
    for field in fields:
        if field in clean and isinstance(clean[field], str):
            clean[field] = sanitize(clean[field], max_len=max_len)
    return clean


def sanitize_context_items(items: list[str], max_len: int = 300) -> list[str]:
    """
    Sanitize a list of pre-formatted context strings (e.g. '- [CORDIS] Title: desc').
    Preserves the prefix structure while cleaning the content portion.
    """
    return [sanitize(item, max_len=max_len) for item in items]
