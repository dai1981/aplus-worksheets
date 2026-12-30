# -*- coding: utf-8 -*-
"""
Engelsk for Norge / Danmark: en_sv.py og en_se_<grade>.py oversettes med Apertium (nordic_src) til en_nb.py / en_no_<grade>.py (eller en_da.py / en_dk_<grade>.py).
  python3 tools/nordic_en.py no
Engelske ord beskyttes (protect_en). Trinn: årskurs N → (N + 1). trinn, engelska 1–3 → Vg1–Vg3.
"""
import glob
import importlib
import os
import re
import sys
import nordic as T
import nordic_src as S

HERE = os.path.dirname(os.path.abspath(__file__))
CONF = {"no": dict(engine="nordic_sv_no", pair="swe-nob", lang="nordic_nob", pack="en_nb", data="en_nb_data", units="en_no_units", pre="en_no_", swap=(("Swedish crowns", "Norwegian crowns"), ("Swedish", "Norwegian"), ("Sweden", "Norway"), ("Uppsala", "Bergen"), ("Stockholm", "Oslo"), ("Göteborg", "Trondheim"), ("Gothenburg", "Trondheim"), ("Gotland", "Lofoten"), ("räknebart", "tellelig"), ("förklaringar", "forklaringer"),
                             ("läromedel", "læremidler"), ("skrivhäfte", "skrivebok"), ("Ersättningsformer", "Erstatningsformer")),
                   grade=lambda g: ("%d_trinn" % (int(g[8:]) + 1)) if g.startswith("arskurs") else "vg%s" % g[9:])}


CONF["dk"] = dict(engine="nordic_no_da", pair="nob-dan", lang="nordic_dan", pack="en_da", data="en_da_data", units="en_dk_units", pre="en_dk_", src_lang="nb", src_pack="en_nb", src_pre="en_no_",
                  tda=True, swap=(("norskens", "danskens"), ("Norsk", "Dansk"), ("norsk", "dansk"), ("nordmenn", "danskere"), ("Norwegian crowns", "Danish crowns"), ("Norwegian", "Danish"), ("Norway", "Denmark"), ("Bergen", "Aarhus"), ("Oslo", "Copenhagen"), ("Trondheim", "Odense")),
                  grade=lambda g: ("%d_klasse" % (int(g.split("_")[0]) - 1)) if g.endswith("trinn") else "%sg" % g[2:])


# single words are skipped by nordic_src (they look like identifiers); Swedish ones left in the Norwegian files
SINGLE = {"no": {'"Kollokationer"': '"Kollokasjoner"', '"Participkonstruktioner: the girl sitting …"': '"Partisippkonstruksjoner: the girl sitting …"',
                 '"Participkonstruktioner"': '"Partisippkonstruksjoner"', '"Vardagssamtal"': '"Hverdagssamtaler"', '"tidsperiod"': '"tidsperiode"', '"torka"': '"tørke"',
                 '"undantag"': '"unntak"', '"vokalljud"': '"vokallyd"', '"vit"': '"hvit"', '"Datum"': '"Dato"', '"Hels"': '"Helse"', '"skolan"': '"skolen"', '"hemmet"': '"hjemmet"', '"hylla"': '"hylle"', '"schema"': '"timeplan"', '"stolt"': '"stolt"', '"plats"': '"sted"', '"particip"': '"partisipp"', '"motsats"': '"motsetning"',
                 '"Inversion"': '"Inversjon"', '"Sambandsord"': '"Bindeord"', '"I pennfodralet"': '"I pennalet"', '"sovrum"': '"soverom"', '"ordningen"': '"rekkefølgen"', '"frukost"': '"frokost"', '"ben"': '"bein"', '"flykting"': '"flyktning"', '"kollokation"': '"kollokasjon"', '"omskrivning"': '"omskriving"', '"oregelbundet"': '"uregelmessig"', '"räknebart"': '"tellelig"', '"tellbart"': '"tellelig"', '"Plural"': '"Flertall"', '"ordningstal"': '"ordenstall"', '"get out"': '"get out"', '("3:e",': '("3.",'},
          "dk": {'"pågår"': '"foregår"', '"Partisippkonstruksjoner"': '"Participiumskonstruktioner"', '"Hverdagssamtaler"': '"Hverdagssamtaler"', '"Uregelmessig plural"': '"Uregelmæssig flertal"', '"økonomisk tilvekst"': '"økonomisk vækst"', '"finne på"': '"finde på"'}}


