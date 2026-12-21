# -*- coding: utf-8 -*-
"""各国・各言語のトップに出す「教科 → 学年」の一覧（content/catalog.json と単元 JSON から作る）"""
import json, os, glob, html

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
CAT = json.load(open(os.path.join(ROOT, "content", "catalog.json"), encoding="utf-8"))

CSS_G = ("<style>.grades{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:10px}"
         ".gcard{display:flex;flex-direction:column;gap:4px;padding:14px 16px;border:1px solid var(--line);border-radius:14px;background:#fff;transition:border-color .15s,box-shadow .15s}"
         ".gcard:hover{border-color:var(--green);box-shadow:0 6px 16px rgba(0,102,51,.12)}"
         ".gcard h3{margin:0;font-size:17px;color:var(--green-d);display:flex;align-items:baseline;justify-content:space-between;gap:8px}"
         ".gcard h3 span{font-size:12px;font-weight:700;color:var(--green);white-space:nowrap}"
         ".gcard p{margin:0;font-size:13px;color:var(--sub);line-height:1.5}"
         ".gsub{font-size:15px;color:var(--green-d);margin:20px 0 8px;font-weight:800}.gsub:first-of-type{margin-top:6px}"
         ".gsub small{font-weight:600;color:var(--sub);font-size:13px;margin-left:6px}"
         ".sgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:10px;margin-top:4px}"
         ".scard{display:flex;flex-direction:column;gap:2px;padding:14px 14px;border:1px solid var(--line);border-radius:14px;background:#fff}"
         ".scard:hover{border-color:var(--green);box-shadow:0 6px 16px rgba(0,102,51,.12)}"
         ".scard b{font-size:18px;color:var(--green-d)}.scard span{font-size:12.5px;color:var(--sub)}</style>")

TOPICS = {"en": "{n} topics", "ja": "{n}単元", "vi": "{n} chủ đề", "id": "{n} topik", "zh": "{n} 个单元", "tw": "{n} 個單元",
          "ko": "{n}개 단원", "de": "{n} Themen", "fr": "{n} thèmes", "it": "{n} argomenti", "es": "{n} temas",
          "pt": "{n} temas", "tr": "{n} konu", "sv": "{n} områden", "nl": "{n} onderwerpen", "pl": "{n} tematów", "th": "{n} หัวข้อ", "nb": "{n} emner", "da": "{n} emner"}


def tl(L, k, txt=None):
    """「{n} topics」（ポーランド語は 1 temat・2–4 tematy・5+ tematów）"""
    t = TOPICS[L]
    if L == "pl":
        t = "{n} temat" if k == 1 else "{n} tematy" if k % 10 in (2, 3, 4) and k % 100 not in (12, 13, 14) else t
    return t.replace("{n}", txt or str(k))


def subjects(cc):
    return sorted([s for s in CAT["subjects"] if s["country"] == cc], key=lambda s: s["sort"])


def grades(cc, subj):
    gs = sorted([g for g in CAT["grades"] if g["country"] == cc and g["subject"] == subj], key=lambda g: g["sort"])
    out = []
    for g in gs:
        us = []
        for f in glob.glob(os.path.join(ROOT, "content", cc, subj, g["slug"], "*.json")):
            d = json.load(open(f, encoding="utf-8"))
            t = d.get("short_title") or d.get("title")
            us.append((d.get("sort", 0), t[:1].upper() + t[1:]))
        if us:
            us.sort()
            out.append((g["slug"], g["name"], [u[1] for u in us]))
    return out


def count(cc, subj):
    return sum(len(x[2]) for x in grades(cc, subj))


def gcards(cc, subj, L, label=None, sep=", "):
    r = ""
    for slug, name, us in grades(cc, subj):
        sample = sep.join(html.escape(u) for u in us[:3]) + (" …" if len(us) > 3 else "")
        r += ('<a class="gcard" href="/worksheets/%s/%s/%s/"><h3>%s<span>%s</span></h3><p>%s</p></a>'
              % (cc, subj, slug, html.escape(label(name) if label else name), tl(L, len(us)), sample))
    return '<div class="grades">%s</div>' % r


