# -*- coding: utf-8 -*-
"""Métrica: cómputo silábico con sinalefa y ley del acento final（versos sin «y» suelta）。"""
import re
import es_len_lex as L

VOC = "aeiouáéíóúü"


def palabras(v):
    return [w for w in re.split(r"[^a-záéíóúüñ]+", v.lower()) if w]


def _sil(w):
    if w in ("y",):
        return 1
    return len(L.silabas(w))


def computo(v):
    """(sílabas fonológicas, sinalefas, ajuste final, total)"""
    ws = palabras(v)
    n = sum(_sil(w) for w in ws)
    sin = 0
    for a, b in zip(ws, ws[1:]):
        fa = a[-1] in VOC or a[-1] == "y" and len(a) > 1 and a[-2] in VOC
        b0 = b[1:] if b.startswith("h") else b
        fb = b0[:1] in VOC and not (b0[:2] in ("ie", "ue") and b.startswith("h"))
        if fa and fb:
            sin += 1
    last = ws[-1]
    c = L.clase(last) if _sil(last) > 1 else "aguda"
    adj = {"aguda": 1, "llana": 0, "esdrújula": -1, "sobresdrújula": -2, "monosílaba": 1}[c]
    return n, sin, adj, n - sin + adj
