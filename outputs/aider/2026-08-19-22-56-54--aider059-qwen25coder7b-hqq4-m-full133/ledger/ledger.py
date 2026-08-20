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
        return 'Date       | Description      | Change     '
    elif locale == 'nl_NL':
        return 'Datum      | Omschrijving     | Verandering'


def format_date(date, locale):
    return date.strftime('%d/%m/%Y') if locale == 'en_US' else date.strftime('%d-%m-%Y')


def format_description(description):
    return description[:25] + ('...' if len(description) > 25 else '')


def format_change(locale, currency, change):
    sign = '-' if change < 0 else '+'
    amount = abs(change) / 100.0
    parts = [f'{int(amount):,}', f'{amount:.2f}']
    
    if locale == 'en_US':
        formatted_amount = parts[0].replace(',', '.') + '.' + parts[1][3:]
    elif locale == 'nl_NL':
        formatted_amount = parts[0].replace('.', ',') + ',' + parts[1][:2]

    return f'{sign}{currency} {formatted_amount}'


def format_entries(currency, locale, entries):
    header = generate_header(locale)
    table = header + '\n'

    while entries:
        entry = min(entries, key=lambda e: (e.date, e.change, e.description))
        entries.remove(entry)

        table += f"{format_date(entry.date, locale)} | {format_description(entry.description)} | {format_change(locale, currency, entry.change)}\n"

    return table