def span(cc, subj, dash="–"):
    g = grades(cc, subj)
    return "%s %s %s" % (g[0][1], dash, g[-1][1]) if len(g) > 1 else g[0][1]


# ------------------------------------------------------------------ 教科タイル（アイコン＋教科名＋学年ボタン）
# 同じ見た目を /worksheets/{国}/ と /worksheets/ のトップ（site/worksheets/inc/home_text.php）でも使う
_P = {
    "math": '<path d="M5 6h6M8 3v6M13 6h6M5 15l5 5M10 15l-5 5M13 16h6M13 20h6"/>',
    "science": '<path d="M9 3h6M10 3v6l-5 9a2 2 0 0 0 1.8 3h10.4A2 2 0 0 0 19 18l-5-9V3"/><path d="M7.5 14h9"/>',
    "english": '<path d="M4 5h12a2 2 0 0 1 2 2v7a2 2 0 0 1-2 2H9l-4 3v-3H4a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2z"/><path d="M7 13l2-5 2 5M7.8 11.2h2.4"/>',
    "computing": '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4M9 8l-2 2 2 2M15 8l2 2-2 2"/>',
    "japanese": '<path d="M4 5a2 2 0 0 1 2-2h12v16H6a2 2 0 0 0-2 2z"/><path d="M4 19a2 2 0 0 1 2-2h12"/><path d="M9 7h5M9 10h5"/>',
    "social": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.5 3.8 5.5 3.8 9S14.5 18.5 12 21c-2.5-2.5-3.8-5.5-3.8-9S9.5 5.5 12 3z"/>',
    "health": '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>',
    "home": '<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-5h4v5"/>',
    "exam": '<rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 4V3h6v1M9 10l1.5 1.5L13 9M9 15.5l1.5 1.5L13 14.5M15 10.5h0M15 16h0"/>',
    "pin": '<path d="M12 21s-6-5.4-6-11a6 6 0 0 1 12 0c0 5.6-6 11-6 11z"/><circle cx="12" cy="10" r="2.2"/>',
}
import re as _re


def kind(slug):
    if _re.match(r"^(math|maths|mathe|mathematik|matematica|matematicas|matematika|matematik|matematyka|toan|rekenen|wiskunde)$", slug): return "math"
    if _re.match(r"^(dmv|dtz|goethe-zertifikat-b1|life-in-the-uk-test|canadian-citizenship-test|australian-citizenship-test|einbuergerungstest|examen-civique|ccse|knm|staatsbuergerschaftstest|kpp-theory-test|teoriprove|teoriproeve|frsc-driving-test|thi-lai-xe|examen-de-manejo|ujian-sim|ehliyet-sinavi|btt|fuehrerschein|theoriepruefung|rijbewijs|permis-de-conduire|fuehrerscheintest|code-de-la-route|quiz-patente|test-dgt|simulado-detran|prawo-jazdy|theorie-examen|korkortsteori|driving-test|ll-test|lto-exam|road-code-test|driver-theory-test|learners-licence-test|theory-test|g1-test|knowledge-test|dkt|psat|isee|ssat|hspt|map-growth|i-ready|11-plus|eqao|fsa|pat|staar|regents|fast|florida-eoc|caaspp|pssa|keystone-exams|georgia-milestones|nc-eog-eoc|ohio-state-tests|virginia-sol|m-step|njsla|iar-isa|mcas|tcap|ilearn|aasa-azsci|cmas|sba-wcas|mcap|missouri-map|wisconsin-forward|mca|sc-ready|acap|leap|ksa|ostp|osas|rise|isasp|kap|nevada-sbac|atlas|maap|connecticut-sbac|nscas|nm-mssa|isat|dessa|hsa|wvgsa|nh-sas|mea|vtcap|ricas|montana-mast|ndsa|sd-saa|wy-topp|ak-star|dc-cape|diploma-exams|graduation-assessments|ks2-sats|sat|act|naplan|jee-main|neet|enem|suneung|lgs|yks|utbk|tka|abitur|brevet|bac|invalsi|maturita|pau|exani-ii|eindexamen|egzamin-osmoklasisty|matura|cbse-class-10|cbse-class-12|waec|jamb|thpt|vao-lop-10|gcse|ap|ged|asvab|psle|o-level|a-level|hsc|vce|qce|wace)$", slug): return "exam"
    if slug in ("social-studies", "history", "geography", "citizenship-test"): return "social"
    if slug in ("spanish", "french", "german"): return "english"
    if slug in ("science", "english", "japanese", "social", "health", "home"): return slug
    if slug in ("ela", "language", "english-language-arts", "deutsch", "francais", "italiano", "lengua", "espanol", "portugues", "yuwen", "guoyu", "korean", "nederlands", "svenska", "bahasa-indonesia", "turkce", "polski", "tieng-viet", "phasa-thai", "norsk", "dansk", "bahasa-melayu"): return "japanese"  # 国語（英語圏の Language Arts）：本のアイコン
    if _re.match(r"^(computing|computer-science|informatik|informatique|informatica|informatika|informatyka|computacao|informatics|digital-technologies|tecnologia-y-digitalizacion|cultura-digital|educacion-digital|bilisim|programmering|tin-hoc|coding-and-robotics|comptia)$", slug): return "computing"
    return "math"


