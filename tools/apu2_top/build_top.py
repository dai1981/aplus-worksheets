# -*- coding: utf-8 -*-
"""apu2.com の トップ（index.html）と About（about.html）を 英語と 6 言語で 作る → out/"""
import json, os, re, html
import brand
from top_data import *
import cards

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
SRC_I = open(os.path.join(HERE, "en_index.html"), encoding="utf-8").read()
SRC_A = open(os.path.join(HERE, "en_about.html"), encoding="utf-8").read()
LINE = "https://line.me/ti/g2/bNMNEcyFfTX1-QEg9Jv48UjSb-_U2iFtuk_90g?utm_source=invitation&amp;utm_medium=link_copy&amp;utm_campaign=default"
DISCORD = "https://discord.gg/6sNvy7xpDw"
SITE = "https://www.apu2.com"

# 英語の ページから そのまま 使う 部分
CSS_I = re.search(r"<style>.*?</style>\s*<style id=\"ts-css\">.*?</style>", SRC_I, re.S).group(0)
TS_JS = re.search(r"<script id=\"ts-js\">.*?</script>", SRC_I, re.S).group(0)
CSS_A = re.search(r"<style>.*?</style>", SRC_A, re.S).group(0)
LOGO = re.search(r"<a class=\"brand\".*?</a>", SRC_I, re.S).group(0)
ICO = dict(re.findall(r"<section class=\"lang\" id=\"(\w+)\">.*?<div class=\"ico\" aria-hidden=\"true\">(<svg.*?</svg>)", SRC_I, re.S))
FEAT_SVG = re.findall(r"<div class=\"feat\">(<svg.*?</svg>)", SRC_I, re.S)
DC_SVG = re.search(r"<a class=\"btn-dc\"[^>]*>(<svg.*?</svg>)", SRC_I, re.S).group(1)
CT_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>'
CT_CSS = ".ct{margin:24px 0 0;padding:24px;border-radius:20px;background:#f3f5f9;border:2px solid #475569;display:grid;grid-template-columns:1fr auto;gap:16px;align-items:center}.ct .k{display:inline-block;background:#475569;color:#fff;font-size:12px;font-weight:800;border-radius:999px;padding:3px 10px}.ct h2{margin:8px 0 4px;font-size:22px;color:#1e293b}.ct p{margin:0;color:#3f4a56;font-size:14.5px}.btn-ct{display:inline-flex;align-items:center;gap:8px;background:#475569;color:#fff;font-weight:800;border-radius:12px;padding:12px 20px;white-space:nowrap}.btn-ct svg{width:20px;height:20px}@media (max-width:760px){.ct{grid-template-columns:1fr}}.ct + .dc{margin-top:16px}"
LN_SVG = re.search(r"<a class=\"btn-line\"[^>]*>(<svg.*?</svg>)", SRC_I, re.S).group(1)
ARR = '<svg class="arr" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg>'
assert len(FEAT_SVG) == 4 and set(ICO) == {"japanese", "english", "maths"}
CSS_X = "<style>.mh{font-size:13.5px;color:var(--sub);margin:16px 0 8px;font-weight:800}.mh:first-of-type{margin-top:4px}</style>"
MATH_D = {m[0]: m for m in MATH}


def fr_fix(s):
    """フランス語の : ; ? ! の 前は ノーブレークスペース"""
    return re.sub(r" ([:;?!])", " \\1", s)


def tx(L, d):
    out = {}
    for k, v in d.items():
        if isinstance(v, str):
            v = v.replace("{jw}", n(JW, L)).replace("{ew}", n(EW, L)).replace("{line}", LINE)
            v = v.replace("{nk}", str(NK)).replace("{nc}", str(NC)).replace("{nk1}", str(NK - 1)).replace("{nk2}", str(NK - 2)).replace("{nk3}", str(NK - 3))
            out[k] = fr_fix(v) if L == "fr" else v
        else:
            out[k] = json.loads(json.dumps(v)) if not isinstance(v, (list, tuple)) else tx_list(L, v)
    return out


def tx_list(L, v):
    r = []
    for x in v:
        if isinstance(x, (list, tuple)):
            r.append(tuple(tx(L, {"a": y})["a"] if isinstance(y, str) else y for y in x))
        else:
            r.append(tx(L, {"a": x})["a"])
    return r


def base(L):
    return VAR_BASE.get(L, L)


def pre(L):
    return "/" if L == "en" else "/%s/" % L


