# -*- coding: utf-8 -*-
"""
「2周目から新しい問題」用の追加問題（単元JSONの "more"）を作る。

1. 生成スクリプトを seed をずらして何回か動かす（サンドボックスで。content/ には書かない）
     python3 tools/more_build.py run 1 [2 3 …] [--only 正規表現] [--jobs 2]
2. 出てきた問題のうち、元の100問にない問題を各セット MAX 問まで集めて "more" に入れる
     python3 tools/more_build.py merge [--only 正規表現]

"more" は gzip した JSON（[[セット1の問題…], …, [セット5の問題…]]）を base64 にした文字列。
ページ（ws.js）は2周目から、まだ解いていない追加問題を先に出す。単元を作り直したら merge もやり直す。
"""
import base64, glob, gzip, json, os, re, subprocess, sys, time, copy
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SB = "/tmp/claude-0/more_sb"
VAR = os.path.join(SB, "var")
MAX = 60                                     # 1セットあたりの追加問題（5セットで300問）

MATH = ("math", "maths", "mathematik", "mathe", "matematica", "matematicas", "matematik", "mathematiques",
        "toan", "rekenen", "matematyka", "matematika", "wiskunde", "matematikk")

RUN_SHIFT = r'''import random, runpy, sys, os, builtins, io
OFF, VARK, path = sys.argv[1], sys.argv[2], sys.argv[3]
CONTENT = os.path.realpath(os.path.join(os.path.dirname(path), "..", "content"))
_seed = random.Random.seed
def seed(self, a=None, version=2):
    return _seed(self, None if a is None else "%r|%s" % (a, OFF), version)
random.Random.seed = seed
random.seed = lambda a=None, version=2: _seed(random._inst, None if a is None else "%r|%s" % (a, OFF), version)
random.seed("g|" + OFF)
_open = builtins.open
def opn(file, mode="r", *a, **k):
    if isinstance(file, str) and ("w" in mode or "a" in mode) and file.endswith(".json"):
        p = os.path.realpath(os.path.abspath(file))
        if p.startswith(CONTENT + os.sep) and not p.endswith("catalog.json"):
            q = os.path.join(VARK, os.path.relpath(p, CONTENT))
            os.makedirs(os.path.dirname(q), exist_ok=True)
            file = q
    return _open(file, mode, *a, **k)
builtins.open = opn
io.open = opn
sys.argv = [path] + sys.argv[4:]
sys.path.insert(0, os.path.dirname(path))
os.chdir(os.path.dirname(path))
runpy.run_path(path, run_name="__main__")
'''


def sandbox():
    if not os.path.isdir(os.path.join(SB, "tools")):
        os.makedirs(SB, exist_ok=True)
        subprocess.check_call(["cp", "-rs", HERE, os.path.join(SB, "tools")])
    c = os.path.join(SB, "content")
    if not os.path.isdir(c):              # generators read other units from content/ (read only)
        os.symlink(os.path.join(ROOT, "content"), c)
    open(os.path.join(SB, "run_shift.py"), "w").write(RUN_SHIFT)


def recipes():
    out = []
    for f in sorted(glob.glob(os.path.join(HERE, "gen_*.py"))):
        b = os.path.basename(f)
        m = re.match(r"gen_([a-z]+)_([a-z]+)_", b)
        if m and m.group(2) in MATH:
            out.append([b])
    return out


def run_one(args):
    rec, k = args
    vk = os.path.join(VAR, str(k))
    log = os.path.join(SB, "log", str(k))
    os.makedirs(log, exist_ok=True)
    name = "_".join(rec).replace("/", "_")
    done = os.path.join(log, name + ".ok")
    if os.path.exists(done):
        return 0
    try:
        r = subprocess.run(["python3", os.path.join(SB, "run_shift.py"), "mv%d" % k, vk,
                            os.path.join(SB, "tools", rec[0])] + rec[1:],
                           cwd=os.path.join(SB, "tools"), capture_output=True, text=True, timeout=600)
        ok = r.returncode == 0
        open(done if ok else os.path.join(log, name + ".err"), "w").write((r.stdout or "")[-2000:] + (r.stderr or "")[-3000:])
        return 1 if ok else -1
    except subprocess.TimeoutExpired:
        open(os.path.join(log, name + ".err"), "w").write("timeout")
        return -1


