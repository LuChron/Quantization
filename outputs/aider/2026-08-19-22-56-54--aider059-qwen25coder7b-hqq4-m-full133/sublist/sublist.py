"""
This exercise stub and the test suite contain several enumerated constants.

Enumerated constants can be done with a NAME assigned to an arbitrary,
but unique value. An integer is traditionally used because it’s memory
efficient.
It is a common practice to export both constants and functions that work with
those constants (ex. the constants in the os, subprocess and re modules).

You can learn more here: https://en.wikipedia.org/wiki/Enumerated_type
"""

# Possible sublist categories.
from enum import Enum

class Sublist(Enum):
    SUBLIST = 0
    SUPERLIST = 1
    EQUAL = 2
    UNEQUAL = 3


def sublist(list_one, list_two):
    if list_one == list_two:
        return Sublist.EQUAL
    elif is_sublist(list_one, list_two):
        return Sublist.SUBLIST
    elif is_sublist(list_two, list_one):
        return Sublist.SUPERLIST
    else:
        return Sublist.UNEQUAL


def is_sublist(smaller, larger):
    if not smaller:
        return True
    if len(smaller) > len(larger):
        return False
    for i in range(len(larger) - len(smaller) + 1):
        if larger[i:i+len(smaller)] == smaller:
            return True
    return False


__all__ = ['Sublist', 'sublist', 'is_sublist']
