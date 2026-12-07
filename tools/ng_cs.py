# -*- coding: utf-8 -*-
"""
Nigeria / Digital Technologies. country ng, subject computer-science (name «Digital Technologies»), grade jss-1 … jss-3 · sss-1 … sss-3.
  NERDC revised curriculum (2025): Digital Technologies is taught in JSS 1–3 and is one of the five core compulsory subjects in SSS.
  JSS: the KS3 units (uk_cs_ks3, Python). SSS: the GCSE units (uk_cs_gcse, Python), the Singapore spreadsheet units,
  the Philippine troubleshooting unit and our own units (internet, information, emerging technologies, e-commerce, Nigerian ICT law; ng_cs_gen).
  British English; students; naira.
  python3 ng_cs.py jss-1 [slug|n ...]      seed: 400000 + 1000 * n + sort   (n: jss-N = 6 + N, sss-N = 9 + N)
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
import ph_cs
import za_cs
import ng_cs_gen as S

URL = "https://nerdc.gov.ng/"
DOM = {"CS": "Computer Systems", "DI": "Data and Information", "AP": "Algorithms and Programming", "NI": "Networks and the Internet",
       "DA": "Digital Applications", "SE": "Digital Safety, Ethics and Law", "ET": "Emerging Technologies"}
KSD = {"AL": "AP", "DA": "DI", "CS": "CS", "IT": "DA", "NW": "NI", "SF": "SE"}

sg_cs_gen.NAMES = S.NAMES
sg_cs_gen.money = lambda c: "₦{:,}".format(c * 10)


za_cs.S = S          # the South African own units read their tables from za_cs.S when the sets are built


def with_ng(f):
    return f()


def u_internet():
    u = with_ng(za_cs.u_internet)
    u["think"] = ("<p>An <b>ISP</b> (internet service provider) connects you to the internet over <b>fibre</b>, <b>4G/5G</b> mobile data or satellite. A <b>URL</b> such as https://www.nerdc.gov.ng/curriculum.html has a "
                  "<b>protocol</b> (https), a <b>domain name</b> (www.nerdc.gov.ng, where the ending ng shows Nigeria) and a <b>path</b> to the file. A <b>browser</b> opens web pages; a <b>search engine</b> finds them. "
                  "In e-mail, <b>Cc</b> sends a copy that everyone can see and <b>Bcc</b> hides the address. <b>Bandwidth</b> is measured in bits per second (Mbps), so a 100 MB file (800 megabits) takes 80 seconds on a 10 Mbps line.</p>")
    u["ex"] = [u["ex"][0], ("Which part of https://www.waecnigeria.org/results/check.php is the domain name?", ["The protocol is https.", "The domain name comes before the first /."], "www.waecnigeria.org")]
    return u


def u_info():
    return with_ng(za_cs.u_info)


def u_emerge():
    u = with_ng(za_cs.u_emerge)
    u["faq"] = [u["faq"][0], ("How can drones help in Nigeria?", "They can spray and map farms, inspect pipelines and power lines, survey flooded areas and deliver medicine to remote clinics.")]
    u["what"] = "artificial intelligence and machine learning, cloud computing, the Internet of Things, virtual and augmented reality, 3D printing, drones, wearables and big data"
    return u


def u_ecom():
    u = with_ng(za_cs.u_ecom)
    u["what"] = "buying and selling online, bank transfers and USSD banking, OTPs and two-factor authentication, digital certificates, phishing and pharming, and safe online shopping"
    u["ks"] = "Check for https and the padlock, use two-factor authentication and never give your OTP, PIN or BVN to anyone who contacts you."
    u["think"] = ("<p><b>E-commerce</b> is buying and selling over the internet. With <b>online banking</b>, a banking app or a <b>USSD code</b> you can make a <b>bank transfer</b>. "
                  "Banks protect you with <b>two-factor authentication</b> and <b>OTPs</b> (one-time passwords), and your accounts are linked to your <b>BVN</b>. "
                  "<b>https</b> and the padlock show that the connection is encrypted, and a <b>digital certificate</b> shows that the site is real. "
                  "Criminals use <b>phishing</b> (fake messages) and <b>pharming</b> (fake websites) to steal banking details, so never share your OTP, PIN or BVN, "
                  "and check the transfer alert in your own banking app before you hand over goods.</p>")
    u["mist"] = ["Thinking the padlock means the shop is honest.", "Releasing goods because of a screenshot of a transfer instead of checking your own account.", "Thinking phishing messages always look fake."]
    return u


def u_law():
    return U("nigerian-ict-law-and-ethics", "SE", "Nigerian ICT law and ethics", "ICT law and ethics",
             "the Nigeria Data Protection Act 2023, the Cybercrimes Act 2015, the Copyright Act 2022, NITDA, the NCC, the EFCC and ethical use of computers",
             "Laws protect data, people and creators", "The Data Protection Act protects personal data, the Cybercrimes Act makes hacking and fraud crimes, and copyright protects creative work.",
             "<p>Important Nigerian laws and bodies: the <b>Nigeria Data Protection Act 2023</b>, enforced by the <b>Nigeria Data Protection Commission (NDPC)</b>; "
             "the <b>Cybercrimes (Prohibition, Prevention, etc.) Act 2015</b> (hacking, cyber fraud, identity theft, cyberstalking); the <b>Copyright Act 2022</b>; "
             "and the <b>Evidence Act 2011</b>, which allows emails and other computer records as evidence. <b>NITDA</b> develops and regulates information technology, "
             "the <b>NCC</b> regulates telephone and internet providers and SIM registration, and the <b>EFCC</b> investigates internet fraud. "
             "Ethical users acknowledge sources, use licensed software and respect other people’s privacy.</p>",
             [("A shop sells its customers’ phone numbers to a marketing company without asking. Which law is broken?", ["The numbers are personal data.", "They were shared without a lawful basis such as consent."], "The Nigeria Data Protection Act 2023")],
             ["Thinking anything online is free to copy.", "Thinking the data protection law applies only to the government.", "Thinking internet fraud is harmless if the victim is abroad."],
             [("Can I use a picture from the internet in my project?", "Only if you have permission or the licence allows it, and you must acknowledge the source."),
              ("What is the digital divide?", "The gap between people who have good access to computers and the internet and people who do not, for example in rural communities.")],
             lambda K, L: [("Laws and bodies", [(K.P(S.LAW_NG, "What does {k} do?", "Which law or body {v}?"), 20)]),
                           ("Ethical or not?", [(K.G(S.ETH_NG, "Which is {g}?", "Which is NOT {g}?"), 20)]),
                           ("True or false?", [(K.TF(*S.LAW_TF, topic="ICT laws"), 12), (K.TF(*S.LAW_TF, topic="the law and computers"), 8)]),
                           ("Threats and issues", [(K.P(F.THREAT, "What is {k}?"), 10), (K.G(F.ETHICS, "Which is {g}?", "Which is NOT {g}?"), 10)]),
                           ("Mixed practice", [(K.P(S.LAW_NG, "What does {k} do?", None), 7), (K.G(S.ETH_NG), 7), (K.G(F.ETHICS), 6)])])


def u_trouble():
    u = za_cs.u_trouble()
    u["faq"][1] = ("What is the difference between a surge protector and a UPS?",
                   "A surge protector blocks sudden voltage spikes; an uninterruptible power supply (UPS) also has a battery that keeps the computer running long enough to shut down safely when the power goes off.")
    return u


OWN = {"internet-and-e-communication": u_internet, "information-management": u_info, "emerging-technologies": u_emerge,
       "e-commerce-and-online-banking": u_ecom, "nigerian-ict-law-and-ethics": u_law, "hardware-troubleshooting-and-maintenance": u_trouble,
       "spreadsheets-and-functions": sg_cs.u_sheet1, "spreadsheet-lookups-and-what-if-analysis": sg_cs.u_sheet2}

KS = {7: "year-7", 8: "year-8", 9: "year-9"}
ROWS = {
    10: [("G10", "systems-architecture", "CS", "Describe the components of a computer system, such as the CPU, and the factors that affect performance."),
         ("G10", "memory-and-storage", "CS", "Describe types of memory and storage, and compare their capacity, speed, cost and portability."),
         ("G10", "systems-software", "CS", "Explain the functions of the operating system and utility software."),
         ("G10", "units-binary-and-hexadecimal", "DI", "Use units of storage and represent numbers in binary and hexadecimal."),
         ("G10", "binary-addition-and-shifts", "DI", "Add binary numbers and carry out binary shifts."),
         ("G10", "characters-images-and-sound", "DI", "Describe how text, images and sound are represented and calculate file sizes."),
         ("G10", "compression", "DI", "Compare lossy and lossless compression."),
         ("G10", "networks-and-topologies", "NI", "Describe types of networks, network hardware and topologies."),
         ("NG", "internet-and-e-communication", "NI", "Describe internet connections and services, URLs, browsers and search engines, e-mail and data costs."),
         ("NG", "spreadsheets-and-functions", "DA", "Use spreadsheet formulas and functions such as SUM, AVERAGE, MAX, MIN, ROUND, IF and COUNTIF.")],
    11: [("G10", "protocols-and-layers", "NI", "Describe network and internet protocols such as TCP/IP, HTTP, HTTPS and e-mail protocols."),
         ("G10", "network-security", "SE", "Identify threats to networks and data, and the security measures that protect them."),
         ("G11", "computational-thinking-and-algorithms", "AP", "Use abstraction, decomposition and algorithmic thinking, and express algorithms in flowcharts and pseudocode."),
         ("G11", "searching-and-sorting-algorithms", "AP", "Trace and compare searching and sorting algorithms."),
         ("G11", "trace-tables-and-pseudocode", "AP", "Use trace tables to follow algorithms and find errors."),
         ("G11", "programming-fundamentals", "AP", "Write programs with variables, selection and iteration."),
         ("G11", "data-types-and-string-handling", "AP", "Use data types, casting and string handling in programs."),
         ("G11", "boolean-logic", "CS", "Use logic gates and truth tables."),
         ("NG", "spreadsheet-lookups-and-what-if-analysis", "DA", "Use lookup functions, absolute and relative cell references and what-if analysis in spreadsheets."),
         ("NG", "information-management", "DI", "Collect data with questionnaires, use primary and secondary sources, judge the reliability of information and avoid plagiarism.")],
    12: [("G11", "arrays-and-file-handling", "AP", "Use arrays and read from and write to files."),
         ("G11", "subprograms-and-random-numbers", "AP", "Write and use functions and procedures with parameters."),
         ("G11", "producing-robust-programs", "AP", "Validate input, test programs and fix errors."),
         ("G11", "sql-and-records", "DI", "Store data in tables with records and fields, and search a database with SQL."),
         ("G11", "programming-languages-and-ides", "AP", "Compare high-level and low-level languages, translators and the tools of an IDE."),
         ("NG", "hardware-troubleshooting-and-maintenance", "CS", "Diagnose and solve common hardware and software problems, and carry out preventive maintenance."),
         ("NG", "e-commerce-and-online-banking", "NI", "Describe e-commerce and online banking, and the measures that make online transactions safe."),
         ("NG", "nigerian-ict-law-and-ethics", "SE", "Describe the legal and ethical issues of ICTs, including data protection, cybercrime and copyright law in Nigeria.")],
}
JSS_DROP = {"ethical-legal-and-environmental-issues"}
JSS_ADD = {9: [("NG", "emerging-technologies", "ET", "Describe artificial intelligence and other emerging technologies such as cloud computing, the Internet of Things and drones.")]}

FIX = [(r"serious concerns can be reported to CEOP", "serious concerns can be reported to a trusted adult or the Nigeria Police Force"),
       (r"\bpupils\b", "students"), (r"\bpupil\b", "student"), (r"\bPupils\b", "Students"),
       (r"\bdenary\b", "decimal"), (r"\bDenary\b", "Decimal"),
       (r"GCSE specifications use 1,000 for a kilobyte; 1,024 is usually also accepted\.", "Many courses use 1,000 for a kilobyte (the SI prefix); 1,024 bytes is called a kibibyte and is also used."),
       (r"the postcode matches a pattern such as AA9 9AA", "the postal code has exactly 6 digits, such as 100001"), (r"\bpostcode", "postal code"),
       (r"\bMum\b", "Mother"), (r"\bmum\b", "mother"), (r"\bcomputing lessons?\b", "Digital Technologies lessons"),
       (r"\bload shedding\b", "power cuts"), (r"a surge protector or an AVR", "a surge protector or a UPS"), (r"An AVR or UPS protects", "A UPS or a surge protector protects"),
       (r"GCSE pseudocode uses arrays", "many pseudocode languages use arrays")]


def fix(s):
    for a, b in FIX:
        s = re.sub(a, b, s)
    parts = re.split(r"(<span class='code'>.*?</span>)", s)
    return "".join("<span class='code'>" + sg_cs.CA.erl_py(p[19:-7]) + "</span>" if p.startswith("<span class='code'>") else p for p in parts)


def lv(g):
    a, b = g.split("-")
    return int(b) + (6 if a == "jss" else 9)


def label(g):
    return g.upper().replace("-", " ")


def seo(g, title, short):
    s = "%s Digital Technologies: %s Worksheets (NERDC)" % (label(g), title)
    return s if len(s) <= 95 else s.replace(title, short)


def meta(g, short, what, code):
    sh = short[:1].lower() + short[1:] if short[1:2].islower() else short
    return "Free %s Digital Technologies worksheets on %s: %s. 100 practice questions with answers and a printable worksheet (NERDC curriculum)." % (label(g), sh, what)


CFG = dict(country="ng", subject="computer-science", kids=(), us=False, fix=fix, url=lambda g: URL, label=label, seo=seo, meta=meta,
           std_tail=lambda g: " (summary of the NERDC Digital Technologies curriculum, %s)" % ("Junior Secondary School" if g.startswith("jss") else "Senior Secondary School"),
           domain=lambda d, g: DOM[d],
           leak=r"\bGCSE|\bOCR\b|\bA level|Data Protection Act 2018|Computer Misuse Act|Copyright, Designs|\bUK\b|Britain|British|England|£|\bpence\b|\bCEOP\b|National Curriculum|Key Stage|Year \d|\bpupils?\b|\bAQA\b|Ofcom|\bNHS\b|Singapore|PDPA|\bAVR\b|Philippine|barangay|\bS\$|\bKS\d|South Afric|POPIA|\bSAPS\b|\bPAT\b|\bEFT\b|isiZulu|Eskom|\.za\b")


def units(g):
    n = lv(g)
    out = []
    if n <= 9:
        for u, _, kstd in KS3.UNITS(KS[n]):
            if u["slug"] in JSS_DROP:
                continue
            u = copy.copy(u)
            u["dom"] = KSD[u["dom"]]
            out.append((u, "NERDC Digital Technologies %s · %s" % (label(g), DOM[u["dom"]]), kstd))
        for s, slug, d, std in JSS_ADD.get(n, []):
            u = OWN[slug]()
            u["dom"] = d
            out.append((u, "NERDC Digital Technologies %s · %s" % (label(g), DOM[d]), std))
        return out
    src = {"G10": {u["slug"]: u for u, _, _ in GC._y10("py")}, "G11": {u["slug"]: u for u, _, _ in GC._y11("py")}}
    for s, slug, d, std in ROWS[n]:
        u = OWN[slug]() if s == "NG" else copy.copy(src[s][slug])
        u["dom"] = d
        if s in ("G10", "G11"):
            u.update(HS.OVR.get(slug, {}))
        out.append((u, "NERDC Digital Technologies %s · %s" % (label(g), DOM[d]), std))
    return out


def main():
    g = sys.argv[1]
    only = sys.argv[2:]
    n = lv(g)
    for i, (u, code, std) in enumerate(units(g)):
        sort = i + 1
        if only and u["slug"] not in only and str(sort) not in only:
            continue
        build(CFG, g, u, sort, code, std, 400000 + 1000 * n + sort, Level(d="py", cc="ng", n=n))
        print("wrote", g, u["slug"])


if __name__ == "__main__":
    main()