def cmd_run(ks, only, jobs):
    sandbox()
    recs = [r for r in recipes() if not only or re.search(only, " ".join(r))]
    todo = [(r, k) for k in ks for r in recs]
    t0, n, bad = time.time(), 0, 0
    with ThreadPoolExecutor(jobs) as ex:
        for res in ex.map(run_one, todo):
            n += 1
            bad += res < 0
            if n % 50 == 0:
                print("%d/%d  errors %d  %.0fs" % (n, len(todo), bad, time.time() - t0), flush=True)
    print("done %d runs, %d errors" % (n, bad))


# ------------------------------------------------------------------ runner scripts (and the processes they start)
# sitecustomize.py runs in every python3 started with MORE_OFF set: new seeds, and nothing is written in the repository
SITE = r"""import os
if os.environ.get("MORE_OFF"):
    import random, builtins, io, shutil
    OFF, VARK, ROOT = os.environ["MORE_OFF"], os.environ["MORE_VAR"], os.environ["MORE_ROOT"]
    CONTENT = os.path.join(ROOT, "content")
    _seed = random.Random.seed
    def seed(self, a=None, version=2):
        return _seed(self, None if a is None else "%r|%s" % (a, OFF), version)
    random.Random.seed = seed
    random.seed = lambda a=None, version=2: _seed(random._inst, None if a is None else "%r|%s" % (a, OFF), version)
    random.seed("g|" + OFF)
    def where(file):
        p = os.path.realpath(os.path.abspath(file))
        if p.startswith(CONTENT + os.sep) and p.endswith(".json") and not p.endswith("catalog.json"):
            return os.path.join(VARK, os.path.relpath(p, CONTENT))
        if p.startswith(ROOT + os.sep):
            return os.path.join(VARK, "_other", os.path.relpath(p, ROOT))
        return None
    _open = builtins.open
    def opn(file, mode="r", *a, **k):
        if isinstance(file, (str, bytes, os.PathLike)) and any(c in mode for c in "wax+"):
            q = where(os.fsdecode(file))
            if q:
                os.makedirs(os.path.dirname(q), exist_ok=True)
                file = q
        return _open(file, mode, *a, **k)
    builtins.open = opn
    io.open = opn
    for name in ("replace", "rename"):
        f = getattr(os, name)
        def mv(src, dst, *a, _f=f, **k):
            q = where(os.fsdecode(dst))
            if q:
                os.makedirs(os.path.dirname(q), exist_ok=True)
                dst = q
            return _f(src, dst, *a, **k)
        setattr(os, name, mv)
    for name in ("remove", "unlink"):
        f = getattr(os, name)
        def rm(p, *a, _f=f, **k):
            if where(os.fsdecode(p)):
                return None
            return _f(p, *a, **k)
        setattr(os, name, rm)
    _copy = shutil.copy
    def cp(src, dst, *a, **k):
        q = where(os.fsdecode(dst))
        if q:
            os.makedirs(os.path.dirname(q), exist_ok=True)
            dst = q
        return _copy(src, dst, *a, **k)
    shutil.copy = cp
"""

RUNNERS = (["au_y910.py"], ["au_senior.py"], ["caon_hsm.py"], ["cabc_hsm.py"], ["caon_calc.py"], ["cabc_calc.py"],
           ["tw_hsm.py"], ["sg_jc.py"], ["de_ober.py"], ["at_math.py"], ["be_run.py", "vl"], ["be_run.py", "fr"],
           ["ar_run.py", "mat"], ["se_a3.py"], ["se_f.py"], ["id_k3.py"], ["id_k4.py"], ["id_k5.py"], ["id_k6.py"],
           ["id_tk.py"], ["cn_k.py"], ["cn_hsa.py"], ["ng_k.py"])
RUNNERS += tuple(["ch_run.py", str(n)] for n in range(14))
RUNNERS += tuple(["nl_run.py", g] for g in ["groep-1-2"] + ["groep-%d" % n for n in range(3, 9)]
                 + ["klas-1", "klas-2", "klas-3", "wiskunde-a", "wiskunde-b"])
