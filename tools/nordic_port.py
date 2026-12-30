# -*- coding: utf-8 -*-
"""
Sverige → Norge / Danmark: de svenske enhetene (content/se) oversettes med Apertium (nordic.py) og skrives som norske/danske enheter.
  python3 tools/nordic_port.py no [matematik|science|programmering …]     → content/no/…
  python3 tools/nordic_port.py dk …                                       → content/dk/…
Konfigurasjonen per land står i nordic_cfg_<land>.py (CFG): fag, trinn, domene, kode, lenker og tekstmaler.
"""
import glob
import importlib
import json
import os
import re
import sys
import unicodedata
import nordic as T
from ws_common import write_unit

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")


def slugify(s):
    s = s.lower().replace("æ", "ae").replace("ø", "o").replace("å", "a")
    s = unicodedata.normalize("NFKD", s)
    s = "".join(ch for ch in s if not unicodedata.combining(ch))
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s[:70].rstrip("-")


def strip_src(t):
    return re.sub(r"\s*\((?:sammanfattning|sammandrag|sammendrag|resumé)[^()]*\)\s*$", "", t).strip()


def leftover(s, cfg):
    t = re.sub(r"<span class='code'>.*?</span>(?!</span>)|<[^>]*>", " ", s, flags=re.S)
    t += " " + " ".join(re.findall(r"aria-label='([^']*)'", s))
    t = re.sub(cfg["OK_RE"], " ", t)
    return re.findall(cfg.get("LEFT_RE", r"\w*[äöÄÖ]\w*"), t)


SEEN = {}


ONLY = set(filter(None, os.environ.get("NORDIC_ONLY", "").split(",")))   # write only these source slugs


def axb(u):
    """y = kx + m (svensk) -> y = ax + b (norsk)"""
    line = u["slug"] in ("linjara-funktioner", "rata-linjens-ekvation")

    def _ax(k):
        t = k.group(0)
        if u["slug"] == "tangenter":
            return re.sub(r"(?<![\w<&/'])(?<![\d²³][ \u00a0])m(?![\w'>²³=/]|=')", "b", t.replace("kx + m", "kx + b"))
        if not line and "kx + m" not in t:
            return t
        t = t.replace("kx + m", "ax + b")
        t = re.sub(r"(?<![\w<&/'])k(?![\w'>=]|=')", "a", t)
        return re.sub(r"(?<![\w<&/'])(?<![\d²³][ \u00a0])m(?![\w'>²³=/]|=')", "b", t)
    if line or "kx + m" in json.dumps(u, ensure_ascii=False):
        u = json.loads(re.sub(r'"(?:[^"\\]|\\.)*"', _ax, json.dumps(u, ensure_ascii=False)))
    return u


