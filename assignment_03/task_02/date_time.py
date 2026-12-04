"""."""


def sort_year(year: list[int], month: list[int], day: list[int]) -> None:
    """Gets the date, month and year array and sorts wrt. year.

    This function sorts the year, month and date arrays based with year array
    as factor

    Args:
        year (list[int]): array containing years from user input
        month (list[int]): array containing month from user input
        day (list[int]): array containing day from user input

    Returns:
        None
    """
    for i in range(len(year)):
        for j in range(i, len(year)):
            if (year[i] > year[j]):
                year[i], year[j] = year[j], year[i]
                month[i], month[j] = month[j], month[i]
                day[i], day[j] = day[j], day[i]


def sort_month(year: list[int], month: list[int], day: list[int]) -> None:
    """Gets the month and date array and sorts wrt. month.

    This function sorts the month and date arrays based with month array
    as factor

    Args:
        year (list[int]): array containing years from user input
        month (list[int]): array containing month from user input
        day (list[int]): array containing day from user input

    Returns:
        None
    """
    for i in range(len(month)):
        for j in range(i, len(month)):
            if (month[i] > month[j] and year[i] == year[j]):
                month[i], month[j] = month[j], month[i]
                day[i], day[j] = day[j], day[i]


def sort_day(month: list[int], day: list[int]) -> None:
    """Gets the date array and sorts wrt. date.

    This function sorts the date array based with date array
    as factor

    Args:
        month (list[int]): array containing month from user input
        day (list[int]): array containing day from user input

    Returns:
        None
    """
    for i in range(len(day)):
        for j in range(i, len(day)):
            if (day[i] > day[j] and month[i] == month[j]):
                day[i], day[j] = day[j], day[i]


def date_analytics(dates_str: str) -> dict:
    """Gets a string containing multiple dates and sorts, formats it.

    This function obtains a string containing multiple dates in the format
    YYYY-MM-DD and processes them to sort the dates

    Args:
        dates_str (str): The string containing multiple dates
    Returns:
        dict: Containing keys: Earliest, Latest, Sorted array of dates

    """
    date_arr = dates_str.split()
    year = []
    month = []
    day = []
    for i in date_arr:
        curr_date = i.split("-")
        year.append(int(curr_date[0]))
        month.append(int(curr_date[1]))
        day.append(int(curr_date[2]))
    sort_year(year, month, day)
    sort_month(year, month, day)
    sort_day(month, day)
    n = len(year) - 1
    sorted_array = [(year[i], "-",
                    month[i], "-", day[i]) for i in range(len(year))]
    earliest = (year[0], "-", month[0], "-", day[0])
    latest = year[n], "-", month[n], "-", day[n]
    return {"Earliest": earliest, "Latest": latest, "Sorted Array":
            sorted_array}


date_analytics(input("Enter the dates in the format YYYY-MM-DD: "))
