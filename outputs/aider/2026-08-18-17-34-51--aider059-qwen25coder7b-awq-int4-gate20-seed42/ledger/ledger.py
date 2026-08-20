# -*- coding: utf-8 -*-
from datetime import datetime

# Constants
DATE_WIDTH = 10
DESCRIPTION_WIDTH = 25
CHANGE_WIDTH = 13

CURRENCY_SYMBOLS = {
    'USD': '$',
    'EUR': u'€'
}

locale_formats = {
    'en_US': '%m/%d/%Y',
    'nl_NL': '%d-%m-%Y'
}

def format_entries(entries, locale='en_US'):
    formatted_entries = []
    for entry in entries:
        date_str = entry['date'].strftime(locale_formats.get(locale, '%Y-%m-%d'))
        description = entry['description'][:DESCRIPTION_WIDTH].ljust(DESCRIPTION_WIDTH)
        change = str(entry['change']).rjust(CHANGE_WIDTH)
        formatted_entry = f"{date_str} | {description} | {change}"
        formatted_entries.append(formatted_entry)
    return formatted_entries