def icon(k, cls="wt-ic"):
    return ('<svg class="%s" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">%s</svg>'
            % (cls, _P.get(k, _P["math"])))


CSS_T = ("<style>.wtiles{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:14px;margin:6px 0 4px}"
         ".wt{--c:#006633;--bg:#eef7f1;border:3px solid var(--c);border-bottom-width:6px;border-radius:18px;background:#fff;overflow:hidden}"
         ".wt-h{display:flex;align-items:center;gap:12px;padding:14px 16px;background:var(--bg);color:#1f3b2c;text-decoration:none}"
         ".wt-h:hover{filter:brightness(.97)}"
         ".wt-i{display:flex;align-items:center;justify-content:center;width:52px;height:52px;border-radius:15px;background:var(--c);color:#fff;flex:0 0 auto}"
         ".wt-i .wt-ic{width:30px;height:30px}"
         ".wt-n{flex:1;font-size:20px;font-weight:800;line-height:1.25}.wt-n small{display:block;font-size:12.5px;font-weight:700;color:var(--c);margin-top:2px}"
         ".wt-ar{width:20px;height:20px;color:var(--c);flex:0 0 auto}"
         ".wt-g{list-style:none;margin:0;padding:12px 14px 14px;display:flex;flex-wrap:wrap;gap:6px}"
         ".wt-g a{display:block;padding:6px 11px;border-radius:10px;border:1.5px solid #e2dbcc;color:#1f3b2c;text-decoration:none;font-weight:700;font-size:13.5px}"
         ".wt-g a:hover{border-color:var(--c);color:var(--c)}"
         ".wt-math{--c:#2b6cb0;--bg:#ebf4ff}.wt-science{--c:#2f855a;--bg:#ecf8f0}.wt-english{--c:#c05621;--bg:#fff3e8}"
         ".wt-computing{--c:#6b46c1;--bg:#f3efff}.wt-japanese{--c:#b83280;--bg:#fdeef6}.wt-social{--c:#2c7a7b;--bg:#e8f7f7}"
         ".wt-health{--c:#c53030;--bg:#fdecec}.wt-exam{--c:#9b2c2c;--bg:#fdf0ec}.wt-home{--c:#b7791f;--bg:#fdf5e6}"
         ".wt-cty{display:flex;align-items:center;flex-wrap:wrap;gap:6px;margin:18px 0 8px;font-size:13.5px;color:var(--sub)}.wt-cty:first-child{margin-top:4px}"
         ".fl{width:24px;height:18px;border-radius:3px;box-shadow:0 0 0 1px rgba(0,0,0,.14);object-fit:cover;flex:0 0 auto;vertical-align:-3px}"
         ".wt-cty b{font-size:17px;color:var(--green-d)}.wt-cty .wt-ic{width:18px;height:18px;color:var(--green)}"
         ".pick a .wt-ic{width:20px;height:20px;vertical-align:-4px;margin-right:4px}"
         "@media (max-width:560px){.wtiles{grid-template-columns:1fr}.wt-n{font-size:19px}}</style>")
ARR_T = '<svg class="wt-ar" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M9 5l7 7-7 7"/></svg>'