RUNNERS += tuple(["pl_run.py", g] for g in [str(n) for n in range(1, 9)] + ["liceum-%d" % n for n in range(1, 5)])
RUNNERS += tuple(["se_m46.py", str(n)] for n in (4, 5, 6)) + tuple(["se_h79.py", str(n)] for n in (7, 8, 9))
RUNNERS += tuple(["se_l12.py", str(n)] for n in (1, 2)) + tuple(["se_gy.py", k] for k in ("1c", "2c", "3c", "4", "5"))
RUNNERS += tuple(["vn_run.py", str(n)] for n in range(1, 13))
RUNNERS += tuple(["th_run.py", k] for k in ["p%d" % n for n in range(1, 7)] + ["m%d" % n for n in range(1, 7)])
RUNNERS += tuple(["id_k12.py", str(n)] for n in (1, 2)) + tuple(["id_smp.py", str(n)] for n in range(7, 13))
RUNNERS += tuple(["tr_run.py", str(n)] for n in range(13) if n != 3) + (["tr_s3.py"],)
RUNNERS += tuple(["cn_g%d.py" % n] for n in range(1, 10))
RUNNERS += (["cn_hsb.py", "required-2"], ["cn_hsb.py", "elective-1"], ["cn_hsc.py", "elective-2"], ["cn_hsc.py", "elective-3"])
RUNNERS += tuple(["ng_p%d.py" % n] for n in range(1, 7)) + tuple(["ng_j%d.py" % n] for n in range(1, 4))
RUNNERS += tuple(["ng_s%d.py" % n] for n in range(1, 4))


def run_two(args):
    rec, k = args
    vk = os.path.join(VAR, str(k))
    log = os.path.join(SB, "log", str(k))
    os.makedirs(log, exist_ok=True)
    name = "_".join(rec).replace("/", "_")
    done = os.path.join(log, name + ".ok")
    if os.path.exists(done):
        return 0
    env = dict(os.environ, MORE_OFF="mv%d" % k, MORE_VAR=vk, MORE_ROOT=ROOT,
               PYTHONPATH=os.path.join(SB, "site") + os.pathsep + os.environ.get("PYTHONPATH", ""))
    try:
        r = subprocess.run(["python3", os.path.join(SB, "tools", rec[0])] + rec[1:], env=env,
                           cwd=os.path.join(SB, "tools"), capture_output=True, text=True, timeout=7000)
        ok = r.returncode == 0
        open(done if ok else os.path.join(log, name + ".err"), "w").write((r.stdout or "")[-3000:] + (r.stderr or "")[-3000:])
        return 1 if ok else -1
    except subprocess.TimeoutExpired:
        open(os.path.join(log, name + ".err"), "w").write("timeout")
        return -1


def cmd_run2(ks, only, jobs):
    sandbox()
    os.makedirs(os.path.join(SB, "site"), exist_ok=True)
    open(os.path.join(SB, "site", "sitecustomize.py"), "w").write(SITE)
    recs = [list(r) for r in RUNNERS if not only or re.search(only, " ".join(r))]
    todo = [(r, k) for k in ks for r in recs]
    t0, n, bad = time.time(), 0, 0
    with ThreadPoolExecutor(jobs) as ex:
        for rec, res in zip(todo, ex.map(run_two, todo)):
            n += 1
            bad += res < 0
            print("%d/%d %s %s  %.0fs" % (n, len(todo), " ".join(rec[0]), "ERR" if res < 0 else "ok", time.time() - t0), flush=True)
    print("done %d runs, %d errors" % (n, bad))


# runners that stop at the first unit that fails with new seeds: one unit at a time (by slug or by number)
SINGLE = [
    ("au_y910.py", [], ["au/maths/year-9", "au/maths/year-10"], "slug"),
    ("au_senior.py", [], ["au/maths/year-11", "au/maths/year-12"], "slug"),
    ("caon_hsm.py", [], ["ca-on/math/grade-9", "ca-on/math/grade-10", "ca-on/math/grade-11", "ca-on/math/grade-12"], "slug"),
    ("cabc_hsm.py", [], ["ca-bc/math/foundations-and-pre-calculus-10", "ca-bc/math/pre-calculus-11", "ca-bc/math/pre-calculus-12",
                          "ca-bc/math/foundations-of-mathematics-11", "ca-bc/math/foundations-of-mathematics-12"], "slug"),
    ("tw_hsm.py", [], ["tw/math/grade-10", "tw/math/grade-11", "tw/math/grade-12"], "slug"),
    ("cn_hsa.py", [], ["cn/math/required-1"], "slug"),
    ("cn_hsc.py", ["elective-3"], ["cn/math/elective-3"], "slug"),
    ("ch_run.py", ["0"], ["ch/mathematik/kindergarten"], "sort"),
    ("se_m46.py", ["6"], ["se/matematik/arskurs-6"], "sort"),
    ("tr_run.py", ["11"], ["tr/matematik/11-sinif"], "sort"),
    ("vn_run.py", ["3"], ["vn/toan/lop-3"], "sort"),
    ("vn_run.py", ["4"], ["vn/toan/lop-4"], "sort"),
] + [("cn_g%d.py" % n, [], ["cn/math/grade-%d" % n], "slug") for n in (3, 5, 8, 9)]


