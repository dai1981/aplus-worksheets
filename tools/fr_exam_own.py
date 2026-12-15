# -*- coding: utf-8 -*-
"""Exercices propres pour le brevet et le bac (fr_exam.py, sorte « x ») : MAKERS[nom] = fn(R, lv) → question ou None."""
MAKERS = {}


def mk(name):
    def deco(f):
        MAKERS[name] = f
        return f
    return deco
