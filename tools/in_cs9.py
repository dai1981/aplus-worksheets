# -*- coding: utf-8 -*-
"""
India / Computer Applications (CBSE 165), Class 9–10 (2025-26). country in, subject computer-science, grade class-9, class-10.
  Class 9: Basics of Information Technology, Cyber Safety, Office Tools, Lab (Python).
  Class 10: Networking, HTML, Cyber Ethics, Lab (Python).
  Units: the KS3 and GCSE units (uk_cs_ks3, uk_cs_gcse, Python), the Singapore spreadsheet units and our own units
  (internet, emerging technologies, e-commerce and UPI, Indian IT law; in_cs9_gen). British spelling.
  python3 in_cs9.py class-9 [slug|n ...]      seed: 180000 + 1000 * class + sort
"""
import re
import sys
import copy
from cs_common import build, Level, U
import cs_facts as F
import uk_cs_gcse as GC
import uk_cs_ks3 as KS3
import us_cs_hs as HS
import sg_cs
import sg_cs_gen
import za_cs
import in_common
import in_cs9_gen as S

URL = "https://www.cbseacademic.nic.in/web_material/CurriculumMain26/Sec/Computer_Applications_Sec_2025-26.pdf"
DOM = {"BI": ("1", "Basics of Information Technology"), "CS": ("2", "Cyber Safety"), "OT": ("3", "Office Tools"),
       "NW": ("1", "Networking"), "HT": ("2", "HTML"), "CE": ("3", "Cyber Ethics"), "LAB": ("4", "Lab Exercises (Python)")}

sg_cs_gen.NAMES = S.NAMES
sg_cs_gen.money = lambda c: in_common.inr(c)
za_cs.S = S


def u_internet():
    u = za_cs.u_internet()
    u["think"] = ("<p>An <b>ISP</b> (internet service provider) connects you to the internet over <b>fibre broadband</b>, <b>4G/5G</b> mobile data or satellite. A <b>URL</b> such as https://www.cbse.gov.in/curriculum.html has a "
                  "<b>protocol</b> (https), a <b>domain name</b> (www.cbse.gov.in, where the ending in shows India) and a <b>path</b> to the file. A <b>browser</b> opens web pages; a <b>search engine</b> finds them. "
                  "In e-mail, <b>Cc</b> sends a copy that everyone can see and <b>Bcc</b> hides the address. <b>Bandwidth</b> is measured in bits per second (Mbps), so a 100 MB file (800 megabits) takes 80 seconds on a 10 Mbps line.</p>")
    u["ex"] = [u["ex"][0], ("Which part of https://www.irctc.co.in/trains/booking.php is the domain name?", ["The protocol is https.", "The domain name comes before the first /."], "www.irctc.co.in")]
    return u


def u_emerge():
    u = za_cs.u_emerge()
    u["faq"] = [u["faq"][0], ("How can drones help in India?", "They can spray and map farms, survey land for property records, inspect power lines and deliver medicine to remote villages.")]
    return u


def u_ecom():
    u = za_cs.u_ecom()
    u["what"] = "buying and selling online, UPI and bank transfers, OTPs and two-factor authentication, digital certificates, phishing and pharming, and safe online shopping"
    u["ks"] = "Check for https and the padlock, use two-factor authentication and never share your OTP or UPI PIN with anyone."
    u["think"] = ("<p><b>E-commerce</b> is buying and selling over the internet. With <b>UPI</b> you can pay instantly from a mobile app or by scanning a <b>QR code</b>, "
                  "and a <b>bank transfer</b> (NEFT or IMPS) moves money between accounts. Banks protect you with <b>two-factor authentication</b> and <b>OTPs</b> (one-time passwords). "
                  "You need your <b>UPI PIN</b> only to pay, never to receive money. <b>https</b> and the padlock show that the connection is encrypted, and a <b>digital certificate</b> shows that the site is real. "
                  "Criminals use <b>phishing</b> (fake messages) and <b>pharming</b> (fake websites) to steal banking details, so never share your OTP or PIN, "
                  "and check the payment in your own bank app before you hand over goods. If you lose money, call <b>1930</b> at once.</p>")
    u["mist"] = ["Thinking the padlock means the shop is honest.", "Entering your UPI PIN because someone says it will let you receive money.", "Thinking phishing messages always look fake."]
    return u


