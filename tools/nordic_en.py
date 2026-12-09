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
CONF = {"no": dict(pair="swe-nob", lang="nordic_nob", pack="en_nb", data="en_nb_data", units="en_no_units", pre="en_no_", swap=(("Swedish crowns", "Norwegian crowns"), ("Swedish", "Norwegian"), ("Sweden", "Norway"), ("Uppsala", "Bergen"), ("Stockholm", "Oslo"), ("Göteborg", "Trondheim"), ("räknebart", "tellbart"), ("förklaringar", "forklaringer"),
                             ("läromedel", "læremidler"), ("skrivhäfte", "skrivebok"), ("Ersättningsformer", "Erstatningsformer")),
                   grade=lambda g: ("%d_trinn" % (int(g[8:]) + 1)) if g.startswith("arskurs") else "vg%s" % g[9:])}


def main(cc):
    c = CONF[cc]
    L = importlib.import_module(c["lang"])
    tr = T.Tr(c["pair"], L.PHRASE, L.POST, L.WORDS, protect_en=True)
    n = S.translate_source(os.path.join(HERE, "en_sv.py"), os.path.join(HERE, c["pack"] + ".py"), tr)
    print("pack", n)
    if c.get("data"):
        with open(os.path.join(HERE, c["pack"] + ".py"), "a") as f:
            f.write("\n\nimport %s as _D\n_D.patch(globals())\n" % c["data"])
    for f in sorted(glob.glob(os.path.join(HERE, "en_se_*.py"))):
        g = os.path.basename(f)[6:-3]
        if g in ("units", "catalog"):
            continue
        dst = os.path.join(HERE, c["pre"] + c["grade"](g) + ".py")
        n = S.translate_source(f, dst, tr, rename=(("from en_se_units import", "from %s import" % c["units"]),) + c.get("swap", ()))
        print(os.path.basename(dst), n)
    tr.save()


if __name__ == "__main__":
    main(sys.argv[1])
