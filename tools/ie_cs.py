# -*- coding: utf-8 -*-
"""
Ireland / Computer Science (country ie, subject computing): third-year · fifth-year · sixth-year.
  The Leaving Certificate Computer Science specification leaves the language open, but its exam is taken in Python (or JavaScript), so the units that
  came from the UK in OCR pseudocode are written here with Python code, «decimal» (the word of the specification) and Irish law.
  python3 ie_cs.py fifth-year [slug ...]      seed: 520000 + 1000 * (3, 5, 6) + sort.  First and second year: ie_port.py computing, then decimals().
  python3 ie_cs.py decimals                   denary -> decimal in the units of the other years
"""
import copy
import glob
import json
import os
import re
import sys
from cs_common import build, Level, U
import cs_facts as F
import uk_cs_gcse as GC
import uk_cs_alevel as AL
import us_cs_hs as HS
import ca_cs as CA
import ie_common as IE

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "content", "ie", "computing")
N = {"third-year": 3, "fifth-year": 5, "sixth-year": 6}
NAME = {"third-year": "3rd Year", "fifth-year": "5th Year", "sixth-year": "6th Year"}

LAW = [("the GDPR and the Data Protection Act 2018", "sets rules for how organisations collect, store and use personal data"),
       ("the Criminal Justice (Offences Relating to Information Systems) Act 2017", "makes it a crime to break into a computer system or damage its data"),
       ("the Copyright and Related Rights Act 2000", "protects creative work, such as music, images and software, from being copied"),
       ("the Online Safety and Media Regulation Act 2022", "set up Coimisiún na Meán, which regulates online safety"),
       ("a Creative Commons licence", "lets creators allow others to reuse their work under certain conditions"),
       ("an open source licence", "lets anyone see, change and share the source code of a program"),
       ("a proprietary licence", "lets you use a program while its source code stays secret")]
LAW_TF = (["Breaking into someone’s account without permission is a crime in Ireland.", "Under the GDPR, personal data must be kept secure.",
           "You have the right to see the personal data that an organisation holds about you.", "Copyright protects a program as soon as it is written.",
           "A Creative Commons licence can allow reuse if you credit the creator.", "The Data Protection Commission in Ireland handles complaints about personal data.",
           "In Ireland the digital age of consent is 16."],
          [("It is legal to copy any image that you find online.", "Most images are protected by copyright, even without the © symbol."),
           ("The GDPR lets a company sell your data to anyone it likes.", "Personal data may only be used in lawful, fair and open ways."),
           ("An organisation may keep your personal data for ever without a reason.", "Data must be deleted when it is no longer needed."),
           ("Proprietary software comes with its source code for anyone to edit.", "Its source code is kept secret by the owner."),
           ("Guessing a friend’s password is legal if you change nothing.", "Getting into a system without permission is already an offence."),
           ("Open source software has no licence at all.", "It has a licence, which says how the code may be used and shared.")])


def law_unit():
    return U("ethical-legal-and-environmental-impacts", "SF", "Ethical, legal and environmental impacts", "Impacts of technology",
             "the GDPR and Irish law on hacking, copyright and online safety, open source and proprietary software, and the wider impacts of technology",
             "Know the law and the impacts", "In Ireland: the GDPR and Data Protection Act 2018, the 2017 Act on attacks against computer systems and the Copyright Act 2000.",
             "<p>Laws in Ireland: the <b>GDPR</b> and the <b>Data Protection Act 2018</b> protect personal data; the <b>Criminal Justice (Offences Relating to Information Systems) Act 2017</b> covers hacking and malware; "
             "the <b>Copyright and Related Rights Act 2000</b> protects creative work. Licences: <b>open source</b> (anyone can view and change the code) and <b>proprietary</b> (the code stays secret). "
             "Technology also has ethical, social and environmental impacts.</p>",
             [("A club keeps its members’ medical details on an unencrypted laptop, which is stolen. Which law has it failed to follow?", ["Medical details are personal data.", "Personal data must be kept secure."], "The GDPR and the Data Protection Act 2018")],
             ["Thinking open source software has no licence.", "Mixing up copyright (creative work) and hacking (getting in without permission)."],
             [("Who can you complain to about misuse of your data?", "First the organisation itself, and then the Data Protection Commission, which is based in Dublin."),
              ("What is a stakeholder?", "Anyone affected by a technology, such as users, owners, employees and the wider public.")],
             lambda K, L: [("Laws and licences", [(K.P(LAW, "What does {k} do?", "Which law or licence {v}?"), 20)]),
                           ("What kind of issue?", [(K.G(F.ETHICS, "Which is {g}?", "Which is NOT {g}?"), 20)]),
                           ("True or false?", [(K.TF(*LAW_TF, topic="computing and the law"), 20)]),
                           ("Security and the law", [(K.P(F.THREAT, "What is {k}?"), 10), (K.P(LAW, "What does {k} do?"), 10)]),
                           ("Mixed practice", [(K.P(LAW, "What does {k} do?"), 7), (K.G(F.ETHICS), 7), (K.TF(*LAW_TF, topic="the law"), 6)])])


