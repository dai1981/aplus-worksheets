# -*- coding: utf-8 -*-
"""German words -> Austrian German for the figures of at/ (packs.py): Weckerl, Schultasche, Jänner, Vorrang, Stiege, 50 c ..."""
import re
W = [(r"(?<=\d) ct\b"," c"),
     (r"\bEisdiele\b","Eissalon"),
     (r"\bIn der Eissalon","Im Eissalon"),
     (r"\bSoßen","Saucen"),
     (r"\bSoße","Sauce"),
     (r"„Vorfahrt achten“","„Vorrang geben“"),
     (r"\bVorfahrt","Vorrang"),
     (r"\bam Ranzen\b","auf der Schultasche"),
     (r"\bRanzen\b","Schultasche"),
     (r"\bBrötchen\b","Weckerl"),
     (r"\bPausenbrot","Jausenbrot"),
     (r"\bMöhre","Karotte"),
     (r"\bJanuar\b","Jänner"),
     (r"\bSchrank\b","Kasten"),
     (r"\bTreppchen beim Rennen","Stockerl beim Rennen"),
     (r"\bTreppe","Stiege"),
     (r"\bEin Autokennzeichen|ein Kfz-Kennzeichen","ein Autokennzeichen"),
     (r"\bMülleimer","Mistkübel"),
     (r"\bStuhl\b","Sessel"),
     (r"\bMütze\b","Haube"),
     (r"\bKartoffeln\b","Erdäpfel"),
     (r"\bSahne\b","Schlagobers"),
     (r"\bQuark\b","Topfen"),
     (r"\bBürgersteig|\bGehweg","Gehsteig"),
     (r"\bZebrastreifen","Schutzweg"),
     (r"\bGrundschul","Volksschul"),
     (r"\bKlassenarbeit","Schularbeit"),
     (r"\bAbitur\b","Matura"),
     (r"\bBrotdose","Jausenbox"),
     (r"\bJungen\b(?! \w*(?:füttern|versorgt))","Jungen"),
     (r"\bLehrerin hat freien","Lehrerin hat freien"),
     (r"\bBonbon","Zuckerl"),
     (r"\bTüte\b","Sackerl"),
     (r"\bPlastiktüte","Plastiksackerl"),
     (r"\bTurnbeutel","Turnsackerl"),
     (r"\bSchulhof","Schulhof"),
     (r"\bBerlin\b","Wien"),
     (r"\bHamburg\b","Graz"),
     (r"\bMünchen\b","Salzburg"),
     (r"\bKöln\b","Linz"),
     (r"\bdie Balken vom Schweizer Kreuz","zwei Fliesenfugen an der Ecke")]
W = [(re.compile(a), b) for a, b in W]


def austrian(s):
    for a, b in W: s = a.sub(b, s)
    return s


def deep(o, skip=()):
    if isinstance(o, str): return austrian(o)
    if isinstance(o, list): return [deep(x) for x in o]
    if isinstance(o, dict): return {k: v if k in skip else deep(v) for k, v in o.items()}
    return o
