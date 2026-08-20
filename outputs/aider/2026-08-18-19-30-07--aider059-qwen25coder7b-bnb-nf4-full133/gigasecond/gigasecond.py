from datetime import datetime, timedelta

def add(moment):
    gigasecond = 1_000_000_000  # One gigasecond in seconds
    return moment + timedelta(seconds=gigasecond)