def u_law():
    return U("indian-it-law-and-cyber-ethics", "CE", "Indian IT law and cyber ethics", "IT law and cyber ethics",
             "the IT Act 2000, the Digital Personal Data Protection Act 2023, the Copyright Act 1957, CERT-In, reporting cyber crime and ethical use of computers",
             "Laws protect data, people and creators", "The IT Act makes hacking and identity theft crimes, the DPDP Act protects personal data and copyright protects creative work.",
             "<p>Important Indian laws: the <b>Information Technology Act, 2000</b> gives legal recognition to electronic records and <b>digital signatures</b> and makes hacking, identity theft and cheating by impersonation crimes; "
             "the <b>Digital Personal Data Protection Act, 2023</b> says organisations need your <b>consent</b> before they use your personal data; the <b>Copyright Act, 1957</b> protects books, music, films and software. "
             "A <b>patent</b> protects an invention and a <b>trademark</b> protects a brand name or logo. <b>CERT-In</b> responds to cyber security incidents, cyber crime can be reported on <b>cybercrime.gov.in</b>, "
             "and after losing money in an online fraud you should call <b>1930</b> at once. Ethical users acknowledge sources, use licensed software and respect other people’s privacy.</p>",
             [("A shop sells its customers’ phone numbers to a marketing company without asking. Which law is broken?", ["The numbers are personal data.", "They were shared without consent."], "The Digital Personal Data Protection Act, 2023")],
             ["Thinking anything online is free to copy.", "Thinking the data protection law applies only to the government.", "Mixing up a patent (an invention) and a trademark (a brand)."],
             [("Can I use a picture from the internet in my project?", "Only if you have permission or the licence allows it, and you must acknowledge the source."),
              ("What is the digital divide?", "The gap between people who have good access to computers and the internet and people who do not, for example in remote villages.")],
             lambda K, L: [("Laws and bodies", [(K.P(S.LAW_IN, "What does {k} do?", "Which law or body {v}?"), 20)]),
                           ("Ethical or not?", [(K.G(S.ETH_IN, "Which is {g}?", "Which is NOT {g}?"), 20)]),
                           ("True or false?", [(K.TF(*S.LAW_TF, topic="IT laws"), 12), (K.TF(*S.LAW_TF, topic="the law and computers"), 8)]),
                           ("Threats and issues", [(K.P(F.THREAT, "What is {k}?"), 10), (K.G(F.ETHICS, "Which is {g}?", "Which is NOT {g}?"), 10)]),
                           ("Mixed practice", [(K.P(S.LAW_IN, "What does {k} do?", None), 7), (K.G(S.ETH_IN), 7), (K.G(F.ETHICS), 6)])])


OWN = {"internet-and-e-communication": u_internet, "emerging-technologies": u_emerge, "e-commerce-and-upi": u_ecom,
       "indian-it-law-and-cyber-ethics": u_law, "spreadsheets-and-functions": sg_cs.u_sheet1}

ROWS = {
    9: [("year-7", "hardware-and-software", "BI", "Describe a computer system: hardware, software and the input, processing, output and storage of data."),
        ("year-9", "the-cpu-and-memory", "BI", "Describe the CPU and the types of memory, such as RAM, ROM and cache."),
        ("year-9", "text-units-and-compression", "BI", "Use the units of memory (bit, byte, KB, MB, GB, TB) and describe how text is stored."),
        ("year-7", "networks-and-the-internet", "BI", "Describe the basics of networking and internet services such as the web, e-mail and chat."),
        ("IN", "internet-and-e-communication", "BI", "Describe internet connections and services, URLs, browsers and search engines, e-mail and data use."),
        ("year-7", "online-safety-and-digital-citizenship", "CS", "Identify safe online behaviour, protect personal information and deal with cyber bullying."),
        ("year-8", "cyber-security", "CS", "Identify threats such as malware, phishing and hacking, and use strong passwords and safe browsing."),
        ("year-7", "spreadsheets-and-modelling", "OT", "Use a spreadsheet to enter data, write formulas and make charts."),
        ("IN", "spreadsheets-and-functions", "OT", "Use spreadsheet functions such as SUM, AVERAGE, MAX, MIN, ROUND, IF and COUNTIF."),
        ("year-7", "algorithms-and-flowcharts", "LAB", "Write algorithms and draw flowcharts for simple problems."),
        ("year-7", "python-sequence-and-variables", "LAB", "Write Python programs with input, output, variables and arithmetic."),
        ("year-7", "python-selection", "LAB", "Write Python programs that make decisions with if, elif and else.")],
    10: [("year-9", "networks-and-protocols", "NW", "Describe the internet and the web, and protocols such as HTTP, HTTPS, FTP, SMTP and TCP/IP."),
         ("G10", "networks-and-topologies", "NW", "Describe types of networks (LAN, MAN, WAN), network devices and topologies."),
         ("IN", "e-commerce-and-upi", "NW", "Describe web services such as e-commerce and online banking, and how to pay safely online."),
         ("year-8", "html-and-css", "HT", "Write web pages with HTML tags for text, lists, images, links and tables, and style them."),
         ("IN", "indian-it-law-and-cyber-ethics", "CE", "Describe netiquette, intellectual property rights, plagiarism, digital property rights and Indian IT law."),
         ("year-9", "encryption", "CE", "Describe how encryption and digital signatures keep data safe."),
         ("IN", "emerging-technologies", "CE", "Describe emerging technologies such as artificial intelligence, cloud computing and the Internet of Things."),
         ("year-8", "python-iteration", "LAB", "Write Python programs with for and while loops."),
         ("year-8", "python-lists", "LAB", "Use lists in Python programs."),
         ("year-9", "python-functions", "LAB", "Define and call functions with parameters and return values."),
         ("year-9", "python-strings-and-data-types", "LAB", "Use strings, data types and type conversion in Python programs.")],
}

