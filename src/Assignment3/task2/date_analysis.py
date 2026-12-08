"""Performs date analysis operations."""

from datetime import date


def date_analysis(dates: list) -> dict:
    """Performs date analysis and finds the earliest, latest and unique dates.

    Args:
        dates (list): The list of dates.

    Returns:
        dict: The processed date output.
    """
    convereted_date = []
    for date_string in dates:
        day, month, year = map(int, date_string.split("-"))
        date_object = date(year, month, day)
        convereted_date.append(date_object)

    unique_dates = set(convereted_date)

    sorted_dates = sorted(unique_dates)

    if sorted_dates:
        earliest_date = sorted_dates[0]
        latest_date = sorted_dates[-1]

    else:
        earliest_date = latest_date = None

    return {
        "earliest_date": str(earliest_date),
        "latest_date": str(latest_date),
        "unique_date": sorted_dates,
    }


if __name__ == "__main__":
    dates = [
        "12-12-2025",
        "31-12-2023",
        "01-01-2002",
        "12-03-2022",
        "12-12-2025",
    ]

    print(date_analysis(dates))
