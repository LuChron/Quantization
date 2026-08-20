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


def format_entries(currency, locale, entries):
    DATE_WIDTH = 10
    DESCRIPTION_WIDTH = 25
    CHANGE_WIDTH = 13

    def format_date(date):
        if locale == 'en_US':
            return date.strftime('%m/%d/%Y')
        elif locale == 'nl_NL':
            return date.strftime('%d-%m-%Y')
        raise ValueError("Unsupported locale")

    def format_description(description):
        if len(description) > DESCRIPTION_WIDTH:
            return description[:DESCRIPTION_WIDTH] + '...'
        return description.ljust(DESCRIPTION_WIDTH)

    def format_change(change, currency):
        if currency == 'USD':
            symbol = '$'
        elif currency == 'EUR':
            symbol = u'€'
        sign = '(' if change < 0 else ''
        amount = abs(change) / 100.0
        parts = [f"{int(part):,}" for part in str(amount).split('.')]
        formatted_amount = f"{parts[0]:>{len(parts[0])}}.{parts[1]}"
        return f"{sign}{symbol} {formatted_amount}".ljust(CHANGE_WIDTH)

    if locale == 'en_US':
        header = f"{'Date':<{DATE_WIDTH}}| {'Description':<{DESCRIPTION_WIDTH}}| {'Change':<{CHANGE_WIDTH}}"
        table = header + '\n'
        while entries:
            entry = min(entries, key=lambda e: (e.date, e.change, e.description))
            entries.remove(entry)
            table += f"{format_date(entry.date):<{DATE_WIDTH}}| {format_description(entry.description):<{DESCRIPTION_WIDTH}}| {format_change(entry.change, currency):<{CHANGE_WIDTH}}"
        return table

    elif locale == 'nl_NL':
        header = f"{'Datum':<{DATE_WIDTH}}| {'Omschrijving':<{DESCRIPTION_WIDTH}}| {'Verandering':<{CHANGE_WIDTH}}"
        table = header + '\n'
        while entries:
            entry = min(entries, key=lambda e: (e.date, e.change, e.description))
            entries.remove(entry)
            table += f"{format_date(entry.date):<{DATE_WIDTH}}| {format_description(entry.description):<{DESCRIPTION_WIDTH}}| {format_change(entry.change, currency):<{CHANGE_WIDTH}}"
        return table

    raise ValueError("Unsupported locale")
