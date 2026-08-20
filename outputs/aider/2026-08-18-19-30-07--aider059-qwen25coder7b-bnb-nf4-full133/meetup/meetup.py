from datetime import datetime, timedelta

# subclassing the built-in ValueError to create MeetupDayException
class MeetupDayException(ValueError):
    """Exception raised when the Meetup weekday and count do not result in a valid date.

    message: explanation of the error.

    """
    def __init__(self, message):
        self.message = message


def meetup(year, month, week, day_of_week):
    # Define the mapping of week descriptors to offsets
    week_descriptors = {
        'first': 0,
        'second': 1,
        'third': 2,
        'fourth': 3,
        'fifth': 4,
        'last': -1,
        'teenth': lambda d: 13 <= d.day <= 19
    }

    # Define the mapping of weekday names to integers
    weekdays = {
        'Monday': 0,
        'Tuesday': 1,
        'Wednesday': 2,
        'Thursday': 3,
        'Friday': 4,
        'Saturday': 5,
        'Sunday': 6
    }

    # Get the offset for the specified week descriptor
    if callable(week_descriptors[week]):
        week_offset = week_descriptors[week]
    else:
        week_offset = week_descriptors[week] * 7

    # Get the integer value for the specified weekday
    day_of_week_int = weekdays.get(day_of_week)
    if day_of_week_int is None:
        raise MeetupDayException(f"Invalid weekday: {day_of_week}")

    # Find the first day of the month
    first_day = datetime(year, month, 1)
    # Calculate the day of the week for the first day
    first_day_weekday = first_day.weekday()

    # Calculate the offset to the first occurrence of the specified weekday
    weekday_offset = (day_of_week_int - first_day_weekday) % 7
    if weekday_offset < 0:
        weekday_offset += 7

    # Calculate the date of the first occurrence of the specified weekday
    first_occurrence = first_day + timedelta(days=weekday_offset)

    # Calculate the date of the desired occurrence of the specified weekday
    if week == 'last':
        # Find the last occurrence of the specified weekday in the month
        last_day = datetime(year, month + 1, 1) - timedelta(days=1)
        last_occurrence = last_day - timedelta(days=(last_day.weekday() - day_of_week_int) % 7)
    elif week == 'teenth':
        # Find the teenth occurrence of the specified weekday in the month
        teenth_occurrence = first_occurrence
        while not week_descriptors['teenth'](teenth_occurrence):
            teenth_occurrence += timedelta(days=7)
        return teenth_occurrence
    else:
        desired_date = first_occurrence + timedelta(days=week_offset * 7)

    # Check if the desired date is within the month
    if desired_date.month != month:
        raise MeetupDayException(f"There is no {week} {day_of_week} in {month}/{year}")

    return desired_date
