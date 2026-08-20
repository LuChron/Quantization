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
    
    # Calculate the offset to get the first occurrence of the desired weekday
    offset = (weekdays.index(day_of_week) - first_day.weekday()) % 7
    
    # Calculate the date of the first occurrence of the desired weekday
    first_occurrence = first_day + timedelta(days=offset)
    
    # Handle the 'teenth' case separately
    if week == 'teenth':
        target_date = None
        for day in range(13, 20):
            candidate_date = first_occurrence.replace(day=day)
            if candidate_date.month != month:
                break
            if candidate_date.strftime("%A") == day_of_week:
                target_date = candidate_date
                break
        if target_date is None:
            raise MeetupDayException("No such day exists.")
        return target_date
    else:
        try:
            # Convert week to integer and calculate the target date
            target_week = int(week)
            target_date = first_occurrence + timedelta(weeks=target_week - 1)
        except ValueError:
            raise MeetupDayException("Invalid week descriptor.")
        
        # Check if the calculated date is within the current month
        if target_date.month != month:
            raise MeetupDayException("No such day exists.")
        
        return target_date
