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


def generate_header(locale):
    if locale == 'en_US':
        return 'Date       | Description     | Change      '
    elif locale == 'nl_NL':
        return 'Datum      | Omschrijving    | Verandering '
    return ''


def format_date(date, locale):
    if locale == 'en_US':
        return date.strftime('%m/%d/%Y')
    elif locale == 'nl_NL':
        return date.strftime('%d-%m-%Y')
    return ''


def format_description(description):
    return description[:25] + ('...' if len(description) > 25 else '')


def format_change(change, currency, locale):
    if currency == 'USD':
        sign = '-' if change < 0 else '+'
        dollars = abs(change) // 100
        cents = abs(change) % 100
        return f'{sign}${dollars:,.2f}'
    elif currency == 'EUR':
        sign = '-' if change < 0 else '+'
        euros = abs(change) // 100
        cents = abs(change) % 100
        return f'{sign}€{euros:,.2f}'
    return ''


def format_entries(currency, locale, entries):
    header = generate_header(locale)
    table = header

    while len(entries) > 0:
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
        entry = entries[min_entry_index]
        entries.pop(min_entry_index)

        date_str = format_date(entry.date, locale)
        desc_str = format_description(entry.description)
        change_str = format_change(entry.change, currency, locale)

        table += f'\n{date_str} | {desc_str:<25} | {change_str:>10}'

    return table
