from datetime import datetime, timedelta

# subclassing the built-in ValueError to create MeetupDayException
class MeetupDayException(ValueError):
    """Exception raised when the Meetup weekday and count do not result in a valid date.

    message: explanation of the error.

    """
    def __init__(self, message):
        self.message = message


def meetup(year, month, week, day_of_week):
    # List of weekday names
    weekdays = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    
    # Get the first day of the month
    first_day = datetime(year, month, 1)
    # Calculate the offset to get the first occurrence of the specified weekday
    offset = (weekdays.index(day_of_week) - first_day.weekday() + 7) % 7
    
    # Calculate the date of the first occurrence of the specified weekday
    first_occurrence = first_day + timedelta(days=offset)
    
    # Calculate the date of the specified week's occurrence of the specified weekday
    if week == 'teenth':
        # Find the first teenth day of the month
        first_teenth = datetime(year, month, 13)
        # Calculate the offset to get the first occurrence of the specified weekday after the first teenth day
        offset = (weekdays.index(day_of_week) - first_teenth.weekday() + 7) % 7
        # Calculate the date of the first occurrence of the specified weekday after the first teenth day
        first_occurrence_after_teenth = first_teenth + timedelta(days=offset)
        # Return the date of the specified week's occurrence of the specified weekday
        return first_occurrence_after_teenth
    elif week == 'last':
        # Find the last day of the month
        last_day = datetime(year, month, 1) + timedelta(days=31)
        last_day = last_day.replace(day=1) - timedelta(days=1)
        # Calculate the offset to get the last occurrence of the specified weekday before the last day of the month
        offset = (weekdays.index(day_of_week) - last_day.weekday() + 7) % 7
        # Calculate the date of the last occurrence of the specified weekday before the last day of the month
        last_occurrence = last_day - timedelta(days=offset)
        # Return the date of the specified week's occurrence of the specified weekday
        return last_occurrence
    elif week == 'first':
        return first_occurrence
    elif week == 'second':
        return first_occurrence + timedelta(weeks=1)
    elif week == 'third':
        return first_occurrence + timedelta(weeks=2)
    elif week == 'fourth':
        return first_occurrence + timedelta(weeks=3)
    else:
        raise MeetupDayException(f"Invalid week descriptor: {week}")