def singles(path, eng):
    """enkeltord (hjælpeord i eksempler) som nordic_src springer over"""
    from wordfreq import zipf_frequency as z
    t = open(path, encoding="utf-8").read()

    def r(m):
        w = m.group(1)
        d = eng.LEX.get(w.lower())
        if not d or d == w.lower() or (z(w.lower(), "en") > 2.6 and w.lower() not in ("bein", "hester", "sulten")) or re.search("[-_]", w):
            return m.group(0)
        return '"%s"' % (d.capitalize() if w[0].isupper() else d)
    n = re.sub(r'"([A-Za-zæøåÆØÅ]+)"', r, t)
    if n != t:
        open(path, "w", encoding="utf-8").write(n)


def main(cc):
    c = CONF[cc]
    L = importlib.import_module(c["lang"])
    if c.get("src_lang"):
        T.SRC_LANG[0] = c["src_lang"]
    tr = T.Tr(c["pair"], L.PHRASE, L.POST, L.WORDS, protect_en=True)
    if c.get("engine"):   # eget regelverk (nordic_sv_no) i stedet for Apertium
        eng = importlib.import_module(c["engine"])
        eng.subject("english")
        tr = eng.Tr()
        tr.cache = {}
        base = tr.translate

        def translate(strs, base=base):
            m = {v: T.english_runs(v, lambda x: "⟦" + x + "⟧" if x.strip() else x) for v in strs}
            r = base(list(m.values()))
            return {k: r[x].replace("⟦", "").replace("⟧", "") for k, x in m.items()}
        tr.translate = translate
    sp = c.get("src_pack", "en_sv")
    n = S.translate_source(os.path.join(HERE, sp + ".py"), os.path.join(HERE, c["pack"] + ".py"), tr,
                           rename=(("import %s_data as _D" % sp, "import %s as _D" % c["data"]),))
    print("pack", n)
    if c.get("tda"):   # T from the corrected source pack (after its own patch), for <data>.py
        import json
        Ts = importlib.import_module(sp).T
        m = tr.translate([v for v in Ts.values() if S.is_swedish(v)])
        open(os.path.join(HERE, c["pack"] + "_tda.py"), "w").write("# -*- coding: utf-8 -*-\n# T: the corrected %s T translated with Apertium (nordic_en.py %s)\nTDA = %s\n"
                                                                % (sp, cc, json.dumps({k: m.get(v, v) for k, v in Ts.items()}, ensure_ascii=False, indent=0)))
    elif c.get("data"):
        with open(os.path.join(HERE, c["pack"] + ".py"), "a") as f:
            f.write("\n\nimport %s as _D\n_D.patch(globals())\n" % c["data"])
    pre = c.get("src_pre", "en_se_")
    for f in sorted(glob.glob(os.path.join(HERE, pre + "*.py"))):
        g = os.path.basename(f)[len(pre):-3]
        if g in ("units", "catalog"):
            continue
        dst = os.path.join(HERE, c["pre"] + c["grade"](g) + ".py")
        n = S.translate_source(f, dst, tr, rename=(("from %sunits import" % pre, "from %s import" % c["units"]),) + c.get("swap", ()) + tuple(SINGLE.get(cc, {}).items()))
        if cc == "no" and g == "arskurs_9":   # 10. trinn har eksamen, ikke nasjonale prøver
            t = open(dst).read()
            for a, b in (("før nasjonale prøver", "før eksamen"), ("på nasjonale prøver i 10. trinn", "på eksamen i 10. trinn"), ("på nasjonale prøver", "på eksamen")):
                t = t.replace(a, b)
            open(dst, "w").write(t)
        if cc == "dk" and c.get("engine"):
            singles(dst, eng)
            import nordic_en_dk_fix
            t = nordic_en_dk_fix.fix(open(dst, encoding="utf-8").read())
            open(dst, "w", encoding="utf-8").write(t)
        print(os.path.basename(dst), n)
    tr.save()
    if c.get("engine"):
        print(len(tr.unknown), " ".join("%s:%d" % x for x in sorted(tr.unknown.items(), key=lambda x: -x[1])))


if __name__ == "__main__":
    main(sys.argv[1])
