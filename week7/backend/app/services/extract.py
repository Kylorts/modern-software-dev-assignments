import re

# Strips common leading bullet styles: -, *, •, >, or numbered (1. / 2)) plus trailing spaces
_BULLET_RE = re.compile(r'^(?:[-*•>]|\d+[.)]) *')

# TODO: or ACTION: prefix (case-insensitive)
_TODO_RE = re.compile(r'^(todo|action)\s*:', re.IGNORECASE)

# Due: YYYY-MM-DD anywhere in the line (case-insensitive)
_DUE_DATE_RE = re.compile(r'\bdue\s*:\s*\d{4}-\d{2}-\d{2}\b', re.IGNORECASE)

# The word URGENT anywhere in the line (case-insensitive, whole word)
_URGENT_RE = re.compile(r'\burgent\b', re.IGNORECASE)


def extract_action_items(text: str) -> list[str]:
    results: list[str] = []
    for raw_line in text.splitlines():
        # Remove surrounding whitespace from the raw line
        stripped = raw_line.strip()
        if not stripped:
            continue

        # Strip a leading bullet/numbering prefix and any spaces after it
        clean = _BULLET_RE.sub("", stripped).strip()
        if not clean:
            continue

        if (
            _TODO_RE.match(clean)
            or clean.endswith("!")
            or _DUE_DATE_RE.search(clean)
            or _URGENT_RE.search(clean)
        ):
            results.append(clean)

    return results
