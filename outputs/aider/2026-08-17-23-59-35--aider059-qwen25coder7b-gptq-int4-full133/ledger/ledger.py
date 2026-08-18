# -*- coding: utf-8 -*-
from datetime import datetime

class LedgerEntry:
    def __init__(self):
        self.date = None
        self.description = None
        self.change = None

def create_entry(date, description, change):
    entry = LedgerEntry()
    entry.date = datetime.strptime(date, '%Y-%m-%d')
    entry.description = description
    entry.change = change
    return entry

def format_date(date):
    return date.strftime('%m/%d/%Y')

def format_description(description):
    return description[:22] + '...' if len(description) > 25 else description.ljust(25)

def format_change(change, currency):
    sign = '-' if change < 0 else '+'
    amount = abs(change) / 100.0
    parts = [f'{int(part):,}' for part in reversed(str(amount).split('.'))]
    formatted_amount = '.'.join(parts)
    return f'{sign}{currency} {formatted_amount}'.rjust(13)

def format_header(locale):
    if locale == 'en_US':
        return 'Date       | Description         | Change     '
    elif locale == 'nl_NL':
        return 'Datum      | Omschrijving          | Verandering'
    return ''

def format_entries(currency, locale, entries):
    header = format_header(locale)
    table = header

    while entries:
        entry = entries.pop(0)
        date_str = format_date(entry.date)
        desc_str = format_description(entry.description)
        change_str = format_change(entry.change, currency)

        table += f'\n{date_str} | {desc_str} | {change_str}'

    return table
