import langid
import re

def safe_detect(text: str) -> str:
    """
    Robust language detection with fallback for English.
    """
    if not isinstance(text, str) or not text.strip():
        return "unknown"

    
    lang, _ = langid.classify(text)
    
    ascii_ratio = sum(c.isascii() for c in text) / max(1, len(text))
    if ascii_ratio > 0.9:
        return "en"

    return lang