def head(L, title, desc, path, ld, css, extra=""):
    canon = SITE + pre(L) + path
    alts = "".join('<link rel="alternate" hreflang="%s" href="%s%s%s">\n' % (HREFLANG[k], SITE, pre(k), path) for k in LANGS + (list(VAR) if path == "" else []))
    alts += '<link rel="alternate" hreflang="x-default" href="%s/%s">\n' % (SITE, path)
    e = html.escape
    return ('<!DOCTYPE html>\n<html lang="%s">\n<head>\n<meta charset="UTF-8">\n' % HREFLANG[L] + extra +
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<title>%s</title>\n<meta name="description" content="%s">\n<link rel="canonical" href="%s">\n' % (e(title, False), e(desc), canon) + alts +
            '<meta property="og:type" content="website">\n<meta property="og:url" content="%s">\n<meta property="og:title" content="%s">\n'
            '<meta property="og:description" content="%s">\n<meta property="og:site_name" content="aplus">\n<meta property="og:locale" content="%s">\n'
            '<meta property="og:image" content="https://www.apu2.com/logo.svg">\n'
            '<meta name="google-adsense-account" content="ca-pub-3234684892462480">\n<link rel="icon" type="image/svg+xml" href="/logo.svg">\n'
            '<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
            '<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;600;800&family=Noto+Sans+JP:wght@500;700&display=swap" rel="stylesheet">\n'
            '<script async src="https://www.googletagmanager.com/gtag/js?id=G-JXYPVC45WC"></script>\n'
            "<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','G-JXYPVC45WC');</script>\n"
            % (canon, e(title), e(desc), LOCALE[L]) +
            '<script type="application/ld+json">%s</script>\n' % json.dumps(ld, ensure_ascii=False) + css + "\n</head>\n")


def header(L, page, t):
    opts = ""
    for k, lab in SEL:
        v = ("/" if k == "en" else "/%s/" % k) + ("" if page == "index.html" or k in VAR else page)
        opts += '<option value="%s" data-l="%s"%s>%s</option>' % (v, k, " selected" if k == L else "", lab)
    sel = ('<select id="langSel" aria-label="%s" onchange="try{localStorage.setItem(\'aplus_lang\',this.options[this.selectedIndex].getAttribute(\'data-l\'))}catch(e){}location.href=this.value">%s</select>'
           % (t["lang"], opts))
    return ('<body>\n<header class="top">\n  <div class="wrap">\n    %s\n    <span class="tr">%s</span>\n  </div>\n</header>\n'
            % (LOGO.replace('href="/"', 'href="%s"' % pre(L), 1), sel))


def footer(L, t, games):
    nav = '<a href="/japanese/">%s</a><a href="/english/">%s</a>' % (t["f_j"], t["f_e"])
    if games:
        nav += '<a href="/game/">%s</a>' % t["f_g"]
    nav += ('<a href="/worksheets/">%s</a><a href="%sabout.html">%s</a><a href="/privacypolicy.html%s">%s</a><a href="/mailform/">%s</a>'
            % (t["f_m"], pre(base(L)), t["f_a"], "" if L == "en" else "?lang=" + base(L), t["f_p"], t["f_c"]))
    langs = "".join('<a href="%s%s" lang="%s">%s</a>' % (pre(k), "" if games is False else "about.html", HREFLANG[k], lab)
                    for k, lab in SEL if k in LANGS and k != base(L))
    return ('<footer>\n  <div class="wrap">\n    <div>&copy; Aplus Inc.</div>\n    <nav>%s</nav>\n    <div class="langs">%s</div>\n  </div>\n</footer>\n'
            % (nav, langs))


def choice(href, b, s, lang=None, c=None, r=None):
    a = ' lang="%s"' % lang if lang else ""
    a += ' data-c="%s"' % c if c else ""
    a += ' data-r="%s"' % html.escape(r) if r else ""
    sl = ""
    return '<a class="choice" href="%s"%s><div><b>%s</b><span>%s</span></div>%s</a>' % (href, a, b, s, ARR)


def math_href(L, c):
    """国ページ（その国の全教科）へ。英語圏は /us/ などのまとめページ"""
    if L == "en" and c in ("us", "uk", "au", "sg"):
        return "/%s/" % c
    if L == "en" and c in ("ca-on", "ca-bc", "ca-ab"):
        return "/ca/"
    return "/worksheets/%s/" % c


def _subj_desc(c):
    """カードの小さな文：算数の学年の範囲 · その国の教科（catalog から自動）"""
    m = MATH_D[c]
    mslug = m[1].rstrip("/").split("/")[-1]
    names = [s["name"] for s in cards.subjects(c) if cards.grades(c, s["slug"]) and s["slug"] not in cards.STATE_SLUGS]
    if c == "us":
        names.append("50 state tests")
    sep = "、" if m[2] in ("zh-Hans", "zh-Hant", "ja") else ", "
    return "%s · %s" % (cards.span(c, mslug), sep.join(names))


SPAN_FIX = {"ca-bc": "Kindergarten – Grade 12", "es": "1.º de Primaria – 2.º de Bachillerato", "mx": "Preescolar – Bachillerato",
            "kr": "유치원 – 고등학교", "cn": "幼儿园大班 – 高三", "se": "Förskoleklass – gymnasiet", "ph": "Grade 1 – Grade 12",
            "nl": "Groep 1–2 – klas 6", "no": "1. trinn – Vg3", "dk": "0. klasse – 3.g"}
