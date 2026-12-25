# -*- coding: utf-8 -*-
"""英語圏の国別トップ（/us/ /uk/ /au/ /ca/ /sg/）：その国の全教科を学年の一覧で。
もとのページ（cc_src/）の head・header・footer はそのまま、中身だけ作り直す → out/{国}/index.html"""
import os, re, json, html
import brand
import cards

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = "https://www.apu2.com"
ICO_M = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="2" width="16" height="20" rx="2"/><path d="M8 7h3M9.5 5.5v3M13 7h3M8 12.5l3 3M11 12.5l-3 3M13 14h3"/></svg>'
ICO_S = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 2h6M10 2v6.5L4.5 18.5A2 2 0 0 0 6.3 21.5h11.4a2 2 0 0 0 1.8-3L14 8.5V2"/><path d="M7 15h10"/></svg>'
FREE = ("A short lesson with worked examples and common mistakes, 100 practice questions in 10 sets from easy to hard, "
        "instant answers with explanations, and a 4-page printable PDF with an answer key.")

# 国ごと：教科（id, 見出し, 説明, [(サブ見出し, 国コード, 教科, 基準)]）
C = {
 "us": dict(
  title="Free Math, ELA, Science and Computer Science Quizzes & Worksheets, Kindergarten to High School | aplus",
  desc="Free math, English language arts, science and computer science worksheets from Kindergarten to high school, matched to Common Core, TEKS, NGSS and the CSTA standards: Algebra 1 to Precalculus, Biology, Chemistry, Physics and AP Computer Science. Each topic has a short lesson, 100 questions with answers and a printable PDF. No sign-up.",
  h1="Free worksheets<br><em>for every grade.</em>",
  hp="Matched to Common Core, TEKS and NGSS. A short lesson, 100 practice questions and a printable PDF for every topic.",
  locale="en-US", subj=[
   ("math", "Math worksheets by grade", "Pick a grade, then a topic. Read the lesson, practice online and print the worksheet.",
    [("Common Core", "us", "math", "Common Core State Standards"), ("Texas", "us-tx", "math", "TEKS")]),
   ("science", "Science worksheets by grade", "Short lessons with diagrams, 100 practice questions and a printable worksheet for every topic.",
    [("NGSS", "us", "science", "Next Generation Science Standards")])],
  faq=[("Are these worksheets free?", "Yes. Every lesson, quiz and printable PDF is free. No sign-up or email is needed."),
       ("Which standards do they follow?", "Math and English language arts follow the Common Core State Standards, with a separate set for Texas (TEKS). Science follows the Next Generation Science Standards (NGSS), and computer science follows the CSTA K–12 standards and the AP course descriptions. The standard is shown on every topic page."),
       ("Do you have high school courses?", "Yes. Math has Algebra 1, Geometry, Algebra 2 and Precalculus. Science has Biology, Chemistry, Physics and Earth and Space Science. ELA goes up to Grades 11–12, and computer science has AP Computer Science Principles and AP Computer Science A."),
       ("What does each topic include?", FREE),
       ("Which grade should my child start with?", "Start with your child's current grade. If it feels hard, go back one grade for a quick review."),
       ("Can teachers use them in class?", "Yes. You can print and copy the worksheets for home and classroom use.")]),
 "uk": dict(
  title="Free Maths, English, Science and Computing Quizzes & Worksheets, Year 1 to Year 13 (GCSE, A Level) | aplus",
  desc="Free maths, English, science and computing worksheets for Year 1 to Year 13, matched to the National Curriculum in England, with KS2 SATs (SPaG), GCSE and A level practice. Each topic has a short lesson, 100 questions with answers and a printable A4 PDF. No sign-up.",
  h1="Free worksheets<br><em>for every year.</em>",
  hp="Matched to the National Curriculum, GCSE and A level. A short lesson, 100 practice questions and a printable A4 PDF for every topic.",
  locale="en-GB", subj=[
   ("maths", "Maths worksheets by year", "Pick a year, then a topic. Read the lesson, practise online and print the worksheet.",
    [("", "uk", "maths", "National Curriculum, GCSE and A level")]),
   ("science", "Science worksheets by year", "Short lessons with diagrams, 100 practice questions and a printable worksheet for every topic.",
    [("", "uk", "science", "National Curriculum, GCSE and A level")])],
  faq=[("Are these worksheets free?", "Yes. Every lesson, quiz and printable PDF is free. No sign-up or email is needed."),
       ("Do they match the National Curriculum in England?", "Yes. Years 1–9 follow the National Curriculum, Years 10–11 the GCSE subject content and Years 12–13 the A level subject content."),
       ("Do they help with SATs, GCSE and A level?", "Yes. Year 6 covers the KS2 SATs skills, including grammar, punctuation and spelling. Years 10–11 cover GCSE Maths, English Language, Combined Science and Computer Science, and Years 12–13 cover A level Maths, Biology, Chemistry, Physics and Computer Science."),
       ("What does each topic include?", FREE),
       ("Which year should my child start with?", "Start with your child's current year. If it feels hard, go back one year for a quick review."),
       ("Can teachers use them in class?", "Yes. You can print and copy the worksheets for home and classroom use.")]),
 "au": dict(
  title="Free Maths, English, Science and Digital Technologies Quizzes & Worksheets, Foundation to Year 12 | aplus",
  desc="Free maths, English, science and Digital Technologies worksheets matched to the Australian Curriculum v9.0, from Foundation to Year 12, with NAPLAN practice. Each topic has a short lesson, 100 questions with answers and a printable A4 PDF. No sign-up.",
  h1="Free worksheets<br><em>for every year.</em>",
  hp="Matched to the Australian Curriculum v9.0. A short lesson, 100 practice questions and a printable A4 PDF for every topic.",
  locale="en-AU", subj=[
   ("maths", "Maths worksheets by year", "Pick a year, then a topic. Read the lesson, practise online and print the worksheet.",
    [("", "au", "maths", "Australian Curriculum v9.0")]),
   ("science", "Science worksheets by year", "Short lessons with diagrams, 100 practice questions and a printable worksheet for every topic.",
    [("", "au", "science", "Australian Curriculum v9.0")])],
  faq=[("Are these worksheets free?", "Yes. Every lesson, quiz and printable PDF is free. No sign-up or email is needed."),
       ("Do they match the Australian Curriculum?", "Yes. Each topic follows one part of the Australian Curriculum v9.0, and the content description code is shown on the page. Years 11–12 follow the senior secondary courses: Mathematical Methods, Specialist Mathematics, English, Biology, Chemistry, Physics and Earth and Environmental Science."),
       ("Do they help with NAPLAN?", "Yes. Year 3 and Year 5 are NAPLAN years, and every maths topic ends with word problems like the ones in the numeracy test."),
       ("What does each topic include?", FREE),
       ("Which year should my child start with?", "Start with your child's current year. If it feels hard, go back one year for a quick review."),
       ("Can teachers use them in class?", "Yes. You can print and copy the worksheets for home and classroom use.")]),
 "ca": dict(
  title="Free Math, Language, Science and Computer Science Quizzes & Worksheets for Canada: Ontario, BC and Alberta | aplus",
  desc="Free math, language and English, science and computer science worksheets matched to the Ontario, British Columbia and Alberta curricula, from Kindergarten to Grade 12. Each topic has a short lesson, 100 questions with answers and a printable PDF. No sign-up.",
  h1="Free worksheets<br><em>for your province and grade.</em>",
  hp="Matched to the Ontario, BC and Alberta curricula. A short lesson, 100 practice questions and a printable PDF for every topic.",
  locale="en-CA", subj=[
   ("math", "Math worksheets by grade", "Pick your province and grade, then a topic. Read the lesson, practise online and print the worksheet.",
    [("Ontario", "ca-on", "math", "Ontario Curriculum"), ("British Columbia", "ca-bc", "math", "BC Curriculum"), ("Alberta", "ca-ab", "math", "Alberta Curriculum")]),
   ("science", "Science worksheets by grade", "Short lessons with diagrams, 100 practice questions and a printable worksheet for every topic.",
    [("Ontario", "ca-on", "science", "Ontario Curriculum"), ("British Columbia", "ca-bc", "science", "BC Curriculum")])],
  faq=[("Are these worksheets free?", "Yes. Every lesson, quiz and printable PDF is free. No sign-up or email is needed."),
       ("Do they match the Ontario, BC and Alberta curricula?", "Yes. Ontario topics follow the Ontario Curriculum, BC topics follow BC's Curriculum, and Alberta math topics follow the Alberta math curriculum. The expectation or learning standard is shown on each page."),
       ("My province is not Ontario, BC or Alberta. Can I still use them?", "Yes. Most topics are taught in the same grade across Canada. Pick the grade your child is in, or the topic name you need."),
       ("What does each topic include?", FREE),
       ("Which grade should my child start with?", "Start with your child's current grade. If it feels hard, go back one grade for a quick review."),
       ("Can teachers use them in class?", "Yes. You can print and copy the worksheets for home and classroom use.")]),
 "sg": dict(
  title="Free Maths, English, Science and Computing Quizzes & Worksheets, Primary 1 to JC 2 (PSLE, O-Level) | aplus",
  desc="Free maths, English, science and computing worksheets for Primary 1 to JC 2, matched to the Singapore MOE syllabus, with PSLE, O-Level and A-Level practice. Each topic has a short lesson, 100 questions with answers and a printable PDF. No sign-up.",
  h1="Free worksheets<br><em>for your level.</em>",
  hp="Matched to the MOE syllabus. A short lesson, 100 practice questions and a printable PDF for every topic.",
  locale="en-SG", subj=[
   ("maths", "Maths worksheets by level", "Pick a level, then a topic. Read the lesson, practise online and print the worksheet.",
    [("", "sg", "maths", "MOE syllabus")]),
   ("science", "Science worksheets by level", "Short lessons with diagrams, 100 practice questions and a printable worksheet for every topic.",
    [("", "sg", "science", "MOE syllabus")])],
  faq=[("Are these worksheets free?", "Yes. Every lesson, quiz and printable PDF is free. No sign-up or email is needed."),
       ("Do they match the MOE syllabus?", "Yes. Maths follows the MOE primary, O-Level and H2 Mathematics syllabuses, English follows the English Language Syllabus 2020 and the H1 General Paper, science follows the primary science, lower secondary science and O-Level Physics, Chemistry and Biology syllabuses, and computing follows G3 Computing (K349, formerly O-Level 7155)."),
       ("Do they help with PSLE and O-Level?", "Yes. Primary 5 and 6 cover the skills tested in the PSLE, and Secondary 3 and 4 cover the O-Level syllabuses. Every topic ends with word problems."),
       ("What does each topic include?", FREE),
       ("Which level should my child start with?", "Start with your child's current level. If it feels hard, go back one level for a quick review."),
       ("Can teachers use them in class?", "Yes. You can print and copy the worksheets for home and classroom use.")]),
}