def tile(cc, s, L, ic=None, sub=None, cls=""):
    gs = grades(cc, s["slug"])
    k, n = kind(s["slug"]), sum(len(g[2]) for g in gs)
    li, _, tst = look(s["slug"], k) if not ic else (k, "", "")
    return ('<div class="wt wt-%s%s" id="s-%s-%s"%s><a class="wt-h" href="/worksheets/%s/%s/"><span class="wt-i%s">%s</span><span class="wt-n">%s<small>%s</small></span>%s</a><ul class="wt-g">%s</ul></div>'
            % (k, cls, cc, s["slug"], tst, cc, s["slug"], " wt-fl" if ic else "", ic or icon(li), html.escape(s["name"]),
               (html.escape(sub) + " · " if sub else "") + tl(L, n), ARR_T,
               "".join('<li><a href="/worksheets/%s/%s/%s/">%s</a></li>' % (cc, s["slug"], g[0], html.escape(g[1])) for g in gs)))


def tiles(cc, L, only=None, skip=()):
    """その国の全教科：大きなアイコン＋教科名＋単元数、下に学年ボタン"""
    r = ""
    for s in subjects(cc):
        if not grades(cc, s["slug"]) or (only is not None and s["slug"] not in only) or s["slug"] in skip:
            continue
        r += tile(cc, s, L)
    return '<div class="wtiles">%s</div>' % r


# アメリカの州テスト：人口の多い州から。最初の1行だけ見せて、残りは More で
import json as _json
STATES = _json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "site", "worksheets", "inc", "us_states.json")))
STATE_SLUGS = set(r["slug"] for r in STATES if r["cc"] == "us")
SHOW = 3
CSS_ST = ("<style>.wt-fl{background:#fff!important;box-shadow:inset 0 0 0 1.5px #e2dbcc}.wt-fl img{width:44px;height:30px;object-fit:contain;display:block}"
          ".wst .wt-x{display:none}.wst.open .wt-x{display:block}"
          "@media (max-width:900px){.wst:not(.open) .wt-m{display:none}}"
          ".wst-more{display:flex;align-items:center;justify-content:center;gap:6px;width:100%;margin:12px 0 0;padding:12px;border:2px solid #9b2c2c;border-radius:14px;background:#fff;color:#9b2c2c;font:inherit;font-weight:800;font-size:15px;cursor:pointer}"
          ".wst-more:hover{background:#fdf0ec}.wst-more svg{width:18px;height:18px;transition:transform .2s}.wst.open+.wst-more svg{transform:rotate(180deg)}</style>")
JS_ST = ("<script>document.querySelectorAll('.wst-more').forEach(function(b){b.addEventListener('click',function(){var w=b.previousElementSibling,o=w.classList.toggle('open');"
         "b.querySelector('span').textContent=o?b.dataset.less:b.dataset.more;b.setAttribute('aria-expanded',o)})});</script>")


def state_tiles(L="en"):
    r, i = "", 0
    for st in STATES:
        s = [x for x in subjects(st["cc"]) if x["slug"] == st["slug"]]
        if not s or not grades(st["cc"], st["slug"]):
            continue
        ic = '<img src="/worksheets/assets/states/%s.svg" width="44" height="30" alt="%s flag" loading="lazy">' % (st["st"], html.escape(st["state"]))
        cls = " wt-x" if i >= SHOW else (" wt-m" if i >= 2 else "")
        r += tile(st["cc"], s[0], L, ic, st["state"], cls)
        i += 1
    more, less = "Show all %d state tests" % i, "Show fewer"
    return ('<div class="wtiles wst" id="state-tests">%s</div><button type="button" class="wst-more" aria-expanded="false" data-more="%s" data-less="%s"><span>%s</span>'
            '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg></button>'
            % (r, more, less, more)), i


def flag(c):
    return '<img class="fl" src="/worksheets/assets/flags/%s.svg" width="24" height="18" alt="" loading="lazy">' % c


def cty_head(name, std, c=None):
    return '<p class="wt-cty">%s<b>%s</b><span>%s</span></p>' % (flag(c) if c else icon("pin"), html.escape(name), html.escape(std))


