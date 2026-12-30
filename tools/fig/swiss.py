# -*- coding: utf-8 -*-
"""German words -> Swiss Standard German (de-ch) for the figures: ss, «…», Franken, Velo, Häuschen, Punkt instead of Komma ..."""
import re
W = [("ß", "ss"), (r"„([^„“”]*)[“”]", r"«\1»"), (r"‚([^‚‘’]*)[‘’]", r"‹\1›"), (r"€", "Fr."), (r"\bEuro\b", "Franken"), (r"\bCents?\b", "Rappen"), (r"(?<=\d) ct\b", " Rp."),
     (r"\bFahrräder(n)?\b", "Velos"), (r"\bFahrrad(?=[a-z])", "Velo"), (r"\bFahrrads?\b", "Velo"), (r"\bRadfahr", "Velofahr"), (r"\bRadweg", "Veloweg"), (r"\bRadtour", "Velotour"), (r"\bmit dem Rad\b", "mit dem Velo"),
     (r"\b(hinter|vor|nach|mit) dem Komma", r"\1 dem Punkt"), (r"\bdas Komma\b", "der Punkt"), (r"\bDas Komma\b", "Der Punkt"), (r"\bdes Kommas\b", "des Punktes"), (r"\bKommazahl", "Dezimalzahl"), (r"\bKommastelle", "Dezimalstelle"), (r"\bKomma\b", "Punkt"),
     (r"\bKästchen", "Häuschen"), (r"\bKarop", "Häuschenp"), (r"\bMöhrenstücke", "Rüeblistücke"), (r"\bMöhren?\b", "Rüebli"), (r"\bBrötchen", "Brötli"), (r"\bBrotdose", "Znünibox"), (r"\bPausenbrot", "Znüni"), (r"\bSchulranzen\b", "Schulthek"), (r"\bRanzen\b", "Thek"),
     (r"\bEisdiele\b", "Gelateria"), (r"\bEis am Stiel\b", "Glace am Stiel"), (r"\bSpeiseeis\b", "Glace"), (r"\bStrassenbahn", "Tram"), (r"\bBürgersteig|\bGehweg", "Trottoir"), (r"\bZebrastreifen", "Fussgängerstreifen"), (r"\bSchulhof", "Pausenplatz"), (r"\bMülleimer", "Abfalleimer"), (r"\bMülltonne", "Abfalltonne"), (r"\bMüll\b", "Abfall"),
     (r"\bTaschengeld", "Sackgeld"), (r"\bUrlaub\b", "Ferien"), (r"\bAufzug\b", "Lift"), (r"\bKrankenhaus", "Spital"), (r"\bFahrkarte", "Billett"), (r"\bparken\b", "parkieren"), (r"\bgrillen\b", "grillieren"), (r"\bGrundschul", "Primarschul"), (r"\bKlassenarbeit", "Prüfung"), (r"\bOberstufe\b", "Oberstufe"),
     (r"\bSahne\b", "Rahm"), (r"\bBonbon(s?)\b", r"Zältli"), (r"\bPlastiktüte", "Plastiksack"), (r"\bTurnbeutel", "Turnsack"), (r"\bSchild „?«?Vorfahrt achten»?“?", "Signal «Kein Vortritt»"), (r"\bVorfahrt\b", "Vortritt"),
     (r"\bBerlin\b", "Bern"), (r"\bHamburg\b", "Basel"), (r"\bMünchen\b", "Zürich"), (r"\bKöln\b", "Luzern"), (r"\bBundesland\b", "Kanton"), (r"\bDeutschland\b", "der Schweiz"), (r">(\d+),(\d+)</text>", r">\1.\2</text>")]
W = [(re.compile(a), b) for a, b in W]


def swiss(s):
    for a, b in W:
        s = a.sub(b, s)
    return re.sub(r"(Fr|Rp)\.((?:</b>)?)\.", r"\1.\2", s)


def deep(o, skip=()):
    if isinstance(o, str): return swiss(o)
    if isinstance(o, list): return [deep(x) for x in o]
    if isinstance(o, dict): return {k: v if k in skip else deep(v) for k, v in o.items()}
    return o