GENRES = [("school", "School subjects"), ("lang", "World languages"), ("exam", "Exam prep"), ("state", "State tests"), ("adult", "Adult and career tests")]
ADULT = ("ged", "asvab", "comptia", "citizenship-test", "life-in-the-uk-test", "canadian-citizenship-test", "australian-citizenship-test", "dmv", "btt", "kpp-theory-test", "theory-test", "g1-test", "knowledge-test", "dkt", "ll-test", "lto-exam", "road-code-test", "driver-theory-test", "learners-licence-test", "dtz", "goethe-zertifikat-b1")
CSS_GENRE = ("<style>.pick .pk-h{grid-column:1/-1;margin:10px 0 -2px;font-size:13px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:#ffd84d}"
             ".pick .pk-h:first-child{margin-top:0}.wt-gh{margin:22px 0 10px;font-size:18px}.wt-gh:first-of-type{margin-top:6px}</style>")


def genre(slug):
    if slug in ADULT:
        return "adult"
    if slug in ("spanish", "french", "german"):
        return "lang"
    if slug in cards.STATE_SLUGS:
        return "state"
    if cards.kind(slug) == "exam":
        return "exam"
    return "school"


def build(c):
    d = C[c]
    s = open(os.path.join(HERE, "cc_src", c + ".html"), encoding="utf-8").read()
    e = html.escape
    s = re.sub(r"<title>.*?</title>", "<title>%s</title>" % e(d["title"], False), s, count=1)
    s = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + e(d["desc"]), s, count=1)
    s = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + e(d["title"]), s, count=1)
    s = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + e(d["desc"]), s, count=1)
    # 本文：その国の全教科を、アイコンつきの大きなタイル＋学年ボタンで
    ccs = []
    for sid, h2, lead, parts in d["subj"]:
        for sub, cc, subj, std in parts:
            if cc not in ccs:
                ccs.append(cc)
    LBL = {"us": "Common Core · NGSS · CSTA", "us-tx": "Texas (TEKS)", "ca-on": "Ontario", "ca-bc": "British Columbia", "ca-ab": "Alberta"}
    items, tot, body = [], 0, ""
    for cc in ccs:
        crow = [x for x in cards.CAT["countries"] if x["code"] == cc][0]
        if len(ccs) > 1:
            body += cards.cty_head(LBL.get(cc, crow["name"]), crow["standard"] if cc not in ("us", "us-tx") else "", cc)
        subs = [sb for sb in cards.subjects(cc) if cards.grades(cc, sb["slug"])]
        gl = [g for g in GENRES if any(genre(sb["slug"]) == g[0] for sb in subs)]
        if len(gl) > 1:
            for gk, gname in gl:
                if gk == "state":
                    body += '<h3 class="wt-gh">%s</h3>' % gname + cards.state_tiles("en")[0]
                    continue
                body += '<h3 class="wt-gh">%s</h3>' % gname + cards.tiles(cc, "en", only=[sb["slug"] for sb in subs if genre(sb["slug"]) == gk])
        else:
            body += cards.tiles(cc, "en")
        for sb in cards.subjects(cc):
            for slug, name, us in cards.grades(cc, sb["slug"]):
                tot += len(us)
                sl = sb["name"] if (sb["slug"] in ("spanish", "french", "german") or any(ch.isupper() for ch in sb["name"][1:])) else sb["name"].lower()
                label = name if sb["name"].lower() in name.lower() else "%s %s" % (name, sl)
                items.append(("%s%s worksheets" % (LBL[cc] + " " if cc in ("us-tx", "ca-on", "ca-bc", "ca-ab") else "", label),
                              "%s/worksheets/%s/%s/%s/" % (SITE, cc, sb["slug"], slug)))
    h2w = "Quizzes & worksheets by subject and %s" % ("year" if c in ("uk", "au") else "level" if c == "sg" else "grade")
    lead = "Pick a subject, then a %s. Each topic has a short lesson, 100 practice questions and a printable worksheet." % ("year" if c in ("uk", "au") else "level" if c == "sg" else "grade")
    secs = ('<section class="lang" id="worksheets"><div class="card">\n  <div class="head"><div class="ico" aria-hidden="true">%s</div><h2>%s<small>%s topics</small></h2></div>\n'
            '%s\n</div></section>\n' % (ICO_M, h2w, "{:,}".format(tot), body))
    picks = ""
    subs = [sb for sb in cards.subjects(ccs[0]) if cards.grades(ccs[0], sb["slug"])]
    gl = [g for g in GENRES if any(genre(sb["slug"]) == g[0] for sb in subs)]
    for gk, gname in gl:
        if len(gl) > 1 and gk != "state":
            picks += '<p class="pk-h">%s</p>' % gname
        if gk == "state":
            picks += cards.pbtn("#state-tests", "exam", "pk-exam", "State tests", "%d states and D.C." % (len(set(r["st"] for r in cards.STATES)) - 1), slug="state")
            continue
        for sb in subs:
            if genre(sb["slug"]) != gk:
                continue
            gs = cards.grades(ccs[0], sb["slug"])
            k = cards.kind(sb["slug"])
            picks += cards.pbtn("#s-%s-%s" % (ccs[0], sb["slug"]), k, "pk-" + k, html.escape(sb["name"]), "%d topics" % sum(len(g[2]) for g in gs), slug=sb["slug"])
    hero = ('<div class="hero"><div class="wrap">\n  <h1>%s</h1>\n  %s\n  <div class="pick">%s</div>\n</div></div>\n'
            % (d["h1"], cards.chips(("All free", "Quizzes", "Printable")), picks))
    s = re.sub(r'<div class="hero">.*?</div></div>\n', lambda m: hero, s, count=1, flags=re.S)
    i, j = s.index('<main class="wrap">') + len('<main class="wrap">\n'), s.index('  <div class="feats">')
    s = s[:i] + secs + s[j:]
    faq = '<section class="faq"><h2>FAQ</h2>%s</section>' % "".join("<details><summary>%s</summary><p>%s</p></details>" % qa for qa in d["faq"])
    s = re.sub(r'<section class="faq">.*?</section>', lambda m: faq, s, count=1, flags=re.S)
    # ほかの国へのリンクは出さない（日本語辞書だけ）
    s = re.sub(r'(<section class="oth"><h2>[^<]*</h2><div class="also">)(<a class="choice" href="/japanese/en/word/">.*?</a>).*?(</div></section>)',
               lambda m: m.group(1) + m.group(2) + m.group(3), s, count=1, flags=re.S)
    s = s.replace("More grades and topics are added every month.", "New topics are added every month.")
    # 構造化データ
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)
    ld = json.loads(m.group(1))
    for g in ld["@graph"]:
        if g["@type"] == "CollectionPage":
            g["name"], g["description"] = d["title"], d["desc"]
            g["about"] = [x["name"] for x in cards.subjects(ccs[0])]
            g.pop("educationalAlignment", None)
        if g["@type"] == "ItemList":
            g["name"] = "Quizzes & worksheets by grade"
            g["itemListElement"] = [{"@type": "ListItem", "position": k + 1, "name": a, "url": b} for k, (a, b) in enumerate(items)]
        if g["@type"] == "FAQPage":
            g["mainEntity"] = [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in d["faq"]]
    s = s[:m.start(1)] + json.dumps(ld, ensure_ascii=False) + s[m.end(1):]
    s = s.replace("</head>", cards.CSS_G + "\n" + cards.CSS_T + "\n" + cards.CSS_PK + "\n" + cards.CSS_HERO + "\n" + CSS_GENRE + "\n" + cards.CSS_ST + "\n</head>", 1)
    # フッターに理科
    sci = [p for x in d["subj"] if x[0] == "science" for p in x[3]]
    if sci and "Science worksheets</a>" not in s:
        s = re.sub(r'(<nav><a href="/worksheets/[^"]*">[^<]*</a>)', lambda m: m.group(1) + '<a href="/worksheets/%s/science/">Science worksheets</a>' % sci[0][1], s, count=1)
    if "wst-more" in s:
        s = s.replace("</body>", cards.JS_ST + "\n</body>", 1)
    return s


