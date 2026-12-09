# -*- coding: utf-8 -*-
"""
Malaysia / Computer Science, lower secondary. country my, subject computer-science, grade form-1 · form-2 · form-3.
  KSSM Asas Sains Komputer (Fundamentals of Computer Science, Form 1–3): computational thinking, data representation, algorithms,
  programming, computer systems and networks, databases and web pages, and digital citizenship.
  The KS3 units (uk_cs_ks3, Python): Year 7 → Form 1, Year 8 → Form 2, Year 9 → Form 3. The UK law unit is replaced by our own Malaysian unit.
  British English; ringgit.  (Form 4–5 Computer Science comes from Singapore O-Level Computing via my_port.py.)
  python3 my_cs.py form-1 [slug|n ...]      seed: 500000 + 1000 * form + sort
"""
import re
import sys
import copy
from cs_common import build, Level, U
import cs_facts as F
import uk_cs_ks3 as KS3

URL = "https://bpk.moe.gov.my/"
DOM = {"CT": "Computational Thinking", "DR": "Data Representation", "AL": "Algorithms and Programming", "CS": "Computer Systems and Networks",
       "DA": "Data and Applications", "DC": "Digital Citizenship and Security"}
KSD = {"AL": "AL", "DA": "DR", "CS": "CS", "IT": "DA", "NW": "CS", "SF": "DC"}
KS = {1: "year-7", 2: "year-8", 3: "year-9"}
DROP = {"ethical-legal-and-environmental-issues"}

LAW_MY = [("the Computer Crimes Act 1997", "makes it a crime to access a computer or change its data without permission"),
          ("the Personal Data Protection Act 2010 (PDPA)", "sets rules for how businesses collect, use and protect personal data"),
          ("the Copyright Act 1987", "protects creative works such as music, images and software from being copied without permission"),
          ("the Communications and Multimedia Act 1998", "regulates communications and makes it an offence to send offensive or false content online"),
          ("the Online Safety Act 2025", "requires social media and messaging platforms to protect users, especially children, from harmful content"),
          ("the MCMC", "the Malaysian Communications and Multimedia Commission, which regulates the internet and telecommunications"),
          ("CyberSecurity Malaysia", "the national agency that helps the public deal with cyber security incidents"),
          ("the National Scam Response Centre (997)", "the hotline to call quickly if you have been tricked into transferring money to a scammer"),
          ("a Creative Commons licence", "lets creators give permission for others to reuse their work under certain conditions"),
          ("open source software", "software whose source code anyone can see, change and share")]
ETH_MY = {"ethical use of computers": ["acknowledging the source of a picture", "using licensed software", "asking before posting a friend’s photo", "reporting a scam message",
                                       "keeping your password private", "recycling an old phone properly"],
          "unethical or illegal use of computers": ["copying a classmate’s project and handing it in", "guessing a friend’s password to read their messages", "sharing a pirated film",
                                                    "spreading a false rumour online", "posting someone’s IC number", "sending mean messages to a classmate"]}
LAW_TF = (["Logging into someone else’s account without permission is a crime in Malaysia.", "Copyright protects a work as soon as it is created.",
           "The PDPA protects personal data collected by businesses.", "A Creative Commons licence can allow reuse if the creator is credited.",
           "Victims of online money scams should call 997 as quickly as possible.", "Recycling old devices properly reduces e-waste."],
          [("It is legal to copy any image you find online.", "Most images are protected by copyright."),
           ("Spreading a virus is legal if you do not make money from it.", "Damaging computer data without permission is a crime under the Computer Crimes Act 1997."),
           ("A work is only protected by copyright if it shows the © symbol.", "Copyright applies automatically."),
           ("Sharing your IC number online is completely safe.", "It is personal data that criminals can use for identity theft.")])


