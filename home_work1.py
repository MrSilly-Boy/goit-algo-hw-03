from datetime import datetime


def get_days_from_today(date):
    """
    Calculate the number of days between today and a date string.

    Args:
        date (str): Date in the 'YYYY-MM-DD' format.

    Returns:
        int | None: Number of days between today and the given date.
        Returns None if the input date has an invalid format.
    """
    try:
        given_date = datetime.strptime(date, "%Y-%m-%d").date()
    except ValueError:
        return None

    today = datetime.today().date()
    return (today - given_date).days

print(get_days_from_today("2026-06-09"))