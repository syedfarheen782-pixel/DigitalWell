"""Section 4: Charts and interpretation."""

from typing import List

from analysis import (
    app_wise_usage, category_wise_usage,
category_wise_usage,
    daily_screen_time,
    habit_trend,
    peak_usage_hour,
)
from models import UsageRecord


def limit_for_day(records: List[UsageRecord], day: str) -> int:
    """Find the screen-time limit saved for a date."""
    for record in records:
        if record.day == day:
            return record.daily_limit
    return 240


def show_report(records: List[UsageRecord]) -> None:
    """Print totals, text charts, and a short habit interpretation."""
    if not records:
        print("There is no usage data to show.")
        return

    daily_totals = daily_screen_time(records)
    print("\n--- Daily screen time ---")
    for day in sorted(daily_totals):
        minutes = daily_totals[day]
        limit = limit_for_day(records, day)
        status = "Over limit" if minutes > limit else "Within limit"
        bar = "#" * (minutes // 10)
        print(f"{day}: {minutes} minutes - {status} {bar}")

    total_minutes = sum(record.minutes for record in records)
    average = total_minutes / len(daily_totals)
    total_sessions = sum(record.sessions for record in records)
    total_pickups = sum(record.pickups for record in records)
    print(f"\nAverage daily screen time: {average:.1f} minutes")
    print(f"Sessions: {total_sessions} | Pickups: {total_pickups}")

    print("\n--- App-wise usage ---")
    for app_name, minutes in app_wise_usage(records).items():
        print(f"{app_name}: {minutes} minutes")

    print("\n--- Category chart ---")
    for category, minutes in category_wise_usage(records).items():
        bar = "#" * (minutes // 10)
        print(f"{category}: {minutes} minutes {bar}")

    hour, hour_minutes = peak_usage_hour(records)
    if hour is not None:
        print(f"\nPeak usage hour: {hour}:00 ({hour_minutes} minutes)")

    direction, change = habit_trend(records)
    print(f"Habit trend: screen time {direction} by {change} minutes.")

    over_limit_days = [
        day for day in daily_totals
        if daily_totals[day] > limit_for_day(records, day)
    ]
    print("Days over the limit:", over_limit_days)