if __name__ == "__main__":
    for c in C:
        os.makedirs(os.path.join(HERE, "out", c), exist_ok=True)
        open(os.path.join(HERE, "out", c, "index.html"), "w", encoding="utf-8").write(brand.fix(build(c)))
    print("ok")


# ------------------------------------------------------------------ About（国別）
SUBJ_EN = {"us": "English language arts, science and computer science", "uk": "English, science and computing",
           "au": "English, science and Digital Technologies", "ca": "language, science and computer science", "sg": "English, science and computing"}
AB = {  # (もとの基準の言い方, 新しい言い方)
 "us": [("the Common Core State Standards", "Common Core, TEKS (Texas), the NGSS and the CSTA standards")],
 "uk": [("the National Curriculum in England", "the National Curriculum in England, GCSE and A level")],
 "au": [],
 "ca": [],
 "sg": [("the Singapore MOE primary mathematics syllabus", "the Singapore MOE syllabus"), ("the MOE primary mathematics syllabus", "the MOE syllabus")],
}


def build_about(c):
    d = C[c]
    s = open(os.path.join(HERE, "cc_src", c + "_about.html"), encoding="utf-8").read()
    i, j = s.index("<main"), s.index("</main>")
    head, body, tail = s[:i], s[i:j], s[j:]
    def fix(t):
        t = re.sub(r"\b(Free |free )(maths?) (worksheets|practice)", lambda m: "%s%s, %s %s" % (m.group(1), m.group(2), SUBJ_EN[c], m.group(3)), t)
        for a, b in AB[c]:
            t = t.replace(a, b)
        return t
    head = re.sub(r"<title>.*?</title>", lambda m: fix(m.group(0)), head, count=1)
    head = re.sub(r'content="[^"]*"', lambda m: fix(m.group(0)), head)
    head = re.sub(r'"(name|description)": "[^"]*"', lambda m: fix(m.group(0)), head)
    body = re.sub(r"<h1>.*?</p>", lambda m: fix(m.group(0)), body, count=1, flags=re.S)
    ccs = []
    for _, _, _, parts in d["subj"]:
        for _, cc, _, _ in parts:
            if cc not in ccs:
                ccs.append(cc)
    PROV = {"us": "", "us-tx": "Texas", "ca-on": "Ontario", "ca-bc": "British Columbia", "ca-ab": "Alberta"}
    tot = sum(cards.count(cc, sb["slug"]) for cc in ccs for sb in cards.subjects(cc))
    body = re.sub(r'<div class="s3"><b>[^<]*</b><span>(Maths?) topics', lambda m: '<div class="s3"><b>%s</b><span>Topics in %s, %s' % ("{:,}".format(tot), m.group(1).lower(), SUBJ_EN[c]), body, count=1)
    lists = ""
    for cc in ccs:
        for sb in cards.subjects(cc):
            subj = sb["slug"]
            if not cards.grades(cc, subj):
                continue
            lists += "<h3>%s%s</h3><ul>" % (html.escape(sb["name"]), " · " + PROV[cc] if PROV.get(cc) else "")
            for slug, name, us in cards.grades(cc, subj):
                lists += '<li><a href="/worksheets/%s/%s/%s/">%s</a>: %d topics, including %s.</li>' % (cc, subj, slug, html.escape(name), len(us), html.escape(", ".join(us[:3])))
            lists += "</ul>"
    body = re.sub(r"(<h2>(?:Grades|Years|Levels) and topics</h2>)(?:<h3>[^<]*</h3>)?<ul>.*</ul>(?=<p>)", lambda m: m.group(1) + lists, body, count=1, flags=re.S)
    body = body.replace("Choose a grade &rsaquo;", "Choose a subject and grade &rsaquo;").replace("Choose a year &rsaquo;", "Choose a subject and year &rsaquo;").replace("Choose a level &rsaquo;", "Choose a subject and level &rsaquo;")
    body = body.replace("Every topic ends with word problems", ("Every maths topic" if C[c]["subj"][0][0] == "maths" else "Every math topic") + " ends with word problems")
    css = "<style>.ab h3{font-size:16px;color:var(--green-d);margin:18px 0 6px}</style>\n"
    return head.replace("</head>", css + "</head>", 1) + body + tail


for _c in C:
    open(os.path.join(HERE, "out", _c, "about.html"), "w", encoding="utf-8").write(brand.fix(build_about(_c)))
