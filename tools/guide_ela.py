# -*- coding: utf-8 -*-
"""
Pictures for the language guides, made of real text (no SVG), so that long sentences wrap on a phone.
  !mark The fluffy=adjective cat=noun napped.=verb | caption      words with a coloured label below (_ = space in a word or a label)
  !mark un=prefix + lock=root + ed=ending → unlocked | caption     word building
  !steps glance ; look ; stare | caption                           weak → strong
  > # Title                                                        a box with a text to read
  > The path was slick. ==We walked carefully.== ~~second color~~
  > a line of a poem /                                             " /" at the end: no space before the next line
"""
import html

COL = {"noun": 1, "subject": 1, "root": 1, "who?": 1, "verb": 2, "predicate": 2, "adjective": 3, "prefix": 3, "adverb": 4, "suffix": 4, "ending": 4, "pronoun": 5}


def mark(a, cap, inline):
    s, used, free = "", {}, []
    toks = [z.rpartition("=") for z in a]
    labs = [l.replace("_", " ") for w, _, l in toks if w]
    taken = {COL[l] for l in labs if l in COL}
    for l in labs:
        if l not in used:
            if l in COL:
                used[l] = COL[l]
            else:
                c = next((k for k in range(1, 7) if k not in taken), len(used) % 6 + 1); used[l] = c; taken.add(c)
    for w, _, l in toks:
        if not w:
            s += "<span>%s</span> " % html.escape(l.replace("_", " "), quote=False).replace("'", "’"); continue
        l = l.replace("_", " ")
        s += "<span class='m%d'><b>%s</b><small>%s</small></span> " % (used[l], html.escape(w.replace("_", " "), quote=False).replace("'", "’"), html.escape(l, quote=False).replace("'", "’"))
    return "<figure class='sn-fig'><p class='g-mk'>%s</p>%s</figure>" % (s.strip().replace('"', "”"), "<figcaption>%s</figcaption>" % inline(cap) if cap else "")


def steps(a, cap, inline):
    w = [z.strip() for z in " ".join(a).split(";")]
    n = max(1, len(w) - 1); px, f = (7, 13) if len(w) > 3 else (12, 16)   # four words still fit on a phone
    s = "".join("<li style='padding:%dpx %dpx;font-size:%dpx'>%s</li>" % (6 + 26 * i // n, px, f + 4 * i // n, inline(z)) for i, z in enumerate(w))
    return "<figure class='sn-fig'><ol class='g-st'>%s</ol>%s</figure>" % (s, "<figcaption>%s</figcaption>" % inline(cap) if cap else "")


FIG = {"mark": mark, "steps": steps}