def cmd_run3(ks, only):
    sandbox()
    todo = []
    for script, fixed, globs, how in SINGLE:
        if only and not re.search(only, script + " " + " ".join(fixed)):
            continue
        for g in globs:
            for p in sorted(glob.glob(os.path.join(ROOT, "content", g, "*.json"))):
                rel = os.path.relpath(p, os.path.join(ROOT, "content"))
                arg = os.path.basename(p)[:-5] if how == "slug" else str(json.load(open(p, encoding="utf-8")).get("sort", 0))
                for k in ks:
                    if not os.path.exists(os.path.join(VAR, str(k), rel)):
                        todo.append(([script] + fixed + [arg], k))
    print(len(todo), "runs", flush=True)
    t0, bad = time.time(), 0
    for i, t in enumerate(todo, 1):
        bad += run_two(t) < 0
        if i % 20 == 0:
            print("%d/%d errors %d %.0fs" % (i, len(todo), bad, time.time() - t0), flush=True)
    print("done", len(todo), "errors", bad)


# ------------------------------------------------------------------ merge
TAG = re.compile(r"<[^>]+>")


def plain(s):
    return re.sub(r"\s+", " ", TAG.sub(" ", s or "")).strip()


def ikey(it):
    return plain(it["q"]) + " || " + plain(it["c"][it["a"]])


def item_ok(it):
    c = it.get("c") or []
    if len(c) != 4 or len({plain(x) for x in c}) != 4:
        return False
    if not isinstance(it.get("a"), int) or not 0 <= it["a"] < 4 or not it.get("q"):
        return False
    if "\\" in json.dumps(it, ensure_ascii=False).replace('\\"', ""):
        return False
    import check
    t = plain(it["q"]) + " | " + " | ".join(plain(x) for x in c)
    return not any(rx.search(t) for rx, _ in check.BAD)


