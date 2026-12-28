"""Section 1: Data model and Python foundations."""

from typing import Dict, List

APP_CATEGORIES = ("Study", "Social", "Entertainment", "Other")


class UsageRecord:
    """One app's usage on one day."""

    def __init__(
        self,
        day: str,
        app_name: str,
        category: str,
        minutes: int,
        sessions: int,
        pickups: int,
        peak_hour: int,
        daily_limit: int,
        source: str = "manual",
    ) -> None:
        self.day = day
        self.app_name = app_name
        self.category = category
        self.minutes = minutes
        self.sessions = sessions
        self.pickups = pickups
        self.peak_hour = peak_hour
        self.daily_limit = daily_limit
        self.source = source

    def to_dictionary(self) -> Dict[str, str]:
        """Prepare this record to be written to a CSV file."""
        return {
            "day": self.day,
            "app_name": self.app_name,
            "category": self.category,
            "minutes": str(self.minutes),
            "sessions": str(self.sessions),
            "pickups": str(self.pickups),
            "peak_hour": str(self.peak_hour),
            "daily_limit": str(self.daily_limit),
            "source": self.source,
        }


def make_sample_data() -> List[UsageRecord]:
    """Create a small sample dataset for the project."""
    return [
        UsageRecord("2026-12-01", "Study App", "Study", 90, 3, 8, 20, 240, "sample"),
        UsageRecord("2026-12-01", "Video App", "Entertainment", 60, 2, 5, 21, 240, "sample"),
        UsageRecord("2026-12-02", "Study App", "Study", 75, 3, 7, 18, 240, "sample"),
        UsageRecord("2026-12-02", "Chat App", "Social", 110, 8, 18, 20, 240, "sample"),
        UsageRecord("2026-12-03", "Video App", "Entertainment", 95, 3, 6, 22, 240, "sample"),
        UsageRecord("2026-12-03", "Study App", "Study", 100, 4, 9, 19, 240, "sample"),
        UsageRecord("2026-12-04", "Chat App", "Social", 120, 7, 14, 21, 240, "sample"),
        UsageRecord("2026-12-04", "Video App", "Entertainment", 80, 3, 5, 20, 240, "sample"),
    ]


def show_python_basics() -> None:
    """Demonstrate dynamic typing, mutability, and an immutable tuple."""
    value = 10
    print("Value:", value, "Type:", type(value).__name__)
    value = "ten"
    print("Same variable now has:", value, "Type:", type(value).__name__)

    example = UsageRecord("2026-12-01", "Study App", "Study", 20, 1, 2, 18, 240)
    example.minutes = 25
    print("A record can be changed. Minutes:", example.minutes)

    try:
        APP_CATEGORIES[0] = "Changed"
    except TypeError:
        print("The category tuple cannot be changed:", APP_CATEGORIES)