MATH_DESC = {c: _subj_desc(c) for c in MATH_D}
for _c, _v in SPAN_FIX.items():
    MATH_DESC[_c] = _v + " · " + MATH_DESC[_c].split(" · ", 1)[1]
SHORT = {c: MATH_DESC[c].split(" · ")[0] for c in OWN["en"]}


def math_cards(L, codes):
    r = ""
    for c in codes:
        m = MATH_D[c]
        la = "" if m[2] == L or (L == "en" and m[2] == "en") else ' lang="%s"' % m[2]
        r += '<a class="choice" href="%s" data-c="%s"%s><div><b>%s%s</b><span%s>%s</span></div>%s</a>' % (
            math_href(L, c), c, ' data-r="%s"' % SHORT[c] if L == "en" and c in SHORT else "", cards.flag(c), CC[L][c], la, html.escape(MATH_DESC[c]), ARR)
    return r


def others(L):
    own = OWN[L]
    return [m[0] for m in MATH if m[0] not in own]


FOR_YOU = """<script>
/* その人の 国の 算数を 先に（ブラウザの 第一言語の 地域 en-US・de-CH など で えらぶ） */
(function(){try{
  var R={us:'us',gb:'uk',uk:'uk',ie:'ie',au:'au',nz:'nz',ca:'ca-on',sg:'sg',my:'my','in':'in',za:'za',ph:'ph',de:'de',at:'at',ch:'ch',fr:'fr',be:'fr',it:'it',es:'es',mx:'mx',br:'br',kr:'kr',cn:'cn',tw:'tw',id:'id',tr:'tr',se:'se',no:'no',dk:'dk',ng:'ng',vn:'vn',nl:'nl',pl:'pl',ar:'ar',th:'th'};
  var L=(navigator.languages||[navigator.language||'']).map(function(x){return String(x).toLowerCase()});
  var c=null;for(var i=0;i<1&&!c;i++){var m=/^[a-z]{2,3}-([a-z]{2})(?:-|$)/.exec(L[i]);if(m)c=m[1]==='be'?(L[i].slice(0,2)==='nl'?'be-vl':'be-fr'):R[m[1]];}
  if(!c)return;
  var a=document.querySelector('#maths .choice[data-c="'+c+'"]');if(!a)return;
  a.classList.add('is-mine');var t=document.createElement('span');t.className='tag mine';t.textContent=%(mine)s;a.appendChild(t);
  var box=a.parentNode;box.insertBefore(a,box.firstChild);%(en)s
}catch(e){}})();
</script>"""
FOR_YOU_EN = """
  if(box!==document.querySelector('#maths .choices'))return;
  var sec=document.getElementById('maths'),f=sec&&sec.parentNode.querySelector('section.lang');if(sec&&f&&f!==sec)f.parentNode.insertBefore(sec,f);
  var p=document.querySelector('#pick a[data-k="ma"]');
  if(p){p.href=a.getAttribute('href');p.classList.add('me');p.querySelector('.pk-t>span').textContent=a.getAttribute('data-r')||'';p.parentNode.insertBefore(p,p.parentNode.firstChild);}"""
FOR_YOU_L = """<script>
/* 国が 2 つ以上あるときは、ブラウザの地域の国を 先に */
(function(){try{
  var R=%(r)s;
  var L=(navigator.languages||[navigator.language||'']).map(function(x){return String(x).toLowerCase()});
  var c=null;for(var i=0;i<1&&!c;i++){var m=/^[a-z]{2,3}-([a-z]{2})(?:-|$)/.exec(L[i]);if(m&&R[m[1]])c=R[m[1]];}
  var a=c&&document.querySelector('#maths .mc[data-c="'+c+'"]');if(a)a.parentNode.insertBefore(a,a.parentNode.querySelector('.mc'));
  if(a)[].forEach.call(document.querySelectorAll('#pick a[data-t]'),function(b){var t=a.querySelector('.wt-'+b.getAttribute('data-t'));if(t)b.href='#'+t.id;});
}catch(e){}})();
</script>"""
REDIRECT = """<script>
/* 初めて来た人は、ブラウザの言語のトップへ。英語を選んだ人・サイト内から来た人はそのまま */
(function(){try{
  var P={'es-es':'/es-es/','es-mx':'/es-mx/','es-ar':'/es-ar/',sv:'/sv/',nl:'/nl/',pl:'/pl/',th:'/th/',ja:'/ja/',vi:'/vi/',id:'/id/',zh:'/zh/',tw:'/tw/',ko:'/ko/',de:'/de/',fr:'/fr/',it:'/it/',es:'/es/',pt:'/pt/',tr:'/tr/',us:'/us/',uk:'/uk/',au:'/au/',ca:'/ca/',sg:'/sg/'},k=null,saved=null;
  try{saved=localStorage.getItem('aplus_lang')}catch(e){}
  if(saved){if(P[saved])k=saved}
  else if(!document.referrer||document.referrer.indexOf(location.host)<0){
    var n=(navigator.languages||[navigator.language||'']).map(function(x){return String(x).toLowerCase()});
    for(var i=0;i<n.length;i++){var a=n[i];if(/^zh-(tw|hk|mo|hant)/.test(a)){k='tw';break}var c=a.slice(0,2);if(c==='in')c='id';if(c==='es'){var e=/^es-(es|mx|ar)/.exec(a);if(e){k='es-'+e[1];break}}if(c==='en'){var r=/^en-(us|gb|au|ca|sg)/.exec(a);if(r)k={us:'us',gb:'uk',au:'au',ca:'ca',sg:'sg'}[r[1]];break}if(P[c]){k=c;break}}
  }
  if(k)location.replace(P[k]+location.search+location.hash);
}catch(e){}})();
</script>
"""


