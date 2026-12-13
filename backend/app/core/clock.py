from collections.abc import Callable
from datetime import UTC, datetime

# Injected wherever "now" matters, so tests can control time.
Clock = Callable[[], datetime]


def utc_now() -> datetime:
    return datetime.now(UTC)
