# -*- coding: utf-8 -*-
"""
English as a foreign language: build units.
  python3 en_run.py de klasse-5 [Nummer|slug …]
Länder: de（en_de_units + en_de_kN）, fr（en_fr_units + en_fr_<grade>）
  python3 en_run.py fr 6e [numéro|slug …]
  python3 en_run.py it classe-quinta [numero|slug …]（it: en_it_units + en_it_<grade>）
"""
import importlib
import sys


def main():
    cc, grade = sys.argv[1], sys.argv[2]
    only = set()
    for a in sys.argv[3:]:
        only.add(int(a) if a.isdigit() else a)
    if cc == "de":
        import en_de_units
        n = int(grade.split("-")[1])
        mod = importlib.import_module("en_de_k%d" % n)
        en_de_units.build(grade, mod.UNITS, only or None)
    elif cc == "fr":
        import en_fr_units
        mod = importlib.import_module("en_fr_" + grade)
        en_fr_units.build(grade, mod.UNITS, only or None)
    elif cc == "it":
        import en_it_units
        mod = importlib.import_module("en_it_" + grade.replace("-", "_"))
        en_it_units.build(grade, mod.UNITS, only or None)
    elif cc == "cn":
        import en_cn_units
        mod = importlib.import_module("en_cn_" + grade.replace("-", "_"))
        en_cn_units.build(grade, mod.UNITS, only or None)
    elif cc == "th":
        import en_th_units
        mod = importlib.import_module("en_th_" + grade.replace("-", "_"))
        en_th_units.build(grade, mod.UNITS, only or None)
    elif cc == "id":
        import en_id_units
        mod = importlib.import_module("en_id_" + grade.replace("-", "_"))
        en_id_units.build(grade, mod.UNITS, only or None)
    elif cc == "vn":
        import en_vi_units
        mod = importlib.import_module("en_vi_" + grade.replace("-", "_"))
        en_vi_units.build(grade, mod.UNITS, only or None)
    elif cc == "tw":
        import en_tw_units
        mod = importlib.import_module("en_tw_" + grade.replace("-", "_"))
        en_tw_units.build(grade, mod.UNITS, only or None)
    elif cc == "kr":
        import en_ko_units
        mod = importlib.import_module("en_ko_" + grade.replace("-", "_"))
        en_ko_units.build(grade, mod.UNITS, only or None)
    elif cc == "mx":
        import en_mx_units
        mod = importlib.import_module("en_mx_" + grade.replace("-", "_"))
        en_mx_units.build(grade, mod.UNITS, only or None)
    elif cc == "br":
        import en_br_units
        mod = importlib.import_module("en_br_" + grade.replace("-", "_"))
        en_br_units.build(grade, mod.UNITS, only or None)
    elif cc == "es":
        import en_es_units
        mod = importlib.import_module("en_es_" + grade.replace("-", "_"))
        en_es_units.build(grade, mod.UNITS, only or None)
    elif cc == "be-fr":
        import en_befr_units
        en_befr_units.build(grade, only or None)
    elif cc == "be-vl":
        import en_bevl_units
        en_bevl_units.build(grade, only or None)
    elif cc == "at":
        import en_at_units
        en_at_units.build(grade, only or None)
    elif cc == "ch":
        import en_ch_units
        en_ch_units.build(grade, only or None)
    elif cc == "ar":
        import en_ar_units
        en_ar_units.build(grade, only or None)
    elif cc == "nl":
        import en_nl_units
        mod = importlib.import_module("en_nl_" + grade.replace("-", "_"))
        en_nl_units.build(grade, mod.UNITS, only or None)
    elif cc == "pl":
        import en_pl_units
        mod = importlib.import_module("en_pl_" + grade.replace("-", "_"))
        en_pl_units.build(grade, mod.UNITS, only or None)
    elif cc == "se":
        import en_se_units
        mod = importlib.import_module("en_se_" + grade.replace("-", "_"))
        en_se_units.build(grade, mod.UNITS, only or None)
    elif cc == "no":
        import en_no_units
        mod = importlib.import_module("en_no_" + grade.replace("-", "_"))
        en_no_units.build(grade, mod.UNITS, only or None)
    elif cc == "dk":
        import en_dk_units
        mod = importlib.import_module("en_dk_" + grade.replace("-", "_"))
        en_dk_units.build(grade, mod.UNITS, only or None)
    elif cc == "tr":
        import en_tr_units
        mod = importlib.import_module("en_tr_" + grade.replace("-", "_"))
        en_tr_units.build(grade, mod.UNITS, only or None)
    elif cc == "jp":
        import en_ja_units
        mod = importlib.import_module("en_ja_" + grade.replace("-", "_"))
        en_ja_units.build(grade, mod.UNITS, only or None)
    else:
        raise SystemExit("unknown country " + cc)


if __name__ == "__main__":
    main()