def org():
    return {"@type": "Organization", "@id": SITE + "/#org", "name": "Aplus Inc.", "alternateName": ["えいぷら Aplus", "aplus"],
            "url": SITE + "/", "logo": SITE + "/logo.svg", "sameAs": ["https://www.eigo-duke.com/", "https://www.eigo-duke.com/aplus/"],
            "award": "Japan e-Learning Award 2024, English Education Special Prize"}


def jdict(L):
    L = base(L)
    if L in ("vi", "zh", "tw", "ko", "id"):
        return "/japanese/%s/word/" % L
    return "/japanese/%s/word/" % L if L in DICT_J else ("/japanese/en/word/" if L in ("it", "tr", "sv", "nl", "pl", "nb", "da") else "/japanese/")


def edict(L):
    L = base(L)
    if L == "zh":   # 中国語（簡体字）は英語辞書がない。コースのページへ
        return "/english/zh/"
    if L in ("vi", "tw", "ko", "id"):
        return "/english/%s/word/" % L
    return "/english/%s/word/" % L if L in DICT_E else "/english/"

# 古いトップにあった JLPT の級・英語コース・ゲームへのリンク（vi id zh tw ko）
LV_J = {"vi": ("vi", ["Từ cơ bản và câu ngắn", "Tiếng Nhật hằng ngày", "Trung cấp", "Trung cao cấp", "Cao cấp"]),
        "id": ("id", ["Kata dasar dan kalimat pendek", "Bahasa Jepang sehari-hari", "Menengah", "Menengah atas", "Mahir"]),
        "zh": ("zh", ["基础词汇和短句", "日常日语", "中级", "中高级", "高级"]),
        "tw": ("zh", ["基礎詞彙和短句", "日常日語", "中級", "中高階", "高階"]),
        "ko": ("ko", ["기초 단어와 짧은 문장", "일상 일본어", "중급", "중상급", "고급"])}
LV_E = {"vi": ["Từ vựng IELTS", "Từ vựng TOEFL", "Từ đồng nghĩa theo mức điểm", "Đọc hiểu học thuật"],
        "zh": ["IELTS 词汇", "TOEFL 词汇", "按分数段的同义词", "学术阅读"],
        "tw": ["IELTS 詞彙", "TOEFL 詞彙", "按分數段的同義詞", "學術閱讀"],
        "ko": ["IELTS 단어", "TOEFL 단어", "점수대별 동의어", "학술 독해"]}
GAME = {"vi": ("vi", "Trò chơi", "Tangoda: gõ phím nhớ hiragana"), "id": ("id", "Permainan", "Tangoda: mengetik hiragana"),
        "zh": ("zh-Hans", "游戏", "单词打：平假名打字"), "tw": ("zh-Hant", "遊戲", "單語打：平假名打字"), "ko": ("ko", "게임", "단어타: 히라가나 타자")}
CSS_LV = "<style>.lvls{display:grid;grid-template-columns:repeat(5,1fr);gap:10px;margin-bottom:12px}.lvl{display:flex;flex-direction:column;gap:2px;padding:14px 12px;border:1px solid var(--line);border-radius:14px;background:#fff}.lvl:hover{border-color:var(--green);box-shadow:0 6px 16px rgba(0,102,51,.12)}.lvl b{font-size:22px;color:var(--green);line-height:1.2}.lvl span{font-size:12.5px;color:var(--sub)}@media (max-width:760px){.lvls{grid-template-columns:repeat(3,1fr)}}@media (max-width:420px){.lvls{grid-template-columns:repeat(2,1fr)}}</style>"


def lvls(items):
    return '<div class="lvls">%s</div>' % "".join('<a class="lvl" href="%s"><b>%s</b><span>%s</span></a>' % x for x in items)


