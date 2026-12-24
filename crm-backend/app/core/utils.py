from datetime import datetime, timezone
from zoneinfo import ZoneInfo

IST = ZoneInfo("Asia/Kolkata")


def now_ist() -> datetime:
    """Return the current timezone-aware time in India Standard Time."""
    return datetime.now(IST)


def ensure_ist(dt: datetime | None) -> datetime | None:
    """Make a datetime timezone-aware (IST). Some drivers return naive datetimes."""
    if dt is None:
        return None
    return dt.replace(tzinfo=IST) if dt.tzinfo is None else dt
