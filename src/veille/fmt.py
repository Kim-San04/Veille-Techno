"""Human-facing formats. Data files keep ISO 8601 (machine readable); everything a person reads uses DD/MM/YYYY."""
import re
from datetime import datetime, timezone

WATCH_START = datetime(2026, 10, 19, tzinfo=timezone.utc)   # start of the active watch period
RECENT_DAYS = 90


def d(iso: str | None, unknown: str = "date n/a") -> str:
    """'2026-10-15T00:00:00+00:00' -> '15/10/2026'."""
    if not iso:
        return unknown
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})", iso)
    return f"{m.group(3)}/{m.group(2)}/{m.group(1)}" if m else unknown


def recency(iso: str | None) -> str:
    """Watch period (since the start of the active watch), recent (last 90 days), reference (older), or undated."""
    if not iso:
        return "undated"
    try:
        t = datetime.fromisoformat(iso.replace("Z", "+00:00"))
        if t.tzinfo is None:
            t = t.replace(tzinfo=timezone.utc)
    except Exception:
        return "undated"
    if t >= WATCH_START:
        return "watch period"
    return "recent (last 90 days)" if (datetime.now(timezone.utc) - t).days <= RECENT_DAYS else "reference (older)"


def iso_to_fr_in_text(text: str) -> str:
    """Convert ISO dates found in prose to DD/MM/YYYY, leaving verbatim quote lines (starting with '  >') untouched."""
    out = []
    for line in text.split("\n"):
        out.append(line if line.lstrip().startswith(">") else re.sub(r"\b(\d{4})-(\d{2})-(\d{2})\b", r"\3/\2/\1", line))
    return "\n".join(out)