# ヒーローの 大きなボタン（学習単・日本語・英語）に つける アイコン
_P["kana"] = '<path d="M4 5h16v14H4z"/><path d="M8.5 8.5h5M11 7v6.5c0 1.5-1 2.5-2.3 2.5S7 15 7.8 13.6c.8-1.4 3.4-2.6 6.2-1.6 1.6.6 2.2 2 1.4 3"/>'
_P["sheet"] = '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 8h6M9 12h6M9 16h3.5"/>'
CSS_PK = ("<style>.pk-i{display:flex;align-items:center;justify-content:center;width:38px;height:38px;border-radius:12px;margin-bottom:8px;color:#fff;flex:0 0 auto;box-shadow:0 0 0 2px rgba(255,255,255,.35)}"
          ".pk-i svg{width:24px;height:24px}.pk-ma{background:#2b6cb0}.pk-ja{background:#b83280}.pk-en{background:#c05621}.pk-sc{background:#38a169}.pk-cs{background:#6b46c1}"
          ".pk-math{background:#2b6cb0}.pk-science{background:#38a169}.pk-computing{background:#6b46c1}.pk-english{background:#c05621}.pk-japanese{background:#b83280}.pk-exam{background:#9b2c2c}"
          ".pick a .pk-i+small{display:block}</style>")


def pk(k, cls):
    return '<span class="pk-i %s" aria-hidden="true">%s</span>' % (cls, icon(k, "pk-ic"))


# ヒーローを短く：ボタンは横長（アイコン＋教科名＋小さな数）、説明文の代わりに3つのアイコン
_P["free"] = '<path d="M20 12l-8 8-9-9V3h8z"/><circle cx="7.5" cy="7.5" r="1.5"/>'
_P["lesson"] = '<path d="M4 4h10l6 6v10H4z"/><path d="M14 4v6h6M8 13h8M8 17h5"/>'
_P["quiz"] = '<circle cx="12" cy="12" r="9"/><path d="M8 12l3 3 5-6"/>'
_P["print"] = '<path d="M7 9V3h10v6"/><rect x="3" y="9" width="18" height="8" rx="2"/><path d="M7 14h10v7H7z"/>'
CSS_HERO = ("<style>.hero h1{font-size:clamp(28px,7vw,46px)}"
            ".hchips{display:flex;flex-wrap:wrap;gap:8px;list-style:none;margin:14px 0 0;padding:0}"
            ".hchips li{display:flex;align-items:center;gap:6px;padding:5px 10px;border-radius:999px;background:rgba(255,255,255,.12);font-size:13px;font-weight:700;white-space:nowrap}"
            ".hchips .wt-ic{width:18px;height:18px;color:#ffd84d}"
            ".pick{grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;margin-top:20px;max-width:780px}"
            ".pick a{flex-direction:row;align-items:center;gap:10px;padding:12px 14px;border-radius:14px}"
            ".pick a .pk-i{margin:0}.pick a .pk-t{display:flex;flex-direction:column;min-width:0}"
            ".pick a b{font-size:17px;line-height:1.2}.pick a .pk-t span{font-size:12px;opacity:.85;margin-top:2px}"
            "@media (max-width:560px){.hchips{gap:6px}.hchips li{padding:4px 9px;font-size:12.5px;gap:5px}.hchips .wt-ic{width:16px;height:16px}.pick{grid-template-columns:1fr 1fr}.pick a{padding:10px 12px}.pick a b{font-size:15.5px}}</style>")


def chips(words):
    return '<ul class="hchips">%s</ul>' % "".join('<li>%s%s</li>' % (icon(k), html.escape(w)) for k, w in zip(("free", "quiz", "print", "lesson"), words))


def pbtn(href, k, cls, name, sub, extra="", slug=None):
    if slug in LOOK:
        i, st, _ = look(slug, k)
        ic = '<span class="pk-i %s" aria-hidden="true"%s>%s</span>' % (cls, st, icon(i, "pk-ic"))
    else:
        ic = pk(k, cls)
    return '<a href="%s"%s>%s<span class="pk-t"><b>%s</b><span>%s</span></span></a>' % (href, extra, ic, name, sub)


