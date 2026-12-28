"""Section 3: Reusable calculations and sample checks."""

from typing import Dict, List, Optional, Tuple

from models import UsageRecord


def daily_screen_time(records: List[UsageRecord]) -> Dict[str, int]:
    """Return total screen minutes for each day."""
    days = {record.day for record in records}
    return {
        day: sum(record.minutes for record in records if record.day == day)
        for day in days
    }


def app_wise_usage(records: List[UsageRecord]) -> Dict[str, int]:
    """Return total screen minutes for each app."""
    totals = {}
    for record in records:
        totals[record.app_name] = totals.get(record.app_name, 0) + record.minutes
    return totals


def category_wise_usage(records: List[UsageRecord]) -> Dict[str, int]:
    """Return total screen minutes for each category."""
    totals = {}
    for record in records:
        totals[record.category] = totals.get(record.category, 0) + record.minutes
    return totals


def peak_usage_hour(records: List[UsageRecord]) -> Tuple[Optional[int], int]:
    """Return the busiest hour and its total number of minutes."""
    hour_totals = {}
    for record in records:
        hour = record.peak_hour
        hour_totals[hour] = hour_totals.get(hour, 0) + record.minutes

    if not hour_totals:
        return None, 0

    busiest_hour = max(hour_totals, key=hour_totals.get)
    return busiest_hour, hour_totals[busiest_hour]


def habit_trend(records: List[UsageRecord]) -> Tuple[str, int]:
    """Compare screen time on the first and last recorded days."""
    totals = daily_screen_time(records)
    days = sorted(totals)
    if len(days) < 2:
        return "not enough days to compare", 0

    change = totals[days[-1]] - totals[days[0]]
    if change > 0:
        return "increased", change
    if change < 0:
        return "decreased", abs(change)
    return "stayed the same", 0


def run_sample_checks() -> None:
    """Check five calculations with three different sample cases."""
    case_one = [
        UsageRecord("2026-12-01", "Reader", "Study", 50, 1, 2, 10, 240),
        UsageRecord("2026-12-01", "Video", "Entertainment", 30, 2, 3, 11, 240),
        UsageRecord("2026-12-02", "Reader", "Study", 100, 2, 4, 10, 240),
    ]
    case_two = [
        UsageRecord("2026-12-01", "Reader", "Study", 120, 2, 3, 15, 240),
        UsageRecord("2026-12-02", "Chat", "Social", 60, 4, 8, 16, 240),
    ]
    case_three = [
        UsageRecord("2026-12-01", "Reader", "Study", 45, 1, 2, 9, 240),
        UsageRecord("2026-12-02", "Video", "Entertainment", 45, 2, 3, 9, 240),
    ]

    cases = [
        ("Case 1", case_one, {"2026-12-01": 80, "2026-12-02": 100},
         {"Reader": 150, "Video": 30}, {"Study": 150, "Entertainment": 30},
         (10, 150), ("increased", 20)),
        ("Case 2", case_two, {"2026-12-01": 120, "2026-12-02": 60},
         {"Reader": 120, "Chat": 60}, {"Study": 120, "Social": 60},
         (15, 120), ("decreased", 60)),
        ("Case 3", case_three, {"2026-12-01": 45, "2026-12-02": 45},
         {"Reader": 45, "Video": 45}, {"Study": 45, "Entertainment": 45},
         (9, 90), ("stayed the same", 0)),
    ]

    for case in cases:
        name, records = case[0], case[1]
        print(f"\n{name}")
        print("Daily total:", daily_screen_time(records) == case[2])
        print("App totals:", app_wise_usage(records) == case[3])
        print("Category totals:", category_wise_usage(records) == case[4])
        print("Peak hour:", peak_usage_hour(records) == case[5])
        print("Habit trend:", habit_trend(records) == case[6])