def main(cc, subjects):
    cfg = importlib.import_module("nordic_cfg_" + cc).CFG
    lang = importlib.import_module(cfg["LANG"])
    eng = importlib.import_module(cfg["ENGINE"]) if cfg.get("ENGINE") else None
    tr = eng.Tr() if eng else T.Tr(cfg["PAIR"], lang.PHRASE, lang.POST, lang.WORDS, protect_en=cfg.get("PROTECT_EN", False))
    if cfg.get("SRC_LANG"):
        T.SRC_LANG[0] = cfg["SRC_LANG"]
    src = cfg.get("FROM", "se")
    lp = os.path.join(os.path.dirname(os.path.abspath(__file__)), "nordic_slugs_%s.json" % cc)
    lock = json.load(open(lp)) if os.path.exists(lp) else {}   # published slugs stay the same (the DB is never cleaned)
    issues, left = [], {}
    for se_subj in subjects:
        dups = []
        if eng and hasattr(eng, 'subject'):
            eng.subject(se_subj)
            tr.cache = {}
        subj, _name = cfg["SUBJ"][se_subj]
        files = sorted(glob.glob(os.path.join(ROOT, "content", src, se_subj, "*", "*.json")))
        units = [(f.split("/")[-2], json.load(open(f))) for f in files]
        units = [(g, u) for g, u in units if g in cfg["GRADES"][se_subj] and "%s/%s" % (g, u["slug"]) not in cfg.get("SKIP", ())]
        strings = []
        for ui, (g, u) in enumerate(units):
            u["standard_text"] = strip_src(u["standard_text"])
            if g.startswith("fysik") and cc == "no":   # fysikk: hastighet (vektor) = fart, fart (skalar) = banefart
                u = json.loads(re.sub(r"\b([Ff])art(en)?\b", lambda k: "⟦%sanefart%s⟧" % ("B" if k.group(1) == "F" else "b", k.group(2) or ""), json.dumps(u, ensure_ascii=False)))
                units[ui] = (g, u)
            if eng and se_subj == "matematik":   # norsk skrivemåte: y = ax + b
                u = axb(u)
                units[ui] = (g, u)
            strings += T.walk_strings(u)
        m = tr.translate(strings)
        tr.save()
        out = {}
        for g, u in units:
            v = T.apply(u, m)
            ng, gname, _gs = cfg["GRADES"][se_subj][g]
            sets = []
            for si, st in enumerate(v["sets"]):
                for ii, it in enumerate(st["items"]):
                    if eng and hasattr(eng, "item_fix"):
                        it = st["items"][ii] = eng.item_fix(u["sets"][si]["items"][ii], it)
                    if len(set(it["c"])) != 4 and (not ONLY or u["slug"] in ONLY):
                        dups.append((u["slug"], it["c"]))
                    for w in leftover(it["q"] + " " + " ".join(it["c"]) + " " + it["e"], cfg):
                        left[w] = left.get(w, 0) + 1
                sets.append(st)
            short = v["short_title"]
            dom = cfg["DOMAIN"].get(u["domain"], u["domain"])
            cmod = importlib.import_module("nordic_cfg_" + cc)
            cmod.CUR = u   # the source unit, for course names that depend on it
            if cfg.get("DOM_FN"):
                dom = cfg["DOM_FN"](u, dom, ng)
            slug = lock.get("%s/%s/%s/%s" % (subj, ng, g, u["slug"])) or slugify(short)
            key = (ng, slug)
            n = 2
            while key in out:
                slug = slugify(short) + "-%d" % n
                key = (ng, slug)
                n += 1
            SEEN["%s/%s/%s/%s" % (subj, ng, g, u["slug"])] = slug
            for k in ("title", "meta_desc", "key_big", "key_sub", "body_html", "standard_text"):
                for w in leftover(v[k], cfg):
                    left[w] = left.get(w, 0) + 1
            for f in v["faq"]:
                for w in leftover(f["q"] + " " + f["a"], cfg):
                    left[w] = left.get(w, 0) + 1
            nu = {
                "slug": slug, "title": v["title"], "seo_title": cfg["SEO"](short, subj, g, ng, gname, dom),
                "short_title": short, "domain": dom, "standard_code": cfg["CODE"](subj, g, ng, gname, dom),
                "standard_url": cfg["URL"](subj, g, ng, dom), "standard_text": v["standard_text"].rstrip(".") + ". " + cfg["SRC"](subj, g, ng, gname, dom),
                "meta_desc": v["meta_desc"], "key_big": v["key_big"], "key_sub": v["key_sub"], "body_html": v["body_html"], "faq": v["faq"],
                "sets": sets, "pdf_url": "", "sort": 0, "updated": cfg["UPDATED"],
            }
            nu["_src"] = u["slug"]
            out[key] = (list(cfg["GRADES"][se_subj]).index(g), u["sort"], nu)
        if dups:
            print("DUPS", se_subj, len(dups))
            for d in dups[:60]: print("  ", d)
            continue
        by = {}
        for (ng, _s), (gi, so, nu) in out.items():
            by.setdefault(ng, []).append((gi, so, nu))
        for ng, rs in by.items():
            rs.sort(key=lambda r: (r[0], r[1]))
            for i, (_gi, _so, nu) in enumerate(rs, 1):
                nu["sort"] = i
                src_slug = nu.pop("_src")
                if not ONLY or src_slug in ONLY:
                    write_unit(cc, subj, ng, nu)
        print("built", cc, subj, sum(len(r) for r in by.values()), flush=True)
    json.dump(sorted(left.items(), key=lambda x: -x[1]), open("/tmp/claude-0/left_%s.json" % cc, "w"), ensure_ascii=False)
    lk = dict(lock)
    lk.update(SEEN)
    json.dump(lk, open(lp, "w"), ensure_ascii=False, indent=0, sort_keys=True)   # lock the slugs (new units are added)
    json.dump(sorted(tr.unknown.items(), key=lambda x: -x[1]), open("/tmp/claude-0/unknown_%s.json" % cc, "w"), ensure_ascii=False)
    print("leftover words:", len(left), sum(left.values()))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:] or list(importlib.import_module("nordic_cfg_" + sys.argv[1]).CFG["SUBJ"]))
