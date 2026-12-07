# -*- coding: utf-8 -*-
"""Simple device and topic pictures for computing worksheets (SVG, viewBox 0 0 100 100 per icon)."""
from ws_common import svg_wrap, text, GREEN, BLUE, RED, INK, FILL

D = "#3d4a57"   # dark grey
L = "#dfe7ee"   # light
S = "#7fb3e6"   # screen blue


def R(x, y, w, h, f=L, s=D, sw=2.5, rx=4):
    return "<rect x='%.1f' y='%.1f' width='%.1f' height='%.1f' rx='%d' fill='%s' stroke='%s' stroke-width='%s'/>" % (x, y, w, h, rx, f, s, sw)


def Ci(x, y, r, f=L, s=D, sw=2.5):
    return "<circle cx='%.1f' cy='%.1f' r='%.1f' fill='%s' stroke='%s' stroke-width='%s'/>" % (x, y, r, f, s, sw)


def P(d, f=L, s=D, sw=2.5):
    return "<path d='%s' fill='%s' stroke='%s' stroke-width='%s' stroke-linejoin='round' stroke-linecap='round'/>" % (d, f, s, sw)


def draw(kind):
    if kind == "monitor":
        return R(14, 18, 72, 48, L) + R(19, 23, 62, 38, S, D, 1.5, 2) + P("M44 66 L42 78 L58 78 L56 66", L) + R(32, 78, 36, 6, L)
    if kind == "laptop":
        return R(20, 22, 60, 40, L) + R(25, 27, 50, 30, S, D, 1.5, 2) + P("M10 66 L90 66 L84 76 L16 76 Z", L)
    if kind == "keyboard":
        k = R(8, 34, 84, 34, L)
        for r in range(3):
            for c in range(8 - (r == 2) * 3):
                k += R(13 + c * 9.6 + (r == 2) * 14, 39 + r * 9, 7, 6, "#ffffff", D, 1, 1)
        return k
    if kind == "mouse":
        return P("M50 10 Q20 12 22 50 Q24 88 50 88 Q76 88 78 50 Q80 12 50 10 Z", L) + P("M50 12 L50 42 M23 42 L77 42", "none", D, 2)
    if kind == "printer":
        return R(26, 12, 48, 26, "#ffffff") + R(10, 34, 80, 34, L) + R(24, 60, 52, 28, "#ffffff") + P("M32 70 L68 70 M32 78 L60 78", "none", D, 2) + Ci(78, 44, 3, GREEN, GREEN, 1)
    if kind == "speaker":
        return R(30, 10, 40, 80, L, D, 2.5, 8) + Ci(50, 32, 9, "#ffffff") + Ci(50, 64, 15, "#ffffff") + Ci(50, 64, 5, D)
    if kind == "headphones":
        return P("M22 58 Q22 18 50 18 Q78 18 78 58", "none", D, 5) + R(14, 54, 16, 28, L, D, 2.5, 6) + R(70, 54, 16, 28, L, D, 2.5, 6)
    if kind == "microphone":
        return R(38, 10, 24, 44, L, D, 2.5, 12) + P("M28 44 Q28 68 50 68 Q72 68 72 44", "none", D, 3) + P("M50 68 L50 84 M36 86 L64 86", "none", D, 3)
    if kind == "webcam":
        return Ci(50, 40, 26, L) + Ci(50, 40, 12, S) + Ci(50, 40, 5, D) + P("M36 66 L30 84 L70 84 L64 66", L)
    if kind == "tablet":
        return R(22, 10, 56, 80, L, D, 2.5, 8) + R(27, 16, 46, 64, S, D, 1.5, 2) + Ci(50, 85, 2.5, D, D, 1)
    if kind == "phone":
        return R(32, 8, 36, 84, L, D, 2.5, 8) + R(36, 16, 28, 62, S, D, 1.5, 2) + Ci(50, 85, 2.5, D, D, 1)
    if kind == "usb":
        return R(30, 30, 40, 56, "#2f7d4f", D, 2.5, 6) + R(38, 12, 24, 20, "#d9dee3") + R(43, 17, 5, 5, D, D, 1, 0) + R(52, 17, 5, 5, D, D, 1, 0)
    if kind == "smartwatch":
        return R(36, 6, 28, 22, L, D, 2, 3) + R(36, 72, 28, 22, L, D, 2, 3) + R(28, 26, 44, 48, L, D, 2.5, 10) + R(34, 32, 32, 36, S, D, 1.5, 6)
    if kind == "games-controller":
        return P("M22 34 Q50 28 78 34 Q92 38 90 62 Q88 80 74 74 Q64 66 50 66 Q36 66 26 74 Q12 80 10 62 Q8 38 22 34 Z", L) + P("M24 50 L36 50 M30 44 L30 56", "none", D, 3) + Ci(68, 46, 3.5, RED, RED, 1) + Ci(76, 54, 3.5, BLUE, BLUE, 1)
    if kind == "padlock":
        return P("M32 44 L32 30 Q32 12 50 12 Q68 12 68 30 L68 44", "none", D, 6) + R(22, 42, 56, 44, "#f2b705", "#b8860b", 2.5, 6) + Ci(50, 60, 5, D, D, 1) + R(48, 62, 4, 12, D, D, 1, 1)
    if kind == "bug":
        return (P("M34 30 L24 20 M66 30 L76 20 M30 48 L14 44 M70 48 L86 44 M30 62 L16 70 M70 62 L84 70", "none", D, 3)
                + P("M50 22 Q72 24 72 54 Q70 84 50 84 Q30 84 28 54 Q28 24 50 22 Z", "#e05a4a", D) + P("M50 24 L50 84", "none", D, 2)
                + Ci(42, 44, 4, D, D, 1) + Ci(58, 58, 4, D, D, 1) + Ci(44, 68, 3, D, D, 1))
    if kind == "globe":
        return Ci(50, 50, 36, "#cfe8f7", BLUE, 3) + P("M14 50 L86 50 M50 14 Q30 50 50 86 M50 14 Q70 50 50 86 M20 32 L80 32 M20 68 L80 68", "none", BLUE, 2)
    if kind == "list":
        return R(20, 10, 60, 80, "#ffffff", D, 2.5, 4) + "".join(Ci(32, 28 + i * 16, 3, GREEN, GREEN, 1) + P("M40 %d L70 %d" % (28 + i * 16, 28 + i * 16), "none", D, 3) for i in range(4))
    if kind == "router":
        return R(14, 52, 72, 26, L) + P("M30 52 L24 20 M70 52 L76 20", "none", D, 3) + Ci(30, 65, 3, GREEN, GREEN, 1) + Ci(42, 65, 3, GREEN, GREEN, 1) + Ci(54, 65, 3, "#f2b705", "#f2b705", 1)
    if kind == "speech":
        return P("M14 18 L86 18 Q90 18 90 22 L90 60 Q90 64 86 64 L40 64 L24 80 L28 64 L14 64 Q10 64 10 60 L10 22 Q10 18 14 18 Z", "#ffffff", D)
    if kind == "binary":
        return R(10, 22, 80, 56, "#10331f", D, 2.5, 6) + text(50, 48, "1011", 20, col="#7fe3a3") + text(50, 70, "0110", 20, col="#7fe3a3")
    raise ValueError(kind)


NAMES = {"games-controller": "games controller", "usb": "USB stick", "smartwatch": "smart watch"}


def name(kind):
    return NAMES.get(kind, kind)


def card(kind, size=100):
    return svg_wrap(size, size, "<g transform='scale(%.3f)'>%s</g>" % (size / 100.0, draw(kind)), "a picture of a %s" % name(kind))


def row(kinds, letters=True, size=90):
    W = len(kinds) * (size + 10)
    b = []
    for i, k in enumerate(kinds):
        b.append("<g transform='translate(%d 0) scale(%.3f)'>%s</g>" % (i * (size + 10) + 5, size / 100.0, draw(k)))
        if letters:
            b.append(text(i * (size + 10) + 5 + size / 2, size + 22, "ABCD"[i], 18, col=GREEN))
    return svg_wrap(W, size + (30 if letters else 4), "".join(b), "pictures: " + ", ".join(name(k) for k in kinds))