# Subjects that share a kind (exams, languages) get their own icon and colour
_P["cap"] = '<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c3 2.5 9 2.5 12 0v-5M22 9v6"/>'
_P["pencil"] = '<path d="M4 20l1-5L16 4l4 4L9 19z"/><path d="M13.5 6.5l4 4M4 20l5-1"/>'
_P["target"] = '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5"/>'
_P["flag"] = '<path d="M5 21V4"/><path d="M5 4h12l-2.5 4L17 12H5"/>'
_P["scroll"] = '<path d="M7 3h11a2 2 0 0 1 2 2v2h-4"/><path d="M16 7v12a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2v-2h10"/><path d="M7 3a2 2 0 0 0-2 2v12M9 8h4M9 12h4"/>'
_P["shield"] = '<path d="M12 3l8 3v6c0 4.5-3.4 8-8 9-4.6-1-8-4.5-8-9V6z"/><path d="M12 8l1.3 2.6 2.9.4-2.1 2 .5 2.9L12 14.5 9.4 15.9l.5-2.9-2.1-2 2.9-.4z"/>'
_P["capitol"] = '<path d="M3 21h18M5 21v-7M9 21v-7M15 21v-7M19 21v-7M3 14h18"/><path d="M6 14a6 6 0 0 1 12 0M12 5v3M12 3v2"/>'
_P["star"] = '<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/>'
_P["hourglass"] = '<path d="M6 3h12M6 21h12M7 3c0 5 10 5 10 9s-10 4-10 9M17 3c0 5-10 5-10 9s10 4 10 9"/>'
_P["car"] = '<path d="M5 17h14M3 17v-4l2-5a2 2 0 0 1 1.9-1.3h10.2A2 2 0 0 1 19 8l2 5v4"/><path d="M3 13h18"/><circle cx="7.5" cy="17.5" r="1.8"/><circle cx="16.5" cy="17.5" r="1.8"/>'
_P["chip"] = '<rect x="6" y="6" width="12" height="12" rx="2"/><rect x="9.5" y="9.5" width="5" height="5"/><path d="M9 3v3M15 3v3M9 18v3M15 18v3M3 9h3M3 15h3M18 9h3M18 15h3"/>'
for _k, _t in (("es", "ES"), ("fr", "FR"), ("de", "DE")):
    _P["l" + _k] = ('<path d="M4 4h16a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2h-9l-5 3.5V18H4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2z"/>'
                    '<text x="12" y="13.6" text-anchor="middle" font-size="7.5" font-weight="800" fill="currentColor" stroke="none" font-family="Arial,sans-serif">%s</text>' % _t)
