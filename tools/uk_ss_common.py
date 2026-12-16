# -*- coding: utf-8 -*-
"""Table helpers for the UK history and geography units (uk_hi_*.py, uk_geo_*.py)."""
import uk_ss  # noqa: F401  (sets British spelling and the UK topics before any unit is made)
from us_ss_common import TERM, PLACE, WHO  # noqa: F401
from us_ss import H


def unit(dom, code, *a, **k):
    return H(dom, code, *a, **k)


def WHEN(name, rows):
    """rows: (event, 'about 3000 BC' / 'in AD 43') — values must all differ"""
    return (name, rows, "When did this happen? {k}.", "Which of these happened {v}?")


def WHAT(name, rows):
    """rows: (thing, 'a stone circle in Wiltshire')"""
    return (name, rows, "What was {k}?", "Which of these was {v}?")


def WHY(name, rows):
    """rows: (event or change, cause) — 'Why …?' style"""
    return (name, rows, "What was the main reason for this: {k}?", "Which of these happened because {v}?")


def FEATURE(name, rows):
    """rows: (place or feature, description) for geography"""
    return (name, rows, "Which description fits {k}?", "Which of these is {v}?")
