"""Reading and writing durations such as "1h30m" or "45s"."""

import re

SECONDS_IN = {"h": 3600, "m": 60, "s": 1}
PART = re.compile(r"(\d+)([hms])")


def parse_duration(text: str) -> int:
    """The number of seconds in a duration such as "1h30m", "90s" or "2h"."""
    text = text.strip().lower()
    if not text or PART.sub("", text):
        raise ValueError(f"not a duration: {text!r}")
    return sum(int(number) * SECONDS_IN[unit] for number, unit in PART.findall(text))


def format_duration(seconds: int) -> str:
    """Seconds written as "1h 30m 5s", leaving out the parts that are zero."""
    hours, rest = divmod(seconds, 3600)
    minutes, seconds = divmod(rest, 60)
    parts = [
        f"{value}{unit}"
        for value, unit in ((hours, "h"), (minutes, "m"), (seconds, "s"))
        if value
    ]
    return " ".join(parts) or "0s"