# 教科ぜんぶの 学習単（見出し・ヒーローのボタン名）：算数だけでなく その国の全教科を出す
WSL = {"ko": ("학습지", "학습지"), "zh": ("练习题", "练习题"), "tw": ("學習單", "學習單"), "vi": ("Phiếu bài tập", "Bài tập"),
       "id": ("Lembar kerja", "Lembar kerja"), "de": ("Arbeitsblätter", "Arbeitsblätter"), "fr": ("Fiches d’exercices", "Fiches"),
       "it": ("Schede didattiche", "Schede"), "es": ("Fichas", "Fichas"), "pt": ("Atividades", "Atividades"),
       "tr": ("Çalışma kâğıtları", "Çalışma kâğıtları"), "sv": ("Arbetsblad", "Arbetsblad"), "nl": ("Werkbladen", "Werkbladen"),
       "pl": ("Karty pracy", "Karty pracy"), "th": ("ใบงาน", "ใบงาน"),
       "nb": ("Arbeidsark", "Arbeidsark"), "da": ("Arbejdsark", "Arbejdsark")}
WSL = {k: (QUIZ_WS.get(k, v[0]), v[1]) for k, v in WSL.items()}   # 見出しは「クイズとプリント」
for _v in VAR:
    WSL[_v] = WSL[base(_v)]
    cards.TOPICS[_v] = cards.TOPICS[base(_v)]


CSS_TS = ("<style>.card .ts{margin:4px 0 18px;max-width:none}.card .ts-tabs button{color:var(--green-d);background:#eef3ef;border-color:var(--line)}"
          ".card .ts-tabs button.on{background:var(--green);color:#fff;border-color:var(--green)}.card .ts-tabs button.on small{color:#fff;opacity:.85}"
          ".card .ts-box{border:1.5px solid var(--green);box-shadow:none}.card .ts-all{color:var(--green)}.mlead{margin:18px 0 0}.choice b .fl{margin-right:9px}.choice div>span{display:-webkit-box!important;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}.fl{width:24px;height:18px;border-radius:3px;box-shadow:0 0 0 1px rgba(0,0,0,.14);object-fit:cover;vertical-align:-3px}#maths .head+.mh{margin-top:16px}</style>")