FIX = [(r"Dublin Underground map", "DART and Luas map"), (r"GCSE specifications use 1,000 for a kilobyte; 1,024 is usually also accepted\.", "The prefix kilo means 1,000; 1,024 bytes is properly called a kibibyte, though many books still say kilobyte."),
       (r"\bDenary\b", "Decimal"), (r"\bdenary\b", "decimal"), (r"the postcode matches a pattern such as AA9 9AA", "the Eircode matches a pattern such as D02 X285"),
       (r"\bpostcode", "Eircode"), (r"\bpupils\b", "students"), (r"\bpupil\b", "student"), (r"(,| and)? in OCR (pseudocode|exam reference language)", ""), (r"\bOCR notation:", "Notation:"),
       (r"fixed point decimal", "fixed point"), (r"VAT = 0\.2\b", "VAT = 0.23")]


def fix(s):
    for a, b in FIX:
        s = re.sub(a, b, s)
    parts = re.split(r"(<span class='code'>.*?</span>)", s)
    s = "".join(CA.erl_py(p[19:-7]).join(("<span class='code'>", "</span>")) if p.startswith("<span class='code'>") else p for p in parts)
    s = re.sub(r"\bMOD\b", "%", re.sub(r"\bDIV\b", "//", s))
    s = s.replace("new creates an object with", "Calling the class creates an object with").replace("changes the private attribute", "changes the attribute")
    return IE.ie_text(s, "J").replace("VAT = 0.2.", "VAT = 0.23.")


DOM = {"AL": "Algorithms and programming", "DR": "Data and data representation", "SY": "Computer systems", "NW": "Networks and the internet", "SF": "Online safety and impacts", "IT": "Using technology"}
CFG = dict(country="ie", subject="computing", kids=(), us=False, bad=re.compile(r"\b(color|favorite|behavior|center|gray|Mom|denary)\b"), fix=fix,
           leak=r"\bGCSE|\bOCR\b|\bA level|AS level|Computer Misuse Act|Copyright, Designs|\bUK\b|Britain|British|England|£|\bpence\b|\bCEOP\b|National Curriculum|Key Stage|\bendif\b|\bendfunction\b|\bendwhile\b|\bDIV\b|\bMOD\b")
OVR_IE = {"trace-tables-and-pseudocode": dict(title="Trace tables and pseudocode"), "programming-fundamentals": {}, "subprograms-and-random-numbers": {},
          "arrays-and-file-handling": dict(title="Arrays and file handling", short="Arrays and files")}


def main():
    if sys.argv[1] == "decimals":
        for p in glob.glob(os.path.join(ROOT, "*", "*.json")):
            s = open(p, encoding="utf-8").read()
            t = re.sub(r"\bDenary\b", "Decimal", re.sub(r"\bdenary\b", "decimal", s))
            if t != s:
                open(p, "w", encoding="utf-8").write(t)
                print("decimal", p[len(ROOT):])
        return
    g, only = sys.argv[1], sys.argv[2:]
    src = {}
    for rows in (GC._y10("py"), GC._y11("py"), AL._y12("py"), AL._y13("py")):
        for u, code, std in rows:
            src.setdefault(u["slug"], u)
    for p in sorted(glob.glob(os.path.join(ROOT, g, "*.json"))):
        old = json.load(open(p, encoding="utf-8"))
        slug = old["slug"]
        if only and slug not in only:
            continue
        if slug == "ethical-legal-and-environmental-impacts":
            u = law_unit()
        else:
            u = copy.copy(src[slug])
            o = {k: v for k, v in list(HS.OVR.get(slug, {}).items()) + list(CA.OVR_A.get(slug, {}).items()) if k != "slug"}
            u.update(o)
            u.update(OVR_IE.get(slug, {}))
            u["slug"] = slug
        cfg = dict(CFG, url=lambda _: old["standard_url"], label=lambda _: NAME[g], std_tail=lambda _: "", domain=lambda *_: old["domain"],
                   seo=lambda _, t, s: old["seo_title"].replace(old["title"], t),
                   meta=lambda _, s, w, c: "Free %s %s Computer Science worksheets on %s: %s. 100 practice questions with answers and a printable A4 worksheet." % (
                       NAME[g], "Junior Cycle" if g == "third-year" else "Leaving Certificate", (s[:1].lower() + s[1:]) if s[1:2].islower() else s, w))
        std = fix(old["standard_text"])
        if slug == "ethical-legal-and-environmental-impacts":
            std = std.replace("legislation relevant to computer science", "Irish and EU law")
        build(cfg, g, u, old["sort"], old["standard_code"], std, 520000 + 1000 * N[g] + old["sort"], Level(d="py", cc="ie", n=N[g]))
        print("wrote", g, slug)


if __name__ == "__main__":
    main()
