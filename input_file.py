"""Section 2: Console input, validation, and CSV file handling."""

import csv
from datetime import datetime
from typing import List, Optional

from models import APP_CATEGORIES, UsageRecord

DATA_FILE = "screen_time_data.csv"
CSV_FIELDS = [
    "day", "app_name", "category", "minutes", "sessions",
    "pickups", "peak_hour", "daily_limit", "source",
]


def read_number(
    prompt: str,
    minimum: int = 0,
    maximum: Optional[int] = None,
) -> int:
    """Ask again until the user enters a whole number in range."""
    while True:
        try:
            number = int(input(prompt))
            if number < minimum:
                print(f"Enter a number that is at least {minimum}.")
            elif maximum is not None and number > maximum:
                print(f"Enter a number no greater than {maximum}.")
            else:
                return number
        except ValueError:
            print("Please enter a whole number, such as 45.")


def read_required_text(prompt: str) -> str:
    """Ask again until the user enters some text."""
    while True:
        answer = input(prompt).strip()
        if answer:
            return answer
        print("This value is required.")


def read_day() -> str:
    """Read a valid date in YYYY-MM-DD format."""
    while True:
        day = read_required_text("Date (YYYY-MM-DD): ")
        try:
            datetime.strptime(day, "%Y-%m-%d")
            return day
        except ValueError:
            print("Enter a valid date like 2026-12-01.")


def load_csv(filename: str) -> List[UsageRecord]:
    """Read records from the project CSV or another matching CSV."""
    records = []
    try:
        with open(filename, "r", newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)
            for row in reader:
                try:
                    record = UsageRecord(
                        row["day"],
                        row["app_name"],
                        row["category"],
                        int(row["minutes"]),
                        int(row["sessions"]),
                        int(row["pickups"]),
                        int(row["peak_hour"]),
                        int(row["daily_limit"]),
                        row.get("source", "external"),
                    )
                    valid_counts = (
                        record.minutes >= 0
                        and record.sessions >= 0
                        and record.pickups >= 0
                    )
                    valid_hour = 0 <= record.peak_hour <= 23
                    if valid_counts and valid_hour:
                        records.append(record)
                    else:
                        print("Skipped a row with a value outside the allowed range.")
                except (KeyError, TypeError, ValueError):
                    print("Skipped a row with missing or invalid data.")
    except FileNotFoundError:
        print(f"Could not find {filename}.")
    return records


def save_csv(records: List[UsageRecord], filename: str = DATA_FILE) -> None:
    """Save all records to a CSV file."""
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=CSV_FIELDS)
        writer.writeheader()
        for record in records:
            writer.writerow(record.to_dictionary())
    print(f"Saved data to {filename}.")


def add_daily_usage(records: List[UsageRecord]) -> None:
    """Ask for one day's usage and add one record per app."""
    day = read_day()
    daily_limit = read_number("Daily limit in minutes: ", 1, 1440)
    app_count = read_number("How many apps will you enter? ", 1, 30)

    for app_number in range(1, app_count + 1):
        print(f"\nApp {app_number}")
        app_name = read_required_text("App name: ")
        print("Categories:", ", ".join(APP_CATEGORIES))
        category = read_required_text("Category: ").title()
        while category not in APP_CATEGORIES:
            print("Choose one of the listed categories.")
            category = read_required_text("Category: ").title()

        minutes = read_number("Screen-time minutes: ", 0, 1440)
        sessions = read_number("Number of sessions: ", 0, 500)
        pickups = read_number("Number of pickups: ", 0, 1000)
        peak_hour = read_number("Peak usage hour (0 to 23): ", 0, 23)

        record = UsageRecord(
            day, app_name, category, minutes, sessions,
            pickups, peak_hour, daily_limit,
        )
        records.append(record)

    save_csv(records)