def build_index(L):
    t = tx(L, T[L])
    # ---- ld+json
    items = [(t["ld_j"], SITE + ("/japanese/" if L == "en" else jdict(L))), (t["ld_e"], SITE + ("/english/" if L == "en" else edict(L)))]
    mitems = [("%s · %s" % (t["ld_m"], CC[L][c]), SITE + math_href(L, c)) for c in OWN[L]]
    items = (mitems + items) if L != "en" else (items + mitems)
    if L == "ja":
        items = [(b, u) for b, sub, u in JA_SUBJ]
    graph = []
    if L == "en":
        graph.append({"@type": "WebSite", "name": "aplus", "url": SITE + "/", "inLanguage": "en", "publisher": {"@id": SITE + "/#org"}})
    graph += [{"@type": "WebPage", "name": t["title"], "url": SITE + pre(L), "inLanguage": HREFLANG[L], "description": t["desc"], "publisher": {"@id": SITE + "/#org"}},
              org(),
              {"@type": "ItemList", "name": t["ld_list"], "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": a, "url": b} for i, (a, b) in enumerate(items)]},
              {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]}]
    ld = {"@context": "https://schema.org", "@graph": graph}
    extra = '<meta name="p:domain_verify" content="e37548685e3ef4a809ffe9ee5c966e11"/>\n' + REDIRECT if L == "en" else ""
    h = head(L, t["title"], t["desc"], "", ld, CSS_I + "\n<style>" + CT_CSS + "</style>\n" + CSS_TS + "\n" + CSS_X + "\n" + cards.CSS_PK + "\n" + cards.CSS_HERO + ("\n" + CSS_LV if L in LV_J else "") + ("\n" + cards.CSS_G + "\n" + cards.CSS_T if L != "en" else ""), extra)
    h += header(L, "index.html", t)
    # ---- hero
    h += '\n<div class="hero"><div class="wrap">\n  <h1>%s</h1>\n' % t["h1"]
    jsearch = ""  # 日本語辞書の検索は 下の 日本語の節へ（自作の教科を前に）
    if L in DICT_J:
        tabs = ('<button type="button" role="tab" class="on" aria-selected="true" data-d="j" data-v="20261109a" data-ph="%s" data-all="%s">%s<small>%s</small></button>'
                % (html.escape(t["s_jph"]), html.escape(t["s_all"].replace("›", "&rsaquo;")), t["s_j"], t["s_words"].replace("{n}", n(JW, L))))
        if L in DICT_E:
            tabs += ('<button type="button" role="tab" data-d="e" data-v="20261016b" data-ph="%s" data-all="%s">%s<small>%s</small></button>'
                     % (html.escape(t["s_eph"]), html.escape(t["s_all"].replace("›", "&rsaquo;")), t["s_e"], t["s_words"].replace("{n}", n(EW, L))))
        jsearch = ('  <form class="ts" data-lang="%s" data-empty="%s" role="search"><div class="ts-tabs" role="tablist">%s</div><div class="ts-box"><input type="search" name="q" placeholder="%s" aria-label="%s"><button type="submit">%s</button></div><a class="ts-all" href="%s">%s</a></form>\n'
              % (base(L), html.escape(t["s_empty"]), tabs, html.escape(t["s_jph"]), html.escape(t["s_jph"]), t["s_btn"], jdict(L), t["s_all"].replace("›", "&rsaquo;")))
    pj = cards.pbtn("#japanese", "kana", "pk-ja", t["p_j"], "JLPT N5–N1", ' data-k="ja"')
    pe = cards.pbtn("#english", "english", "pk-en", t["p_e"], "IELTS · TOEFL", ' data-k="en"')
    pm = cards.pbtn("#maths", "sheet" if L != "en" else "math", "pk-ma", t["p_m"], t["p_my"], ' data-k="ma"')
    order = t.get("order", "mej")
    order = "".join(k for k in "mej" if k in order)  # 自作の教科 → 英語 → 日本語
    if L != "en":
        # その言語の内容がある教科だけ
        has_e = bool(L in LV_E or t.get("e_c") or t["e_dict"] or t.get("e_more"))
        order = "".join(k for k in order if (k != "m" or OWN.get(L)) and (k != "e" or has_e))
        if OWN.get(L):
            pm = pm.replace('<span>%s</span>' % t["p_my"], '<span>%s</span>' % " · ".join(CC[L][c] for c in OWN[L]))
            if L in WSL:
                pm = pm.replace('<b>%s</b>' % t["p_m"], '<b>%s</b>' % WSL[L][1])
    pc = ""
    if L != "en" and OWN.get(L) and "m" in order:
        # 理科・英語・情報の教科があれば、学習帳の となりに ボタン（下の教科タイルへ）
        _cc = OWN[L][0]
        for _k in ("science", "english", "computing", "exam"):
            for _s in cards.subjects(_cc):
                if cards.kind(_s["slug"]) == _k and cards.count(_cc, _s["slug"]):
                    pc += cards.pbtn("#s-%s-%s" % (_cc, _s["slug"]), _k, "pk-" + _k, html.escape(_s["name"]),
                                     cards.tl(L, cards.count(_cc, _s["slug"])), ' data-k="%s" data-t="%s"' % ({"science": "sc", "english": "ew", "computing": "cs", "exam": "ex"}[_k], _k))
                    break
    if L == "ja":
        pk = "".join('<a href="%s"><small>%s</small><b>%s</b><span>%s</span></a>' % (u, "英語漬け.com", b, sub) for b, sub, u in JA_SUBJ[:4])
        h += '</div></div>\n<main class="wrap">\n'
        h += ('<section class="lang" id="subjects"><div class="card">\n  <div class="head"><div class="ico" aria-hidden="true">%s</div><h2>%s</h2></div>\n  <p class="lead">%s</p>'
              '<div class="sgrid">%s</div><h3 class="gsub">%s</h3><div class="sgrid">%s</div>\n</div></section>\n'
              % (ICO["maths"], t["s_h"], t["s_lead"],
                 "".join('<a class="scard" href="%s"><b>%s</b><span>%s</span></a>' % (u, b, sub) for b, sub, u in JA_SUBJ),
                 "一覧から探す", "".join('<a class="scard" href="%s"><b>%s</b><span>%s</span></a>' % (u, b, sub) for b, sub, u in JA_ALL)))
        order = ""
    else:
        h += '  <div class="pick" id="pick">%s</div>\n</div></div>\n<main class="wrap">\n' % "".join({"j": pj, "e": pe, "m": pm + pc}[k] for k in order)
    # ---- sections
    sj = '<section class="lang" id="japanese"><div class="card">\n  <div class="head"><div class="ico" aria-hidden="true">%s</div><h2>%s</h2></div>\n  <p class="lead">%s</p>%s%s<div class="choices">' % (ICO["japanese"], t["j_h"], t["j_lead"], jsearch,
        lvls([("/japanese/%s/jlpt/n%dindex.html" % (LV_J[L][0], 5 - i), "N%d" % (5 - i), LV_J[L][1][i]) for i in range(5)]) if L in LV_J else "")
    if L == "en":
        sj += (choice("/japanese/vi/", "Tiếng Việt", "Học tiếng Nhật", "vi") + choice("/japanese/id/", "Bahasa Indonesia", "Belajar bahasa Jepang", "id")
               + choice("/japanese/zh/", "简体中文", "学日语", "zh-Hans") + choice("/japanese/ko/", "한국어", "일본어 공부", "ko"))
    if t.get("j_c"):
        sj += choice("/japanese/%s/" % base(L), t["j_c"], t["j_c_s"])
    sj += choice(jdict(L) if L != "en" else "/japanese/en/word/", t["j_dict"], t["j_dict_s"])
    if L in GAME:
        sj += choice("/game/?lang=%s" % GAME[L][0], GAME[L][1], GAME[L][2])
    if L == "en":
        sj += choice("/japanese/", t["j_all"], t["j_all_s"])
    sj += "</div>\n</div></section>\n"
    se = '<section class="lang" id="english"><div class="card">\n  <div class="head"><div class="ico" aria-hidden="true">%s</div><h2>%s</h2></div>\n  <p class="lead">%s</p>%s<div class="choices">' % (ICO["english"], t["e_h"], t["e_lead"],
        lvls([("/english/%s/%s" % (L, p), b, LV_E[L][i]) for i, (p, b) in enumerate([("ielts/", "IELTS"), ("toefl/", "TOEFL"), ("syn/syn1.html", "SYN"), ("reading/", "READ")])]) if L in LV_E else "")
    if L == "en":
        se += (choice("https://www.eigo-duke.com/", "日本語", "英語漬け.com で英語を学ぶ", "ja") + choice("/english/vi/", "Tiếng Việt", "Học tiếng Anh · IELTS, TOEFL", "vi")
               + choice("/english/zh/", "简体中文", "学英语 · IELTS、TOEFL", "zh-Hans") + choice("/english/tw/", "繁體中文", "學英語 · IELTS、TOEFL", "zh-Hant")
               + choice("/english/ko/", "한국어", "영어 공부 · IELTS, TOEFL", "ko"))
    for href, b, sub in t.get("e_more", []):
        se += choice(href, b, sub)
    if t.get("e_c"):
        se += choice("/english/%s/" % base(L), t["e_c"], t["e_c_s"])
    if t["e_dict"]:
        se += choice(edict(L), t["e_dict"], t["e_dict_s"])
    if L == "en":
        se += choice("/english/", t["e_all"], t["e_all_s"])
    se += "</div>\n</div></section>\n"
    sm = ('<section class="lang" id="maths"><div class="card">\n  <div class="head"><div class="ico" aria-hidden="true">%s</div><h2>%s<small>%s</small></h2></div>\n'
          '%s<h3 class="mh">%s</h3><div class="choices">%s</div>\n  <p class="lead mlead">%s</p>\n</div></section>\n'
          % (ICO["maths"], t["m_h"], t["m_sub"],
             '<h3 class="mh">%s</h3><div class="choices">%s</div>' % (t["m_own"], math_cards(L, OWN[L])) if OWN[L] and t["m_own"] else "",
             t["m_oth"], math_cards(L, others(L)), t["m_lead"]))
    if L != "en" and OWN.get(L):
        # その国の算数・数学を 学年の一覧で
        # その国の 全教科を、アイコンつきの大きなタイル＋学年ボタンで（ほかの国は出さない）
        blocks = ""
        for c in OWN[L]:
            _, _, cc, subj = MATH_D[c][1].rstrip("/").split("/")
            std = [x for x in cards.CAT["countries"] if x["code"] == cc][0]["standard"]
            blocks += ('<div class="mc" data-c="%s">%s%s</div>'
                       % (c, cards.cty_head(CC[L][c], std, c) if len(OWN[L]) > 1 or L == "pt" else "", cards.tiles(cc, L)))
        sm = ('<section class="lang" id="maths"><div class="card">\n  <div class="head"><div class="ico" aria-hidden="true">%s</div><h2>%s<small>%s</small></h2></div>\n%s\n</div></section>\n'
              % (ICO["maths"], WSL[L][0] if L in WSL else t["m_h"], t["m_sub"], blocks))
    h += "".join({"j": sj, "e": se, "m": sm}[k] for k in order)
    # ---- feats, faq, community
    h += '\n  <div class="feats">' + "".join('<div class="feat">%s<b>%s</b><span>%s</span></div>' % (FEAT_SVG[i], b, s) for i, (b, s) in enumerate(t["feats"])) + "</div>\n"
    h += '  <section class="faq"><h2>%s</h2>%s</section>\n' % (t["faq_h"], "".join("<details><summary>%s</summary><p>%s</p></details>" % qa for qa in t["faq"]))
    h += ('<div class="ct"><div><span class="k">%s</span><h2>%s</h2><p>%s</p></div>\n    <a class="btn-ct" href="/mailform/">%s%s</a></div>\n'
          % (t["ct_k"], t["ct_h"], t["ct_p"], CT_SVG, t["ct_b"]))
    h += ('<div class="dc"><div><span class="k">%s</span><h2>%s</h2><p>%s</p></div>\n    <a class="btn-dc" href="%s" target="_blank" rel="noopener">%s%s</a></div>\n'
          % (t["dc_k"], t["dc_h"], t["dc_p"], DISCORD, DC_SVG, t["dc_b"]))
    h += ('<div class="line"><div><span class="k">%s</span><h2>%s</h2><p>%s</p></div>\n    <a class="btn-line" href="%s" target="_blank" rel="noopener">%s%s</a></div>\n'
          % (t["ln_k"], t["ln_h"], t["ln_p"], LINE, LN_SVG, t["ln_b"]))
    h += '  <p class="more">%s</p>\n</main>\n' % t["more"]
    h += footer(L, t, False)
    if L == "en":
        h += FOR_YOU % {"mine": json.dumps(t["mine"], ensure_ascii=False), "en": FOR_YOU_EN} + "\n"
    elif len(OWN.get(L, [])) > 1:
        rg = {"de": "de", "at": "at", "ch": "ch", "es": "es", "mx": "mx", "ar": "ar", "fr": "fr", "nl": "nl", "be": "be-vl" if L == "nl" else "be-fr"}
        h += FOR_YOU_L.replace("%(r)s", json.dumps({k: v for k, v in rg.items() if v in OWN[L]}, separators=(",", ":"))) + "\n"
    if L in DICT_J:
        h += TS_JS + "\n"
    return h + "</body>\n</html>\n"