def pack(sets):
    raw = json.dumps(sets, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    return base64.b64encode(gzip.compress(raw, 9, mtime=0)).decode("ascii")


def unpack(s):
    return json.loads(gzip.decompress(base64.b64decode(s)).decode("utf-8"))


MORE_RX = re.compile(r',\n "more": "[A-Za-z0-9+/=]*"')


def put_more(path, b64):
    txt = open(path, encoding="utf-8").read()
    txt2 = MORE_RX.sub("", txt)
    if b64:
        end = txt2.rstrip()
        assert end.endswith("}"), path
        tail = txt2[len(end):]
        txt2 = end[:-1].rstrip() + ',\n "more": "%s"\n}' % b64 + tail
    if txt2 != txt:
        open(path, "w", encoding="utf-8").write(txt2)
        return True
    return False


def cmd_merge(only):
    sys.path.insert(0, HERE)
    import apply_distractors as AD
    dmap = AD.load()
    rels = set()
    for k in os.listdir(VAR):
        for p in glob.glob(os.path.join(VAR, k, "**", "*.json"), recursive=True):
            rels.add(os.path.relpath(p, os.path.join(VAR, k)))
    rels = sorted(r for r in rels if not only or re.search(only, r))
    stat, total, size = {"written": 0, "none": 0, "skip": 0}, 0, 0
    for rel in rels:
        base_p = os.path.join(ROOT, "content", rel)
        if not os.path.exists(base_p):
            stat["skip"] += 1; continue
        base = json.load(open(base_p, encoding="utf-8"))
        sets = base.get("sets") or []
        if len(sets) != 5 or rel.startswith("jp/"):
            stat["skip"] += 1; continue
        seen = {ikey(it) for s in sets for it in s["items"]}
        qseen = {plain(it["q"]) for s in sets for it in s["items"]}
        extra = [[] for _ in sets]
        for k in sorted(os.listdir(VAR), key=int):
            p = os.path.join(VAR, k, rel)
            if not os.path.exists(p):
                continue
            try:
                v = json.load(open(p, encoding="utf-8"))
            except ValueError:
                continue
            vs = v.get("sets") or []
            if len(vs) != len(sets):
                continue
            for i, s in enumerate(vs):
                for it in s.get("items") or []:
                    if len(extra[i]) >= MAX:
                        break
                    key = ikey(it)
                    if key in seen or plain(it["q"]) in qseen:
                        continue
                    it = {x: it[x] for x in ("q", "c", "a", "e") if x in it}
                    AD.apply_item(it, dmap)
                    if not item_ok(it):
                        continue
                    seen.add(key); qseen.add(plain(it["q"]))
                    extra[i].append(it)
        n = sum(len(e) for e in extra)
        if n < 25:                             # too few new questions: no "more"
            put_more(base_p, "")
            stat["none"] += 1; continue
        b = pack(extra)
        put_more(base_p, b)
        stat["written"] += 1; total += n; size += len(b)
    print(stat, "questions", total, "bytes", size)


# ------------------------------------------------------------------ ports (units made from another country's units)
def collect(rel_srcs, base, conv):
    """extra questions for one unit: the source units (content and every seed in VAR), converted"""
    sets = base["sets"]
    seen = {ikey(it) for s in sets for it in s["items"]}
    qseen = {plain(it["q"]) for s in sets for it in s["items"]}
    extra = [[] for _ in sets]
    paths = []
    for rel in rel_srcs:
        paths.append(os.path.join(ROOT, "content", rel))
        paths += [os.path.join(VAR, k, rel) for k in sorted(os.listdir(VAR), key=int)]
    for p in paths:
        if not os.path.exists(p):
            continue
        try:
            v = json.load(open(p, encoding="utf-8"))
        except ValueError:
            continue
        vs = v.get("sets") or []
        if len(vs) != len(sets):
            continue
        for i, s in enumerate(vs):
            for it in s.get("items") or []:
                if len(extra[i]) >= MAX:
                    break
                try:
                    x = conv(dict(it))
                except Exception:
                    x = None
                if not x:
                    continue
                key = ikey(x)
                if key in seen or plain(x["q"]) in qseen or not item_ok(x):
                    continue
                seen.add(key); qseen.add(plain(x["q"]))
                extra[i].append({k: x[k] for k in ("q", "c", "a", "e") if k in x})
    return extra


def port_units():
    """(port unit path, [source rels], conv) for Ireland, New Zealand and Malaysia maths"""
    out = []
    import ie_math, ie_common, nz_port, my_port, nz_common, my_common
    for y, (g, _n, lv) in ie_common.GRADES.items():
        for p in glob.glob(os.path.join(ROOT, "content", "ie", "maths", g, "*.json")):
            slug = os.path.basename(p)
            out.append((p, ["uk/maths/year-%d/%s" % (y, slug)], (lambda it, lv=lv: ie_math.conv_item(it, lv))))
    nz_port.SUBJ[0] = "maths"
    for y in range(0, 13):
        for p in glob.glob(os.path.join(ROOT, "content", "nz", "maths", "year-%d" % (y + 1), "*.json")):
            out.append((p, ["au/maths/%s/%s" % (nz_port.AUG(y), os.path.basename(p))], nz_port.conv_item))
    my_port.SUBJ[0] = "maths"
    my_common.GMAP.update(my_port.CONF["maths"]["gmap"])
    for sg, mg in my_port.CONF["maths"]["gmap"].items():
        for p in glob.glob(os.path.join(ROOT, "content", "my", "maths", mg, "*.json")):
            out.append((p, ["sg/maths/%s/%s" % (sg, os.path.basename(p))], my_port.conv_item))
    return out


def cmd_ports(only):
    sys.path.insert(0, HERE)
    import apply_distractors as AD
    dmap = AD.load()
    stat = {"written": 0, "none": 0}
    by = {}
    for p, srcs, conv in port_units():
        by.setdefault(p, [[], conv])[0].extend(srcs)
    for p, (srcs, conv) in sorted(by.items()):
        rel = os.path.relpath(p, os.path.join(ROOT, "content"))
        if only and not re.search(only, rel):
            continue
        base = json.load(open(p, encoding="utf-8"))
        if len(base.get("sets") or []) != 5:
            continue
        def cv(it, conv=conv):
            x = conv(it)
            if x:
                AD.apply_item(x, dmap)
            return x
        extra = collect(srcs, base, cv)
        n = sum(len(e) for e in extra)
        if n < 25:
            put_more(p, ""); stat["none"] += 1; continue
        put_more(p, pack(extra)); stat["written"] += 1
    print(stat)


# ------------------------------------------------------------------ Norway (from Sweden) and Denmark (from Norway): Apertium
def cmd_nordic(cc):
    import importlib
    sys.path.insert(0, HERE)
    import nordic as T, nordic_fix, nordic_port
    cfg = importlib.import_module("nordic_cfg_" + cc).CFG
    lang = importlib.import_module(cfg["LANG"])
    tr = T.Tr(cfg["PAIR"], lang.PHRASE, lang.POST, lang.WORDS, protect_en=cfg.get("PROTECT_EN", False))
    if cfg.get("SRC_LANG"):
        T.SRC_LANG[0] = cfg["SRC_LANG"]
    src = cfg.get("FROM", "se")
    lock = json.load(open(os.path.join(HERE, "nordic_slugs_%s.json" % cc)))
    src_subj = [k for k, v in cfg["SUBJ"].items() if v[0] in MATH][0]
    subj = cfg["SUBJ"][src_subj][0]
    jobs = []
    for f in sorted(glob.glob(os.path.join(ROOT, "content", src, src_subj, "*", "*.json"))):
        g = f.split("/")[-2]
        u = json.load(open(f, encoding="utf-8"))
        if g not in cfg["GRADES"][src_subj] or not u.get("more"):
            continue
        ng = cfg["GRADES"][src_subj][g][0]
        slug = lock.get("%s/%s/%s/%s" % (subj, ng, g, u["slug"]))
        p = os.path.join(ROOT, "content", cc, subj, ng, "%s.json" % slug)
        if slug and os.path.exists(p):
            jobs.append((p, {"sets": [{"title": "", "items": items} for items in unpack(u["more"])]}))
    strings = []
    for _p, pu in jobs:
        strings += T.walk_strings(pu)
    print(cc, len(jobs), "units", len(strings), "strings", flush=True)
    m = tr.translate(strings)
    tr.save()
    stat = {"written": 0, "none": 0}
    for p, pu in jobs:
        v = T.apply(pu, m)
        v["subject"] = subj
        v = nordic_fix.fix_unit(v, cc)
        base = json.load(open(p, encoding="utf-8"))
        seen = {ikey(it) for s in base["sets"] for it in s["items"]}
        extra = []
        for st in v["sets"]:
            out = []
            for it in st["items"]:
                if nordic_port.leftover(it["q"] + " " + " ".join(it["c"]) + " " + it["e"], cfg) or not item_ok(it):
                    continue
                if ikey(it) in seen:
                    continue
                seen.add(ikey(it))
                out.append({k: it[k] for k in ("q", "c", "a", "e")})
            extra.append(out)
        if sum(len(e) for e in extra) < 25:
            put_more(p, ""); stat["none"] += 1; continue
        put_more(p, pack(extra)); stat["written"] += 1
    print(cc, stat)


def main():
    a = sys.argv[1:]
    only, jobs = None, 2
    if "--only" in a:
        i = a.index("--only"); only = a[i + 1]; del a[i:i + 2]
    if "--jobs" in a:
        i = a.index("--jobs"); jobs = int(a[i + 1]); del a[i:i + 2]
    if a[0] == "run":
        cmd_run([int(x) for x in a[1:]], only, jobs)
    elif a[0] == "run2":
        cmd_run2([int(x) for x in a[1:]], only, jobs)
    elif a[0] == "run3":
        cmd_run3([int(x) for x in a[1:]], only)
    elif a[0] == "merge":
        cmd_merge(only)
    elif a[0] == "ports":
        cmd_ports(only)
    elif a[0] == "nordic":
        cmd_nordic(a[1])


if __name__ == "__main__":
    main()
