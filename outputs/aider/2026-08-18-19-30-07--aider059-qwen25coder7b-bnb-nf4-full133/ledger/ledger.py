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


def format_header(locale):
    if locale == 'en_US':
        header = 'Date'.ljust(10)
        header += 'Description'.ljust(26)
        header += 'Change'.ljust(10)
    elif locale == 'nl_NL':
        header = 'Datum'.ljust(10)
        header += 'Omschrijving'.ljust(26)
        header += 'Verandering'.ljust(10)
    return header


def format_date(entry, locale):
    if entry.date is None:
        return 'N/A'.ljust(10)
    
    if locale == 'en_US':
        month = entry.date.strftime('%m')
        day = entry.date.strftime('%d')
        year = entry.date.strftime('%Y')
        return f'{month}/{day}/{year}'.ljust(10)
    elif locale == 'nl_NL':
        day = entry.date.strftime('%d')
        month = entry.date.strftime('%m')
        year = entry.date.strftime('%Y')
        return f'{day}-{month}-{year}'.ljust(10)


def format_description(description):
    if len(description) > 25:
        return description[:22] + '...'.ljust(26)
    return description.ljust(26)


def format_change(entry, currency):
    if entry.change is None:
        return 'N/A'.ljust(10)
    
    if currency == 'USD':
        sign = '-' if entry.change < 0 else ''
        dollars = abs(entry.change) // 100
        cents = abs(entry.change) % 100
        return f'{sign}${dollars:,}.{cents:02}'.rjust(10)
    elif currency == 'EUR':
        sign = '-' if entry.change < 0 else ''
        euros = abs(entry.change) // 100
        cents = abs(entry.change) % 100
        return f'{sign}€{euros:,}.{cents:02}'.rjust(10)
    return 'N/A'.ljust(10)


def format_entries(currency, locale, entries):
    table = format_header(locale)
    table += '\n'

    while len(entries) > 0:
        min_entry_index = find_min_entry_index(entries)
        entry = entries.pop(min_entry_index)

        table += format_date(entry, locale)
        table += format_description(entry.description)
        table += format_change(entry, currency)
        table += '\n'

    return table


def find_min_entry_index(entries):
    min_entry_index = -1
    for i, entry in enumerate(entries):
        if min_entry_index < 0:
            min_entry_index = i
            continue
        min_entry = entries[min_entry_index]
        if entry.date < min_entry.date:
            min_entry_index = i
            continue
        if (
            entry.date == min_entry.date and
            entry.change < min_entry.change
        ):
            min_entry_index = i
            continue
        if (
            entry.date == min_entry.date and
            entry.change == min_entry.change and
            entry.description < min_entry.description
        ):
            min_entry_index = i
            continue
    return min_entry_index
