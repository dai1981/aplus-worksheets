# -*- coding: utf-8 -*-
"""
content/ の JSON を公開前にチェックする（GitHub Actions でも毎回実行）。
エラーが1つでもあればアップロードもDB更新も止まる。

  python tools/check.py
"""
import glob, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.join(HERE, "..", "content")
KEY = re.compile(r"^[a-z0-9-]{1,80}$")
NEED = ["country", "subject", "grade", "slug", "title", "short_title", "domain",
        "meta_desc", "key_big", "body_html", "sets"]
# 過去に実際に出た文法ミス
BAD = [(re.compile(r"(?<![\d.,/])\b1 (minutes|hours|pencils|marks|apples|books|days|cups)\b"), "singular after 1"),
       (re.compile(r"\.\.(?!\.)"), "double period"),
       (re.compile(r"\b\d{1,2}:6\d\b"), "time like 9:60"),
       (re.compile(r"\d[.,]\d{20,}"), "a float with all its digits (python3 tools/fix_floats.py)")]


def text(s):
    return re.sub(r"<[^>]+>", " ", s or "")


def main():
    errs, warns = [], []
    sys.path.insert(0, HERE)
    import copy, apply_distractors as AD             # tools/distractors/*.json
    dmap, nodist, nomore = AD.load(), [], []
    cat = json.load(open(os.path.join(CONTENT, "catalog.json"), encoding="utf-8"))
    grades = {(g["country"], g["subject"], g["slug"]) for g in cat["grades"]}
    seen = {}
    for p in sorted(glob.glob(os.path.join(CONTENT, "**", "*.json"), recursive=True)):
        if os.path.basename(p) == "catalog.json":
            continue
        rel = os.path.relpath(p, CONTENT)
        try:
            u = json.load(open(p, encoding="utf-8"))
        except ValueError as e:
            errs.append("%s: JSON error %s" % (rel, e)); continue
        for k in NEED:
            if not u.get(k):
                errs.append("%s: missing %s" % (rel, k))
        for k in ("title", "seo_title", "short_title", "domain", "standard_code", "standard_text", "meta_desc", "key_big", "key_sub"):
            if not isinstance(u.get(k) or "", str) or (k == "domain" and len(u.get(k) or "") > 120):
                errs.append("%s: %s is not a short text" % (rel, k))
        for k in ("title", "seo_title", "short_title", "meta_desc", "key_big", "key_sub"):
            if re.search(r"</?(sup|sub|span|b|i|br|em|strong)\b", u.get(k) or ""):
                errs.append("%s: HTML tag in %s (shown as plain text)" % (rel, k))
        for k in ("country", "subject", "grade", "slug"):
            if not KEY.match(str(u.get(k, ""))):
                errs.append("%s: bad %s" % (rel, k))
        if (u.get("country"), u.get("subject"), u.get("grade")) not in grades:
            errs.append("%s: grade not in catalog.json" % rel)
        want = "/".join([u.get("country", ""), u.get("subject", ""), u.get("grade", ""), u.get("slug", "")]) + ".json"
        if rel.replace(os.sep, "/") != want:
            errs.append("%s: file path must be %s" % (rel, want))
        key = want
        if key in seen:
            errs.append("%s: duplicate of %s" % (rel, seen[key]))
        seen[key] = rel
        sets = u.get("sets") or []
        if len(sets) not in (5, 50):                     # 50 sets = an exam section (1000 questions)
            errs.append("%s: needs 5 sets (has %d)" % (rel, len(sets)))
        allq = []
        for si, s in enumerate(sets):
            items = s.get("items") or []
            if len(items) != 20:
                errs.append("%s set %d: needs 20 questions (has %d)" % (rel, si + 1, len(items)))
            for qi, it in enumerate(items):
                where = "%s set %d q%d" % (rel, si + 1, qi + 1)
                c = it.get("c") or []
                if len(c) != 4:
                    errs.append(where + ": needs 4 choices")
                elif len({text(x).strip() for x in c}) != 4:
                    errs.append(where + ": duplicate choices")
                if not isinstance(it.get("a"), int) or not 0 <= it["a"] < 4:
                    errs.append(where + ": bad answer index")
                if not it.get("q"):
                    errs.append(where + ": empty question")
                if "\\" in json.dumps(it, ensure_ascii=False).replace("\\\"", ""):
                    errs.append(where + ": backslash (use single quotes in HTML)")
                allq.append(text(it.get("q")) + " | " + " | ".join(text(x) for x in c))
                for rx, name in BAD:
                    if rx.search(allq[-1]) and not (name.startswith("a float") and "class='code'" in it["q"]):
                        warns.append("%s: %s" % (where, name))
        if u.get("more"):                                # extra questions for the second time (tools/more_build.py)
            try:
                import more_build
                ex = more_build.unpack(u["more"])
                if len(ex) != len(sets):
                    errs.append("%s: more needs %d sets" % (rel, len(sets)))
                for si, s in enumerate(ex):
                    for qi, it in enumerate(s):
                        if not more_build.item_ok(it):
                            errs.append("%s more set %d q%d: bad question" % (rel, si + 1, qi + 1))
            except Exception as e:
                errs.append("%s: more cannot be read (%s)" % (rel, e))
        else:
            try:
                import more_build
                if more_build.needs_more(rel.replace(os.sep, "/"), u):
                    nomore.append(rel)
            except Exception:
                pass
        if not rel.startswith("jp" + os.sep) and any(
                AD.apply_item(copy.deepcopy(it), dmap) for s in sets for it in (s.get("items") or [])):
            nodist.append(rel)
        qs = [json.dumps([it.get("q"), it.get("c")]) for s in sets for it in (s.get("items") or [])]
        dup = len(qs) - len(set(qs))
        if dup:
            warns.append("%s: %d repeated question(s)" % (rel, dup))
    if nomore:   # a maths unit made again (or a new one) has no extra questions for the second time
        warns.append("%d maths unit(s) without extra questions (e.g. %s): run python3 tools/more_build.py unit"
                     % (len(nomore), nomore[0]))
    if nodist:   # a regenerated unit lost its longer distractors
        errs.append("%d unit(s) without the longer distractors (e.g. %s): run python3 tools/apply_distractors.py"
                    % (len(nodist), nodist[0]))
    # the app (api/app.php) finds units by a fixed number; a unit without one is not in the app
    app = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app_ids.json")
    pub = os.path.join(os.path.dirname(CONTENT), "site", "worksheets", "inc", "app-ids.json")
    if os.path.exists(app):
        ids = json.load(open(app, encoding="utf-8"))
        miss = [k[:-5] for k in seen if k[:-5] not in ids]
        if miss:
            errs.append("%d unit(s) without an app number (e.g. %s): run python3 tools/build_app_ids.py" % (len(miss), miss[0]))
        elif not os.path.exists(pub) or json.load(open(pub, encoding="utf-8")) != ids:
            errs.append("site/worksheets/inc/app-ids.json is out of date: run python3 tools/build_app_ids.py")
    import guide                                     # content/**/*.guide.md (long explanations)
    errs += guide.check()[1]
    for w in warns:
        print("WARN ", w)
    for e in errs:
        print("ERROR", e)
    print("checked %d unit(s): %d error(s), %d warning(s)" % (len(seen), len(errs), len(warns)))
    sys.exit(1 if errs else 0)


if __name__ == "__main__":
    main()
