# -*- coding: utf-8 -*-
"""
South Africa / Computer Applications Technology. country za, subject computer-science (name «Computer Applications Technology»), grade grade-10 · grade-11 · grade-12.
  CAPS CAT Grades 10-12: Systems Technologies, Network Technologies, Internet Technologies, Information Management, Social Implications, Solution Development.
  GCSE (uk_cs_gcse) and KS3 (uk_cs_ks3) units, the Singapore spreadsheet units and the Philippine troubleshooting unit, plus our own units (za_cs_gen).
  British English; learners; rand.
  python3 za_cs.py grade-10 [slug|n ...]      seed: 390000 + 1000 * grade + sort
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
import za_cs_gen as S

URL = "https://www.education.gov.za/Curriculum/CurriculumAssessmentPolicyStatements(CAPS)/CAPSFET.aspx"
DOM = {"SY": "Systems Technologies", "NT": "Network Technologies", "IT": "Internet Technologies", "IM": "Information Management",
       "SI": "Social Implications", "SD": "Solution Development"}

sg_cs_gen.NAMES = S.NAMES
sg_cs_gen.money = lambda c: "R%d.%02d" % (c // 100, c % 100)


def u_internet():
    return U("internet-and-e-communication", "IT", "The internet and e-communication", "Internet and e-mail",
             "ISPs and ways to connect, URLs and domain names, browsers and search engines, e-mail with Cc and Bcc, bandwidth, data caps and download times",
             "An ISP connects you; a URL finds the page", "Bandwidth is a speed in bits per second. To find a download time, change MB into megabits (× 8) and divide by Mbps.",
             "<p>An <b>ISP</b> (internet service provider) connects you to the internet over <b>fibre</b>, <b>ADSL</b>, <b>LTE/5G</b> or satellite. A <b>URL</b> such as https://www.education.gov.za/Curriculum.aspx has a "
             "<b>protocol</b> (https), a <b>domain name</b> (www.education.gov.za, where the ending za shows South Africa) and a <b>path</b> to the file. A <b>browser</b> opens web pages; a <b>search engine</b> finds them. "
             "In e-mail, <b>Cc</b> sends a copy that everyone can see and <b>Bcc</b> hides the address. <b>Bandwidth</b> is measured in bits per second (Mbps), so a 100 MB file (800 megabits) takes 80 seconds on a 10 Mbps line.</p>",
             [("How long does a 200 MB file take on a 20 Mbps line?", ["200 MB = 1 600 megabits.", "1 600 ÷ 20 = 80."], "80 seconds"),
              ("Which part of https://www.sanparks.org/kruger/maps.php is the domain name?", ["The protocol is https.", "The domain name comes before the first /."], "www.sanparks.org")],
             ["Dividing MB by Mbps without multiplying by 8.", "Thinking a browser and a search engine are the same thing.", "Using Cc when the receivers should not see each other’s addresses."],
             [("Why is fibre faster than ADSL?", "Fibre sends data as light along glass fibres, which carries far more data and loses less signal over distance than copper telephone wires."),
              ("What is a data cap?", "The largest amount of data your contract allows in a month. After that you pay more or the speed is reduced.")],
             lambda K, L: [("Internet words", [(K.P(S.NET_TERMS, "What is {k}?", "Which term means: {v}?"), 20)]),
                           ("Parts of a URL", [(K.F(S.url_q), 20)]),
                           ("Download times and data", [(K.F(S.download_q), 20)]),
                           ("Ways to connect", [(K.G(S.CONN, "Which is {g}?", "Which is NOT {g}?"), 8), (K.TF(*S.NET_TF, topic="the internet"), 12)]),
                           ("Mixed practice", [(K.P(S.NET_TERMS, "Which term means: {v}?", None), 6), (K.F(S.url_q), 7), (K.F(S.download_q), 7)])])


def u_info():
    return U("information-management", "IM", "Information management", "Information management",
             "data and information, primary and secondary sources, open and closed questions, judging whether a source is reliable, and avoiding plagiarism",
             "Check the author, the date and other sources", "Data is raw facts; information is processed data with meaning. Judge a source by its authority, currency and bias.",
             "<p><b>Data</b> is raw facts; <b>information</b> is data that has been processed so that it has meaning. You collect data from <b>primary sources</b> (your own questionnaires and interviews) "
             "and <b>secondary sources</b> (books, websites, reports). <b>Closed questions</b> give a list of answers and are easy to count; <b>open questions</b> let people answer in their own words. "
             "Judge a source by its <b>authority</b> (who wrote it), <b>currency</b> (how recent it is), <b>accuracy</b> and <b>bias</b>, and always acknowledge your sources to avoid <b>plagiarism</b>.</p>",
             [("Is “the average mark of the class is 64%” data or information?", ["The marks were processed into an average.", "It now has meaning."], "Information"),
              ("“Do you walk to school? (Yes / No)” is which kind of question?", ["It gives a list of answers to choose from."], "A closed question")],
             ["Trusting a website because it is first in the search results.", "Thinking a textbook is a primary source.", "Copying text into a task without a reference."],
             [("Why are closed questions useful in a questionnaire?", "The answers can be counted and turned into tables and graphs quickly in a spreadsheet."),
              ("How can you check if a website is biased?", "Ask who made it and why. A site that sells a product or supports one side may leave out other views.")],
             lambda K, L: [("Data or information?", [(K.G(S.DATA_INFO, "Which is {g}?", "Which is NOT {g}?"), 16), (K.TF(*S.INFO_TF, topic="data and information"), 4)]),
                           ("Sources and questions", [(K.P(S.INFO_TERMS, "What is {k}?", "Which term means: {v}?"), 20)]),
                           ("Is the source reliable?", [(K.G(S.SOURCE, "Which is {g}?", "Which is NOT {g}?"), 20)]),
                           ("Questionnaires", [(K.G(S.QTYPE, "Which is {g}?", "Which is NOT {g}?"), 10), (K.TF(*S.INFO_TF, topic="questionnaires and sources"), 10)]),
                           ("Mixed practice", [(K.P(S.INFO_TERMS, "Which term means: {v}?", None), 7), (K.G(S.SOURCE), 7), (K.G(S.DATA_INFO), 6)])])


def u_emerge():
    return U("emerging-technologies", "SY", "Emerging technologies", "Emerging technologies",
             "cloud computing, the Internet of Things, artificial intelligence and machine learning, virtual and augmented reality, 3D printing, drones, wearables and big data",
             "New technologies connect, sense and learn", "IoT devices sense and send data, AI learns from examples, AR adds to the real world and VR replaces it.",
             "<p><b>Cloud computing</b> provides storage and software over the internet. The <b>Internet of Things</b> connects everyday devices with sensors, such as smart electricity meters. "
             "<b>Artificial intelligence</b> lets computers do tasks such as recognising speech, and <b>machine learning</b> improves by learning from data. "
             "<b>Augmented reality</b> adds images to the real world seen through a camera; <b>virtual reality</b> places you in a computer-made world. "
             "Other examples are <b>3D printing</b>, <b>drones</b>, <b>wearable technology</b> and <b>big data</b>.</p>",
             [("A farm sensor switches on the irrigation when the soil is dry and sends a report to the farmer’s phone. Which technology is this?", ["A sensor measures the soil.", "The device is connected to the internet."], "The Internet of Things (IoT)")],
             ["Mixing up AR (adds to the real world) and VR (replaces it).", "Thinking files in the cloud are only on your own computer.", "Thinking AI is never wrong."],
             [("What are the risks of the Internet of Things?", "Connected devices collect personal data and can be hacked if passwords and updates are not managed."),
              ("How can drones help in South Africa?", "They can count wildlife, watch for poachers, inspect power lines and deliver medicine to remote clinics.")],
             lambda K, L: [("What is it?", [(K.P(S.EMERGE, "What is {k}?", "Which technology is {v}?"), 20)]),
                           ("Examples", [(K.G(S.EMERGE_EX, "Which is {g}?", "Which is NOT {g}?"), 20)]),
                           ("True or false?", [(K.TF(*S.EMERGE_TF, topic="emerging technologies"), 12), (K.TF(*S.EMERGE_TF, topic="new technology"), 8)]),
                           ("Technology words", [(K.P(S.EMERGE, "Which technology is {v}?", None), 10), (K.P(S.NET_TERMS, "What is {k}?"), 10)]),
                           ("Mixed practice", [(K.P(S.EMERGE, "What is {k}?", None), 7), (K.G(S.EMERGE_EX), 7), (K.G(S.ECOM_ADV, "Which is {g}?", "Which is NOT {g}?"), 6)])])


def u_ecom():
    return U("e-commerce-and-online-banking", "IT", "E-commerce and online banking", "E-commerce",
             "buying and selling online, EFTs, OTPs and two-factor authentication, digital certificates, phishing and pharming, and safe online shopping",
             "Never share your OTP", "Check for https and the padlock, use two-factor authentication and never give an OTP or password to anyone who contacts you.",
             "<p><b>E-commerce</b> is buying and selling over the internet, and <b>online banking</b> lets you pay with an <b>EFT</b>. Banks protect you with <b>two-factor authentication</b> and <b>OTPs</b> (one-time PINs). "
             "<b>https</b> and the padlock show that the connection is encrypted, and a <b>digital certificate</b> shows that the site is real. "
             "Criminals use <b>phishing</b> (fake messages) and <b>pharming</b> (fake websites) to steal banking details, so never share your OTP and check your statements.</p>",
             [("A caller says he is from your bank and asks for the OTP you just received. What should you do?", ["Banks never ask for OTPs.", "The OTP would let him approve a payment."], "Refuse and end the call")],
             ["Thinking the padlock means the shop is honest.", "Paying a stranger with an EFT before seeing the goods.", "Thinking phishing messages always look fake."],
             [("What is the difference between phishing and pharming?", "Phishing tricks you with a fake message and link; pharming redirects you to a fake website even when you type the correct address."),
              ("Why is two-factor authentication safer?", "A criminal who steals your password still needs the code sent to your phone.")],
             lambda K, L: [("E-commerce words", [(K.P(S.ECOM, "What is {k}?", "Which term means: {v}?"), 20)]),
                           ("Safe or unsafe?", [(K.G(S.SHOP, "Which is {g}?", "Which is NOT {g}?"), 20)]),
                           ("Advantages and disadvantages", [(K.G(S.ECOM_ADV, "Which is {g}?", "Which is NOT {g}?"), 14), (K.TF(*S.ECOM_TF, topic="online shopping"), 6)]),
                           ("True or false?", [(K.TF(*S.ECOM_TF, topic="online banking"), 12), (K.P(F.THREAT, "What is {k}?"), 8)]),
                           ("Mixed practice", [(K.P(S.ECOM, "Which term means: {v}?", None), 7), (K.G(S.SHOP), 7), (K.G(S.ECOM_ADV), 6)])])


def u_law():
    return U("south-african-ict-law-and-ethics", "SI", "South African ICT law and ethics", "ICT law and ethics",
             "POPIA and the Information Regulator, the Cybercrimes Act, ECTA, the Copyright Act, PAIA and RICA, and ethical use of computers",
             "Laws protect data, people and creators", "POPIA protects personal information, the Cybercrimes Act makes hacking a crime and copyright protects creative work.",
             "<p>Important South African laws: <b>POPIA</b> (Protection of Personal Information Act 4 of 2013), enforced by the <b>Information Regulator</b>; the <b>Cybercrimes Act 19 of 2020</b> (hacking, cyber fraud, harmful messages); "
             "<b>ECTA</b> (electronic documents, signatures and online shopping); the <b>Copyright Act 98 of 1978</b>; <b>PAIA</b> (access to information); and <b>RICA</b> (SIM card registration). "
             "Ethical users acknowledge sources, use licensed software and respect other people’s privacy.</p>",
             [("A shop sells its customers’ cellphone numbers to a marketing company without asking. Which law is broken?", ["The numbers are personal information.", "They were shared without consent."], "POPIA")],
             ["Thinking anything online is free to copy.", "Thinking POPIA applies only to the government.", "Thinking a virus is legal if no money is stolen."],
             [("Can I use a picture from the internet in my PAT?", "Only if you have permission or the licence allows it, and you must acknowledge the source."),
              ("What is the digital divide?", "The gap between people who have good access to computers and the internet and people who do not, for example in rural areas.")],
             lambda K, L: [("Laws and bodies", [(K.P(S.LAW_ZA, "What does {k} do?", "Which law or body {v}?"), 20)]),
                           ("Ethical or not?", [(K.G(S.ETH_ZA, "Which is {g}?", "Which is NOT {g}?"), 20)]),
                           ("True or false?", [(K.TF(*S.LAW_TF, topic="ICT laws"), 12), (K.TF(*S.LAW_TF, topic="the law and computers"), 8)]),
                           ("Threats and issues", [(K.P(F.THREAT, "What is {k}?"), 10), (K.G(F.ETHICS, "Which is {g}?", "Which is NOT {g}?"), 10)]),
                           ("Mixed practice", [(K.P(S.LAW_ZA, "What does {k} do?", None), 7), (K.G(S.ETH_ZA), 7), (K.G(F.ETHICS), 6)])])


def u_trouble():
    u = ph_cs.u_trouble()
    u["faq"] = [u["faq"][0], ("What is the difference between a surge protector and a UPS?",
                              "A surge protector blocks sudden voltage spikes; an uninterruptible power supply (UPS) also has a battery that keeps the computer running long enough to shut down safely during load shedding.")]
    u["think"] = u["think"].replace("with an AVR or UPS", "with a surge protector or UPS")
    return u


OWN = {"internet-and-e-communication": u_internet, "information-management": u_info, "emerging-technologies": u_emerge,
       "e-commerce-and-online-banking": u_ecom, "south-african-ict-law-and-ethics": u_law, "hardware-troubleshooting-and-maintenance": u_trouble,
       "spreadsheets-and-functions": sg_cs.u_sheet1, "spreadsheet-lookups-and-what-if-analysis": sg_cs.u_sheet2}

ROWS = {
    10: [("G10", "systems-architecture", "SY", "Describe the components of a computer system, such as the CPU, and the factors that affect performance."),
         ("G10", "memory-and-storage", "SY", "Describe types of memory and storage, and compare their capacity, speed, cost and portability."),
         ("G10", "systems-software", "SY", "Explain the functions of the operating system and utility software, and manage files and folders."),
         ("G10", "units-binary-and-hexadecimal", "SY", "Use units of storage and represent numbers in binary and hexadecimal."),
         ("G10", "networks-and-topologies", "NT", "Describe types of networks, network hardware and the advantages and disadvantages of networks."),
         ("ZA", "internet-and-e-communication", "IT", "Describe internet connections and services, URLs, browsers and search engines, e-mail and data costs."),
         ("ZA", "spreadsheets-and-functions", "SD", "Use spreadsheet formulas and functions such as SUM, AVERAGE, MAX, MIN, ROUND, INT, IF and COUNTIF."),
         ("KS3", "html-and-css", "SD", "Create simple web pages with HTML tags, hyperlinks and images."),
         ("KS3", "online-safety-and-digital-citizenship", "SI", "Use ICTs safely and responsibly: protect personal information, avoid cyberbullying and manage your digital footprint.")],
    11: [("G10", "characters-images-and-sound", "SY", "Describe how text, images and sound are represented and calculate file sizes."),
         ("G10", "compression", "SY", "Compare lossy and lossless compression and common file formats."),
         ("G10", "protocols-and-layers", "NT", "Describe network and internet protocols such as TCP/IP, HTTP, HTTPS, FTP and e-mail protocols."),
         ("G10", "network-security", "NT", "Identify threats to networks and data, and the security measures that protect them."),
         ("ZA", "spreadsheet-lookups-and-what-if-analysis", "SD", "Use lookup functions, absolute and relative cell references and what-if analysis in spreadsheets."),
         ("KS3", "databases-and-sql", "SD", "Create database tables with fields and records, and query a database with criteria."),
         ("ZA", "information-management", "IM", "Collect data with questionnaires, use primary and secondary sources, judge the reliability of information and avoid plagiarism."),
         ("ZA", "south-african-ict-law-and-ethics", "SI", "Describe the legal and ethical issues of ICTs, including POPIA, the Cybercrimes Act, ECTA and copyright.")],
    12: [("ZA", "emerging-technologies", "SY", "Describe emerging technologies such as cloud computing, the Internet of Things, AI, virtual and augmented reality and 3D printing."),
         ("ZA", "hardware-troubleshooting-and-maintenance", "SY", "Diagnose and solve common hardware and software problems, and carry out preventive maintenance."),
         ("ZA", "e-commerce-and-online-banking", "IT", "Describe e-commerce and online banking, and the measures that make online transactions safe."),
         ("KS3", "encryption", "NT", "Explain encryption, digital certificates and how data is kept secure when it is sent."),
         ("G11", "sql-and-records", "SD", "Store data in tables with records and fields, and search a database with queries."),
         ("KS3", "cyber-security", "SI", "Identify cyber threats such as malware, phishing and social engineering, and ways to protect against them.")],
}

FIX = [(r"serious concerns can be reported to CEOP", "serious concerns can be reported to the police (SAPS) or Childline South Africa on 116"), (r"a surge protector or an AVR", "a surge protector or a UPS"), (r"An AVR or UPS protects", "A UPS or a surge protector protects"), (r"\bpupils\b", "learners"), (r"\bpupil\b", "learner"), (r"\bPupils\b", "Learners"), (r"\bmobile phones?\b", lambda m: "cellphones" if m.group(0).endswith("s") else "cellphone"),
       (r"(?<![A-Za-z$])\$(\d)", r"R\1"), (r"\bdenary\b", "decimal"), (r"\bDenary\b", "Decimal"),
       (r"GCSE specifications use 1,000 for a kilobyte; 1,024 is usually also accepted\.", "Many courses use 1 000 for a kilobyte (the SI prefix); 1 024 bytes is called a kibibyte and is also used."),
       (r"the postcode matches a pattern such as AA9 9AA", "the postal code has exactly 4 digits, such as 2001"), (r"\bpostcode", "postal code"),
       (r"\bMum\b", "Mother"), (r"\bmum\b", "mother"), (r"\bmaths\b", "mathematics"), (r"\bcomputing lessons?\b", "CAT lessons")]


def fix(s):
    for a, b in FIX:
        s = re.sub(a, b, s)
    parts = re.split(r"(<span class='code'>.*?</span>|<table.*?</table>)", s)
    out = []
    for p in parts:
        if p.startswith("<span class='code'>"):
            p = "<span class='code'>" + sg_cs.CA.erl_py(p[19:-7]) + "</span>"
        elif not p.startswith("<table"):
            p = re.sub(r"(?<![\d.,])(\d{1,3}),(\d{3})(?![\d,])", "\\1\u00a0\\2", p)
            p = re.sub(r"(?<![\d.,])(\d{1,3}),(\d{3}),(\d{3})(?![\d,])", "\\1\u00a0\\2\u00a0\\3", p)
        out.append(p)
    return "".join(out)


def lv(g):
    return int(g.split("-")[1])


def seo(g, title, short):
    s = "Grade %d CAT: %s Worksheets (CAPS)" % (lv(g), title)
    return s if len(s) <= 95 else s.replace(title, short)


def meta(g, short, what, code):
    sh = short[:1].lower() + short[1:] if short[1:2].islower() else short
    return "Free Grade %d Computer Applications Technology (CAT) worksheets on %s: %s. 100 practice questions with answers and a printable worksheet (CAPS)." % (lv(g), sh, what)


CFG = dict(country="za", subject="computer-science", kids=(), us=False, fix=fix, url=lambda g: URL, label=lambda g: "Grade %d" % lv(g), seo=seo, meta=meta,
           std_tail=lambda g: " (summary of the CAPS Computer Applications Technology curriculum, Grades 10–12)",
           domain=lambda d, g: DOM[d],
           leak=r"\bGCSE|\bOCR\b|\bA level|Data Protection Act|Computer Misuse Act|Copyright, Designs|\bUK\b|Britain|British|England|£|\bpence\b|\bCEOP\b|National Curriculum|Key Stage|Year \d|\bpupils?\b|\bAQA\b|Ofcom|\bNHS\b|Singapore|PDPA|\bAVR\b|Philippine|barangay|\bS\$|\bKS\d")


def units(g):
    n = lv(g)
    src = {"G10": {u["slug"]: u for u, _, _ in GC._y10("py")}, "G11": {u["slug"]: u for u, _, _ in GC._y11("py")}}
    ks3 = {}
    for y in ("year-7", "year-8", "year-9"):
        ks3.update({u["slug"]: u for u, _, _ in KS3.UNITS(y)})
    src["KS3"] = ks3
    out = []
    for s, slug, d, std in ROWS[n]:
        u = OWN[slug]() if s == "ZA" else copy.copy(src[s][slug])
        u["dom"] = d
        if s in ("G10", "G11"):
            u.update(HS.OVR.get(slug, {}))
        out.append((u, "CAPS CAT Grade %d · %s" % (n, DOM[d]), std))
    return out


def main():
    g = sys.argv[1]
    only = sys.argv[2:]
    n = lv(g)
    for i, (u, code, std) in enumerate(units(g)):
        sort = i + 1
        if only and u["slug"] not in only and str(sort) not in only:
            continue
        build(CFG, g, u, sort, code, std, 390000 + 1000 * n + sort, Level(d="py", cc="za", n=n))
        print("wrote", g, u["slug"])


if __name__ == "__main__":
    main()