LOOK = {"spanish": ("les", "#c53030", "#fdecec"), "french": ("lfr", "#3c5ab8", "#edf0fb"), "german": ("lde", "#b7791f", "#fdf5e6"),
        "sat": ("pencil", "#9b2c2c", "#fdf0ec"), "act": ("target", "#dd6b20", "#fff3e8"), "ap": ("cap", "#2c5282", "#ebf1fa"),
        "state": ("flag", "#2f855a", "#ecf8f0"), "ged": ("scroll", "#805ad5", "#f3efff"), "asvab": ("shield", "#4a5568", "#eef0f3"),
        "gcse": ("pencil", "#9b2c2c", "#fdf0ec"), "11-plus": ("target", "#dd6b20", "#fff3e8"), "a-level": ("cap", "#2c5282", "#ebf1fa"),
        "ks2-sats": ("star", "#2f855a", "#ecf8f0"), "history": ("hourglass", "#975a16", "#fbf3e6"),
        "naplan": ("pencil", "#9b2c2c", "#fdf0ec"), "hsc": ("cap", "#2c5282", "#ebf1fa"), "vce": ("scroll", "#805ad5", "#f3efff"),
        "qce": ("target", "#dd6b20", "#fff3e8"), "wace": ("flag", "#2f855a", "#ecf8f0"),
        "psle": ("pencil", "#9b2c2c", "#fdf0ec"), "o-level": ("cap", "#2c5282", "#ebf1fa"),
        "eqao": ("pencil", "#9b2c2c", "#fdf0ec"), "fsa": ("pencil", "#9b2c2c", "#fdf0ec"), "graduation-assessments": ("cap", "#2c5282", "#ebf1fa"),
        "pat": ("pencil", "#9b2c2c", "#fdf0ec"), "diploma-exams": ("scroll", "#805ad5", "#f3efff"),
        "map-growth": ("target", "#2b6cb0", "#ebf4ff"), "i-ready": ("star", "#c05621", "#fff3e8"), "psat": ("cap", "#2b6cb0", "#ebf4ff"), "isee": ("shield", "#2f855a", "#e9f7ef"), "ssat": ("flag", "#b7791f", "#fdf6e3"), "hspt": ("hourglass", "#9b2c2c", "#fdf0ec"),
        "citizenship-test": ("capitol", "#2c7a7b", "#e8f7f7"), "life-in-the-uk-test": ("capitol", "#2c7a7b", "#e8f7f7"), "canadian-citizenship-test": ("capitol", "#2c7a7b", "#e8f7f7"), "australian-citizenship-test": ("capitol", "#2c7a7b", "#e8f7f7"), "examen-civique": ("capitol", "#2c7a7b", "#e8f7f7"), "ccse": ("capitol", "#2c7a7b", "#e8f7f7"), "knm": ("capitol", "#2c7a7b", "#e8f7f7"), "staatsbuergerschaftstest": ("capitol", "#2c7a7b", "#e8f7f7"), "einbuergerungstest": ("capitol", "#2c7a7b", "#e8f7f7"), "comptia": ("chip", "#6b46c1", "#f3efff"), "dmv": ("car", "#2b6cb0", "#ebf4ff"), "teoriproeve": ("car", "#2b6cb0", "#ebf4ff"), "frsc-driving-test": ("car", "#2b6cb0", "#ebf4ff"), "kpp-theory-test": ("car", "#2b6cb0", "#ebf4ff"), "theoriepruefung": ("car", "#2b6cb0", "#ebf4ff"), "rijbewijs": ("car", "#2b6cb0", "#ebf4ff"), "permis-de-conduire": ("car", "#2b6cb0", "#ebf4ff"), "fuehrerscheintest": ("car", "#2b6cb0", "#ebf4ff"), "thi-lai-xe": ("car", "#2b6cb0", "#ebf4ff"), "ujian-sim": ("car", "#2b6cb0", "#ebf4ff"), "ehliyet-sinavi": ("car", "#2b6cb0", "#ebf4ff"), "examen-de-manejo": ("car", "#2b6cb0", "#ebf4ff"), "driving-test": ("car", "#2b6cb0", "#ebf4ff"), "simulado-detran": ("car", "#2b6cb0", "#ebf4ff"), "korkortsteori": ("car", "#2b6cb0", "#ebf4ff"), "teoriprove": ("car", "#2b6cb0", "#ebf4ff"), "theorie-examen": ("car", "#2b6cb0", "#ebf4ff"), "prawo-jazdy": ("car", "#2b6cb0", "#ebf4ff"), "btt": ("car", "#2b6cb0", "#ebf4ff"), "fuehrerschein": ("car", "#2b6cb0", "#ebf4ff"), "code-de-la-route": ("car", "#2b6cb0", "#ebf4ff"), "test-dgt": ("car", "#2b6cb0", "#ebf4ff"), "quiz-patente": ("car", "#2b6cb0", "#ebf4ff"), "driver-theory-test": ("car", "#2b6cb0", "#ebf4ff"), "learners-licence-test": ("car", "#2b6cb0", "#ebf4ff"), "ll-test": ("car", "#2b6cb0", "#ebf4ff"), "lto-exam": ("car", "#2b6cb0", "#ebf4ff"), "road-code-test": ("car", "#2b6cb0", "#ebf4ff"), "theory-test": ("car", "#2b6cb0", "#ebf4ff"), "g1-test": ("car", "#2b6cb0", "#ebf4ff"), "knowledge-test": ("car", "#2b6cb0", "#ebf4ff"), "dkt": ("car", "#2b6cb0", "#ebf4ff")}


def look(slug, k):
    """(icon key, inline style for the coloured box, style for a tile) of a subject"""
    if slug in LOOK:
        i, c, b = LOOK[slug]
        return i, ' style="background:%s"' % c, ' style="--c:%s;--bg:%s"' % (c, b)
    return k, "", ""