def build_about(L):
    t = tx(L, T[L])
    a = tx(L, A[L])
    cjk = L in ("ja", "zh", "tw")
    sep = "\u00a0: " if L == "fr" else "：" if cjk else ": "
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "AboutPage", "name": a["title"].split(" | ")[0], "url": SITE + pre(L) + "about.html", "inLanguage": HREFLANG[L], "description": a["desc"], "about": {"@id": SITE + "/#org"}},
        dict(org(), contactPoint={"@type": "ContactPoint", "contactType": "customer support", "url": SITE + "/mailform/",
                                   "availableLanguage": ["en", "ja", "vi", "id", "zh", "ko", "th", "es", "pt", "fr", "de", "ru", "ar", "it", "tr"]})]}
    h = head(L, a["title"], a["desc"], "about.html", ld, CSS_A)
    h += header(L, "about.html", t)
    jd, ed, co, mw, gm = a["jd"], a["ed"], a["co"], a["mw"], a["gm"]
    links = ("、" if cjk else ", ").join('<a href="%s">%s</a>' % (math_href(L, c), CC[L][c]) for c in (OWN.get(L) if L != "en" else OWN[L] + others(L)))
    if not links:  # その言語の国がないときは 国の一覧を出さない
        mw = (mw[0], mw[1].rstrip(":： "), mw[2])
    li = ['<li><b><a href="%s">%s</a></b>%s%s</li>' % (jdict(L) if L not in ("en", "ja") else "/japanese/", jd[0], sep, jd[1]),
          '<li><b><a href="%s">%s</a></b>%s%s</li>' % (edict(L) if L != "en" else "/english/", ed[0], sep, ed[1]) if ed[0] else "",
          '<li><b>%s</b>%s%s</li>' % (co[0], sep, co[1]),
          ('<li><b><a href="/worksheets/">%s</a></b>%s%s%s。%s</li>' % (mw[0], sep, mw[1], "（%s）" % links if links else "", mw[2])) if cjk else
          '<li><b><a href="/worksheets/">%s</a></b>%s%s%s. %s</li>' % (mw[0], sep, mw[1], " " + links if links else "", mw[2]),
          '<li><b><a href="/game/">%s</a></b>%s%s</li>' % (gm[0], sep, gm[1])]
    if L in NEW:
        li = [li[3], li[0], li[1], li[2], li[4]]
    body = '<h1>%s</h1><p class="lead2">%s</p>\n' % (a["h1"], a["lead"])
    body += '<div class="stats3">' + "".join('<div class="s3"><b>%s</b><span>%s</span></div>' % x for x in a["stats"]) + "</div>\n"
    body += "<h2>%s</h2><ul>%s</ul>\n" % (a["h_what"], "".join(li))
    body += "<h2>%s</h2><ul>%s</ul>\n" % (a["h_you"], "".join(("<li><b>%s</b>%s</li>" if cjk else "<li><b>%s</b> %s</li>") % x for x in a["you"]))
    body += "<h2>%s</h2><p>%s</p>\n<h2>%s</h2><p>%s</p>\n" % (a["h_exp"], a["exp"], a["h_mis"], a["mis"])
    body += '<h2>%s</h2>\n<p><a class="btn2" href="%s">%s</a></p>\n' % (a["h_start"], pre(L), a["start"].replace("›", "&rsaquo;"))
    body += "<h2>%s</h2><table>%s</table>\n" % (a["h_op"], "".join("<tr><th>%s</th><td>%s</td></tr>" % x for x in a["op"]))
    body += ('<p style="margin-top:16px;font-size:13px"><a href="/privacypolicy.html%s">%s</a> · <a href="https://www.eigo-duke.com/aplus/" target="_blank" rel="noopener">%s</a></p>\n'
             % ("" if L == "en" else "?lang=" + L, a["pp"], a["corp"]))
    h += '\n<main class="ab"><article>\n' + body + "</article></main>\n"
    h += footer(L, t, True)
    return h + "</body>\n</html>\n"


if __name__ == "__main__":
    for L in LANGS:
        d = OUT if L == "en" else os.path.join(OUT, L)
        os.makedirs(d, exist_ok=True)
        if True:
            open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(brand.fix(build_index(L)))
        open(os.path.join(d, "about.html"), "w", encoding="utf-8").write(brand.fix(build_about(L)))
    for L in VAR:
        d = os.path.join(OUT, L)
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(brand.fix(build_index(L)))
    print("ok")
