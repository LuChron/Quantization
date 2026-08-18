# -*- coding: utf-8 -*-
from datetime import datetime

# Constants
DATE_WIDTH = 10
DESCRIPTION_WIDTH = 25
CHANGE_WIDTH = 13
HEADER_SPACES = 7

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


def format_entries(currency, locale, entries):
    if locale == 'en_US':
        return format_entries_en_US(currency, entries)
    elif locale == 'nl_NL':
        return format_entries_nl_NL(currency, entries)


def format_entries_en_US(currency, entries):
    header = f"{'Date':<{DATE_WIDTH}}| {'Description':<{DESCRIPTION_WIDTH}}| {'Change':<{CHANGE_WIDTH}}"
    table = header

    while len(entries) > 0:
        table += '\n'

        # Find next entry in order
        min_entry_index = find_next_entry_index(entries)
        entry = entries[min_entry_index]
        entries.pop(min_entry_index)

        # Write entry date to table
        date_str = entry.date.strftime('%m/%d/%Y').ljust(DATE_WIDTH)
        table += date_str + '| '

        # Write entry description to table
        description_str = entry.description[:DESCRIPTION_WIDTH].ljust(DESCRIPTION_WIDTH)
        table += description_str + '| '

        # Write entry change to table
        change_str = format_change(currency, entry.change).ljust(CHANGE_WIDTH)
        table += change_str

    return table


def format_entries_nl_NL(currency, entries):
    header = f"{'Datum':<{DATE_WIDTH}}| {'Omschrijving':<{DESCRIPTION_WIDTH}}| {'Verandering':<{CHANGE_WIDTH}}"
    table = header

    while len(entries) > 0:
        table += '\n'

        # Find next entry in order
        min_entry_index = find_next_entry_index(entries)
        entry = entries[min_entry_index]
        entries.pop(min_entry_index)

        # Write entry date to table
        date_str = entry.date.strftime('%d-%m-%Y').ljust(DATE_WIDTH)
        table += date_str + '| '

        # Write entry description to table
        description_str = entry.description[:DESCRIPTION_WIDTH].ljust(DESCRIPTION_WIDTH)
        table += description_str + '| '

        # Write entry change to table
        change_str = format_change(currency, entry.change).ljust(CHANGE_WIDTH)
        table += change_str

    return table


def find_next_entry_index(entries):
    min_entry_index = -1
    for i in range(len(entries)):
        entry = entries[i]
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


def format_change(currency, change):
    if currency == 'USD':
        sign = '(' if change < 0 else ''
        dollars = abs(change) // 100
        cents = abs(change) % 100
        return f"{sign}${dollars:,.2f}".rjust(CHANGE_WIDTH)
    elif currency == 'EUR':
        sign = '(' if change < 0 else ''
        euros = abs(change) // 100
        cents = abs(change) % 100
        return f"{sign}€{euros:,.2f}".rjust(CHANGE_WIDTH)
