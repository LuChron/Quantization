from datetime import datetime, timedelta

# subclassing the built-in ValueError to create MeetupDayException
class MeetupDayException(ValueError):
    """Exception raised when the Meetup weekday and count do not result in a valid date.

    message: explanation of the error.

    """
    def __init__(self, message):
        self.message = message


def meetup(year, month, week, day_of_week):
    # List of weekdays starting from Monday
    weekdays = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    
    # Get the first day of the month
    first_day = datetime(year, month, 1)
    
    # Calculate the offset to get the first occurrence of the specified weekday
    offset = (weekdays.index(day_of_week) - first_day.weekday() + 7) % 7
    
    # Calculate the date of the first occurrence of the specified weekday
    first_occurrence = first_day + timedelta(days=offset)
    
    # Calculate the date of the specified week's occurrence of the specified weekday
    if week == 'teenth':
        target_date = first_occurrence.replace(day=13)
    elif week == 'first':
        target_date = first_occurrence
    elif week == 'second':
        target_date = first_occurrence + timedelta(weeks=1)
    elif week == 'third':
        target_date = first_occurrence + timedelta(weeks=2)
    elif week == 'fourth':
        target_date = first_occurrence + timedelta(weeks=3)
    elif week == 'fifth':
        target_date = first_occurrence + timedelta(weeks=4)
        if target_date.month != month:
            raise MeetupDayException(f"There is no {week} {day_of_week} in {month}/{year}")
    elif week == 'last':
        # Find the last day of the month
        last_day = datetime(year, month + 1, 1) - timedelta(days=1)
        # Calculate the offset to get the last occurrence of the specified weekday
        last_offset = (weekdays.index(day_of_week) - last_day.weekday() + 7) % 7
        target_date = last_day - timedelta(days=last_offset)
    else:
        raise ValueError("Invalid week descriptor")
    
    return target_date