FIX = [(r"serious concerns can be reported to CEOP", "serious concerns can be reported to a trusted adult or on cybercrime.gov.in"),
       (r"\bpupils\b", "students"), (r"\bpupil\b", "student"), (r"\bPupils\b", "Students"),
       (r"\bdenary\b", "decimal"), (r"\bDenary\b", "Decimal"),
       (r"GCSE specifications use 1,000 for a kilobyte; 1,024 is usually also accepted\.", "CBSE uses 1 KB = 1024 bytes; 1,000 bytes is the SI kilobyte."),
       (r"the postcode matches a pattern such as AA9 9AA", "the PIN code has exactly 6 digits, such as 110001"), (r"\bpostcode", "PIN code"),
       (r"\bMum\b", "Mother"), (r"\bmum\b", "mother"), (r"\bcomputing lessons?\b", "Computer Applications lessons"),
       (r"\bload shedding\b", "power cuts"), (r"a surge protector or an AVR", "a surge protector or a UPS"),
       (r"GCSE pseudocode uses arrays", "many pseudocode languages use arrays")]


def fix(s):
    for a, b in FIX:
        s = re.sub(a, b, s)
    parts = re.split(r"(<span class='code'>.*?</span>)", s)
    return "".join("<span class='code'>" + sg_cs.CA.erl_py(p[19:-7]) + "</span>" if p.startswith("<span class='code'>") else p for p in parts)


def cn(g):
    return int(g.split("-")[1])


def seo(g, title, short):
    s = "Class %d Computer Applications: %s Worksheet with Answers (CBSE)" % (cn(g), title)
    return s if len(s) <= 95 else "Class %d Computer Applications: %s Worksheet (CBSE)" % (cn(g), short)


def meta(g, short, what, code):
    sh = short[:1].lower() + short[1:] if short[1:2].islower() else short
    return "Free CBSE Class %d Computer Applications worksheets on %s: %s. 100 practice questions with answers and a printable A4 worksheet." % (cn(g), sh, what)


CFG = dict(country="in", subject="computer-science", kids=(), us=False, fix=fix, url=lambda g: URL, label=lambda g: "Class %d" % cn(g), seo=seo, meta=meta,
           std_tail=lambda g: " (summary of the CBSE Computer Applications (165) syllabus for Class %d, 2025-26)" % cn(g),
           domain=lambda d, g: DOM[d][1],
           leak=r"\bGCSE|\bOCR\b|\bA level|Data Protection Act 2018|Computer Misuse Act|Copyright, Designs|\bUK\b|Britain|British|England|£|\bpence\b|\bCEOP\b|National Curriculum|Key Stage|Year \d|\bpupils?\b|\bAQA\b|Ofcom|\bNHS\b|Singapore|PDPA|\bAVR\b|\bS\$|(?<![A-Z])\$\d|\bKS\d|South Afric|POPIA|\bSAPS\b|\bPAT\b|\bEFT\b|isiZulu|Eskom|\.za\b|Nigeria|\bnaira\b")


def units(g):
    n = cn(g)
    ks = {y: {u["slug"]: u for u, _, _ in KS3.UNITS(y)} for y in ("year-7", "year-8", "year-9")}
    g10 = {u["slug"]: u for u, _, _ in GC._y10("py")}
    out = []
    for s, slug, d, std in ROWS[n]:
        if s == "IN":
            u = OWN[slug]()
        elif s == "G10":
            u = copy.copy(g10[slug])
            u.update(HS.OVR.get(slug, {}))
        else:
            u = copy.copy(ks[s][slug])
        u["dom"] = d
        out.append((u, "Class %d, Computer Applications (165), Unit %s: %s" % (n, DOM[d][0], DOM[d][1]), std))
    return out


def main():
    g = sys.argv[1]
    only = sys.argv[2:]
    n = cn(g)
    for i, (u, code, std) in enumerate(units(g)):
        sort = i + 1
        if only and u["slug"] not in only and str(sort) not in only:
            continue
        build(CFG, g, u, sort, code, std, 180000 + 1000 * n + sort, Level(d="py", cc="in", n=n))
        print("wrote", g, u["slug"])


if __name__ == "__main__":
    main()
