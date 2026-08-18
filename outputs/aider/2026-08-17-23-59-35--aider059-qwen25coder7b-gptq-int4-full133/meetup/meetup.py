from datetime import datetime, timedelta

# subclassing the built-in ValueError to create MeetupDayException
class MeetupDayException(ValueError):
    """Exception raised when the Meetup weekday and count do not result in a valid date.

    message: explanation of the error.

    """
    def __init__(self, message):
        self.message = message


def meetup(year, month, week, day_of_week):
    # List of days of the week starting from Monday
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    
    # Get the first day of the month
    first_day = datetime(year, month, 1)
    # Calculate the offset to get the first occurrence of the specified day of the week
    offset = (days.index(day_of_week) - first_day.weekday() + 7) % 7
    
    # Calculate the date of the first occurrence of the specified day of the week
    first_occurrence = first_day + timedelta(days=offset)
    
    # Dictionary mapping week descriptors to their corresponding calculations
    week_descriptors = {
        "first": first_occurrence,
        "second": first_occurrence + timedelta(weeks=1),
        "third": first_occurrence + timedelta(weeks=2),
        "fourth": first_occurrence + timedelta(weeks=3),
        "last": first_occurrence + timedelta(weeks=4),
        "teenth": first_occurrence.replace(day=13),
        "fifth": first_occurrence + timedelta(weeks=4) + timedelta(days=(7 - first_occurrence.weekday()))
    }
    
    # Get the date for the specified week descriptor
    try:
        date = week_descriptors[week]
    except KeyError:
        raise MeetupDayException(f"No such week descriptor: {week}")
    
    # Check if the calculated date is within the current month
    if date.month != month:
        raise MeetupDayException(f"There is no {week} {day_of_week} in {month}/{year}")
    
    return date
