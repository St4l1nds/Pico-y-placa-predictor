from datetime import time


class RestrictedTimeRange:
    """Represents a time range where driving is restricted."""

    def __init__(self, start: time, end: time) -> None:
        self.start = start
        self.end = end

    def contains(self, target_time: time) -> bool:
        """Return True when the given time is inside the range."""

        return self.start <= target_time <= self.end