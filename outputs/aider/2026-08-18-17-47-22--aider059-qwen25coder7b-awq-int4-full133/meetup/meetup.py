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
    
    # Calculate the date of the specified weekday based on the week descriptor
    if week == "first":
        target_date = first_occurrence
    elif week == "second":
        target_date = first_occurrence + timedelta(weeks=1)
    elif week == "third":
        target_date = first_occurrence + timedelta(weeks=2)
    elif week == "fourth":
        target_date = first_occurrence + timedelta(weeks=3)
    elif week == "fifth":
        # Find the fifth occurrence of the specified weekday in the month
        fifth_day = first_occurrence + timedelta(weeks=4)
        if fifth_day.month != month:
            raise MeetupDayException(f"No {day_of_week} in the fifth week of the month.")
        target_date = fifth_day
    elif week == "last":
        # Find the last occurrence of the specified weekday in the month
        last_day = datetime(year, month + 1, 1) - timedelta(days=1)
        last_occurrence = last_day - timedelta(days=(last_day.weekday() - weekdays.index(day_of_week)) % 7)
        target_date = last_occurrence
    elif week == "teenth":
        # Find the teenth occurrence of the specified weekday in the month
        for day in range(13, 20):
            if datetime(year, month, day).weekday() == weekdays.index(day_of_week):
                target_date = datetime(year, month, day)
                break
        else:
            raise MeetupDayException(f"No {day_of_week} in the teenth range.")
    else:
        raise MeetupDayException(f"Invalid week descriptor: {week}")
    
    return target_date.date()