def u_law():
    return U("malaysian-ict-law-and-ethics", "DC", "Malaysian ICT law and ethics", "ICT law and ethics",
             "the Computer Crimes Act 1997, the Personal Data Protection Act 2010, the Copyright Act 1987, the Communications and Multimedia Act 1998, the MCMC, CyberSecurity Malaysia and ethical use of computers",
             "Laws protect data, people and creators", "Hacking is a crime, businesses must protect personal data, and copyright protects creative work automatically.",
             "<p>Important Malaysian laws and bodies: the <b>Computer Crimes Act 1997</b> (hacking and changing data without permission), the <b>Personal Data Protection Act 2010</b>, "
             "the <b>Copyright Act 1987</b> and the <b>Communications and Multimedia Act 1998</b>. The <b>MCMC</b> regulates the internet and telecommunications, "
             "<b>CyberSecurity Malaysia</b> helps with cyber incidents, and the <b>National Scam Response Centre</b> (997) helps scam victims. "
             "Ethical users acknowledge sources, use licensed software and respect other people’s privacy. Technology also raises <b>environmental</b> issues such as e-waste.</p>",
             [("A shop sells its customers’ phone numbers to a marketing company without asking. Which law is broken?", ["The numbers are personal data.", "They were shared without consent."], "The Personal Data Protection Act 2010")],
             ["Thinking anything online is free to copy.", "Thinking a false post is harmless if you only forward it."],
             [("Can I use a picture from the internet in my project?", "Only if you have permission or the licence allows it, and you must acknowledge the source."),
              ("What is the digital divide?", "The gap between people who have good access to computers and the internet and people who do not, for example in rural areas of Sabah and Sarawak.")],
             lambda K, L: [("Laws and bodies", [(K.P(LAW_MY, "What does {k} do?", "Which law or body {v}?"), 20)]),
                           ("Ethical or not?", [(K.G(ETH_MY, "Which is {g}?", "Which is NOT {g}?"), 20)]),
                           ("True or false?", [(K.TF(*LAW_TF, topic="ICT laws"), 12), (K.TF(*LAW_TF, topic="the law and computers"), 8)]),
                           ("Threats and issues", [(K.P(F.THREAT, "What is {k}?"), 10), (K.G(F.ETHICS, "Which is {g}?", "Which is NOT {g}?"), 10)]),
                           ("Mixed practice", [(K.P(LAW_MY, "What does {k} do?", None), 7), (K.G(ETH_MY), 7), (K.G(F.ETHICS), 6)])])


FIX = [(r"serious concerns can be reported to CEOP", "serious concerns can be reported to a trusted adult or CyberSecurity Malaysia"),
       (r"\bpupils\b", "students"), (r"\bpupil\b", "student"), (r"\bPupils\b", "Students"), (r"\bdenary\b", "decimal"), (r"\bDenary\b", "Decimal"),
       (r"£(\d[\d,]*(?:\.\d+)?)", r"RM\1"), (r"(\d+)p\b", r"\1 sen"), (r"\bpence\b", "sen"), (r"\bpounds\b", "ringgit"),
       (r"the postcode matches a pattern such as AA9 9AA", "the postcode has exactly 5 digits, such as 50450"), (r"\bMum\b", "Mother"), (r"\bmum\b", "mother"),
       (r"\bcomputing lessons?\b", "computer science lessons"), (r"GCSE pseudocode uses arrays", "many pseudocode languages use arrays"), (r"\bLondon\b", "Kuala Lumpur"), (r"\bManchester\b", "Penang"), (r"\bBirmingham\b", "Johor Bahru")]


def fix(s):
    for a, b in FIX:
        s = re.sub(a, b, s)
    return s


def lv(g):
    return int(g.split("-")[1])


def label(g):
    return "Form %d" % lv(g)


def seo(g, title, short):
    s = "%s – %s Computer Science Worksheets with Answers (Malaysia)" % (title, label(g))
    return s if len(s) <= 95 else s.replace(title, short)


def meta(g, short, what, code):
    sh = short[:1].lower() + short[1:] if short[1:2].islower() else short
    return "Free %s Computer Science worksheets on %s: %s. 100 practice questions with answers and a printable worksheet (KSSM Asas Sains Komputer)." % (label(g), sh, what)


CFG = dict(country="my", subject="computer-science", kids=(), us=False, fix=fix, url=lambda g: URL, label=label, seo=seo, meta=meta,
           std_tail=lambda g: " (summary of KSSM Asas Sains Komputer, %s)" % label(g),
           domain=lambda d, g: DOM[d],
           leak=r"\bGCSE|\bOCR\b|\bA level|Data Protection Act 2018|Computer Misuse Act|Copyright, Designs|\bUK\b|Britain|British|England|£|\bpence\b|\bCEOP\b|National Curriculum|Key Stage|Year \d|\bpupils?\b|\bAQA\b|Ofcom|\bNHS\b")


def units(g):
    n = lv(g)
    out = []
    for u, _, kstd in KS3.UNITS(KS[n]):
        if u["slug"] in DROP:
            continue
        u = copy.copy(u)
        u["dom"] = "CT" if u["slug"] == "computational-thinking" else KSD[u["dom"]]
        out.append((u, "KSSM Asas Sains Komputer · %s · %s" % (label(g), DOM[u["dom"]]), kstd))
    if n == 3:
        u = u_law()
        out.append((u, "KSSM Asas Sains Komputer · %s · %s" % (label(g), DOM["DC"]), "Describe the legal and ethical issues of computing in Malaysia, including data protection, computer crime and copyright."))
    return out


def main():
    g = sys.argv[1]
    only = sys.argv[2:]
    n = lv(g)
    for i, (u, code, std) in enumerate(units(g)):
        sort = i + 1
        if only and u["slug"] not in only and str(sort) not in only:
            continue
        build(CFG, g, u, sort, code, std, 500000 + 1000 * n + sort, Level(d="py", cc="my", n=6 + n))
        print("wrote", g, u["slug"])


if __name__ == "__main__":
    main()
