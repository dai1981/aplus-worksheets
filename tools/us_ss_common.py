# -*- coding: utf-8 -*-
"""Table helpers for the US social studies units (us_ss_*.py)."""
from us_ss import H


def YEARS(name, rows):
    return (name, rows, "{k}. In what year did this happen?", "Which of these happened in {v}?")


def WHO(name, rows):
    """rows: (person, verb phrase) — 'Who {v}?'"""
    return (name, rows, "What is {k} best known for?", "Who {v}?")


def TERM(name, rows):
    return (name, rows, "Which description fits this term: {k}?", "Which term matches this description: {v}?")


def PLACE(name, rows):
    return (name, rows, "Which description fits this place: {k}?", "Which place matches this description: {v}?")


def unit(dom, code, slug, title, short, std, what, kb, ks, think, ex, mist, faq, T, TFt, TFf, topic, tp):
    return H(dom, code, slug, title, short, std, what, kb, ks, think, ex, mist, faq, T, TFt, TFf, topic, tp)
