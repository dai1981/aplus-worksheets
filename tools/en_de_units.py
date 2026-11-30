# -*- coding: utf-8 -*-
"""
Deutschland / Englisch. country `de`, subject `english`（name「Englisch」）, grade `klasse-3`〜`klasse-10`.
  Einheiten: en_de_k3 … en_de_k10 の UNITS（U のリスト、並び順が sort）
  U(slug, dom, title, short, meta, kb, ks, think, ex, mist, faq, std, sets)
    dom: G Grammatik / W Wortschatz / L Leseverstehen / K Kommunikation und Sprachmittlung
    think: [Sätze], ex: [(Aufgabe, [Schritte], Lösung)], mist: [(typischer Fehler, richtig)], faq: [(Frage, Antwort)]
    std: Zusammenfassung des Standards (ohne Quelle; die Quelle hängt build() an)
    sets: lambda E, V, X: [(Rundenname, [(maker, Anzahl), …]) × 5]   E = en_core.En, V = en_vocab.Vocab, X = en_read.Read
  python3 en_run.py de klasse-5 [Nummer …]     seed は 120000 + 100 × Klasse + Nummer
"""
import copy
import random
import re
from sci_common import Unit
from ws_common import write_unit, balance
from de_common import lesson, example
import en_core
import en_vocab
import en_read
import en_de

UPDATED = "2026-11-30"
DOM = {"G": "Grammatik", "W": "Wortschatz", "L": "Leseverstehen", "K": "Kommunikation und Sprachmittlung"}
STD_URL_GS = "https://lehrplannavigator.nrw.de/system/files/media/document/file/ps_lp_e_einzeldatei_2021_08_02.pdf"
STD_URL = "https://www.kmk.org/fileadmin/Dateien/veroeffentlichungen_beschluesse/2023/2023_06_22-Bista-ESA-MSA-ErsteFremdsprache.pdf"
SRC_GS = "(Zusammenfassung; Lehrpläne Englisch für die Grundschule, zum Beispiel Lehrplan Englisch Grundschule NRW 2021; Ziel am Ende von Klasse 4: Niveau A1 des Gemeinsamen europäischen Referenzrahmens)"
STD_URL_AHR = "https://www.kmk.org/fileadmin/Dateien/veroeffentlichungen_beschluesse/2012/2012_10_18-Bildungsstandards-Fortgef-FS-Abi.pdf"
SRC_AHR = "(Zusammenfassung; Bildungsstandards für die fortgeführte Fremdsprache (Englisch/Französisch) für die Allgemeine Hochschulreife, KMK 2012; Ziel: Niveau B2, im Leistungsfach in Teilen C1 des Gemeinsamen europäischen Referenzrahmens)"
SRC = "(Zusammenfassung; Bildungsstandards für die erste Fremdsprache (Englisch/Französisch) für den Ersten Schulabschluss und den Mittleren Schulabschluss, KMK 2023)"
AREA = {"G": "Verfügbarkeit sprachlicher Mittel: Grammatik", "W": "Verfügbarkeit sprachlicher Mittel: Wortschatz",
        "L": "Funktionale kommunikative Kompetenz: Leseverstehen", "K": "Funktionale kommunikative Kompetenz: Sprechen und Sprachmittlung"}


class U:
    def __init__(self, slug, dom, title, short, meta, kb, ks, think, ex, mist, faq, std, sets):
        self.__dict__.update(locals())
        del self.__dict__["self"]


def bank(items):
    """fertige Items → Maker (jedes Item einmal)"""
    its = list(items)
    state = {"i": 0}

    def f():
        if state["i"] >= len(its):
            return None
        state["i"] += 1
        return copy.deepcopy(its[state["i"] - 1])
    return f


def plain(t):
    assert not re.search(r"<[a-zA-Z/]", t), t
    assert "<" not in t, t
    return t


def build(grade, units, only=None):
    n = int(grade.split("-")[1])
    gs = n <= 4
    ahr = n >= 11
    for i, u in enumerate(units, 1):
        if only and i not in only and u.slug not in only:
            continue
        seed = 120000 + 100 * n + i
        un = Unit(seed)
        R = un.R
        E = en_core.En(R, en_de.P)
        V = en_vocab.Vocab(R, en_de.P)
        X = en_read.Read(R, en_de.P)
        spec = u.sets(E, V, X)
        assert len(spec) == 5, u.slug
        sets = []
        for title, makers in spec:
            try:
                sets.append({"title": title, "items": un.take(makers, 20)})
            except AssertionError as e:
                raise AssertionError("%s / %s: %s" % (u.slug, title, e))
        balance(sets, R)
        exs = [example(q, st, a) for q, st, a in u.ex]
        body = lesson(u.think, exs, u.mist)
        assert len(u.title) <= 60 and len(u.kb) <= 60 and len(u.ks) <= 150, (u.slug, len(u.title), len(u.kb), len(u.ks))
        if gs:
            std_code = "Lehrplan Englisch Grundschule · " + DOM[u.dom]
        elif ahr:
            std_code = "Bildungsstandards fortgeführte Fremdsprache (Abitur) · " + DOM[u.dom]
        else:
            std_code = "Bildungsstandards erste Fremdsprache · " + DOM[u.dom]
        write_unit("de", "english", grade, {
            "slug": u.slug, "title": plain(u.title),
            "seo_title": plain("%s – Englisch Klasse %d: Arbeitsblätter mit Lösungen" % (u.short, n)),
            "short_title": plain(u.short), "domain": DOM[u.dom], "standard_code": std_code,
            "standard_url": STD_URL_GS if gs else STD_URL_AHR if ahr else STD_URL,
            "standard_text": u.std + " " + (SRC_GS if gs else SRC_AHR if ahr else SRC),
            "meta_desc": plain(u.meta), "key_big": plain(u.kb), "key_sub": plain(u.ks),
            "body_html": body, "faq": [{"q": q, "a": a} for q, a in u.faq],
            "sets": sets, "pdf_url": "", "sort": i, "updated": UPDATED,
        })
