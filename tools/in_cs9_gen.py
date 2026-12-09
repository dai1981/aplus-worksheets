# -*- coding: utf-8 -*-
"""India / Computer Applications (CBSE 165), Class 9–10: our own tables and question makers.
The internet, information, emerging technologies and e-commerce tables are the South African ones (za_cs_gen) made Indian;
the Indian IT law tables are our own."""
import re
import za_cs_gen as Z
from cs_common import nq, sq

NAMES = ["Aarav", "Priya", "Rohan", "Ananya", "Kabir", "Diya", "Arjun", "Meera", "Ishaan", "Sneha", "Rahul", "Kavya"]

SUB = [(r"\blearners’", "students’"), (r"\blearners\b", "students"), (r"\blearner\b", "student"), (r"isiZulu", "Hindi"),
       (r"to the municipality", "to the electricity board"), (r"in your PAT", "in your project"),
       (r"\(10 / 11 / 12\)", "(Class 9 / Class 10 / Class 11)"), (r"\bcellphones\b", "mobile phones"), (r"\bcellphone\b", "mobile phone"),
       (r"with an EFT", "by bank transfer"), (r"in your lounge", "in your living room"), (r"\bSMSes\b", "text messages")]


def L(x):
    if isinstance(x, str):
        for a, b in SUB:
            x = re.sub(a, b, x)
        return x
    if isinstance(x, tuple):
        return tuple(L(i) for i in x)
    if isinstance(x, list):
        return [L(i) for i in x]
    if isinstance(x, dict):
        return {L(k): L(v) for k, v in x.items()}
    return x


# ------------------------------------------------------------ internet technologies
NET_TERMS = L([r if r[0] != "a URL" else ("a URL", "the full address of a web page, such as https://www.cbse.gov.in/curriculum.html") for r in Z.NET_TERMS])
CONN = L(Z.CONN)
DOMAINS = ["www.cbse.gov.in", "www.du.ac.in", "www.flipkart.com", "www.isro.gov.in", "www.irctc.co.in", "www.digitalindia.gov.in"]
PATHS = ["/curriculum/syllabus.html", "/students/fees.html", "/mobiles/index.html", "/missions/chandrayaan.html", "/trains/booking.php", "/reports/programme.pdf"]
TLD = {"in": "India", "com": "a commercial company"}


def url_q(R):
    i = R.randrange(len(DOMAINS))
    proto = R.choice(["https", "http"])
    url = "%s://%s%s" % (proto, DOMAINS[i], PATHS[i])
    part = R.randrange(4)
    if part == 0:
        return sq("In the URL <b>%s</b>, which part is the <b>protocol</b>?" % url, proto, [DOMAINS[i], PATHS[i], DOMAINS[i].split(".")[-1]],
                  "The protocol comes before ://. It is %s." % proto)
    if part == 1:
        return sq("In the URL <b>%s</b>, which part is the <b>domain name</b>?" % url, DOMAINS[i], [proto, PATHS[i], PATHS[i].split("/")[-1]],
                  "The domain name is the part after :// and before the first /: %s." % DOMAINS[i])
    if part == 2:
        return sq("In the URL <b>%s</b>, which part is the <b>file name</b>?" % url, PATHS[i].split("/")[-1], [DOMAINS[i], proto, PATHS[i].split("/")[1]],
                  "The file name is the last part of the path: %s." % PATHS[i].split("/")[-1])
    tld = DOMAINS[i].split(".")[-1]
    mean = TLD[tld]
    w = [x for x in ["India", "an organisation", "a commercial company", "an educational institution"] if x != mean]
    return sq("In the URL <b>%s</b>, what does the top-level domain <b>%s</b> at the end of the domain name show?" % (url, tld), mean, w, "The ending %s shows %s." % (tld, mean))


def download_q(R):
    if R.random() < 0.5:
        mb = R.choice([50, 100, 200, 250, 400, 500, 800, 1000])
        mbps = R.choice([5, 10, 20, 25, 50, 100])
        t = mb * 8 / mbps
        if t != int(t):
            return None
        t = int(t)
        return nq("A file of <b>%d MB</b> is downloaded on a <b>%d Mbps</b> connection. About how many seconds does it take?" % (mb, mbps), t,
                  [mb // mbps if mb % mbps == 0 else None, t * 8, t // 2 if t % 2 == 0 else None, t + mbps], "seconds",
                  "1 byte = 8 bits, so %d MB = %d megabits; %d ÷ %d = %d seconds." % (mb, mb * 8, mb * 8, mbps, t))
    cap = R.choice([10, 20, 30, 50])
    use = R.choice([150, 200, 250, 400, 500])
    days = R.choice([5, 10, 15, 20])
    name = R.choice(NAMES)
    total = use * days
    left = cap * 1000 - total
    if left <= 0:
        return None
    return nq("A data plan gives <b>%d GB</b> a month. %s uses about <b>%d MB</b> a day. How many MB are left after %d days? (1 GB = 1,000 MB)" % (cap, name, use, days),
              left, [cap * 1024 - total, total, cap * 1000 - use], "MB", "%d × %d = %d MB used; {:,} − %d = %d MB left.".format(cap * 1000) % (use, days, total, total, left))


NET_TF = L(Z.NET_TF)
NET_TF = (NET_TF[0], [(a.replace("cellphone data bundle", "mobile data plan"), b.replace("cellphone bundle", "mobile data plan")) for a, b in NET_TF[1]])

# ------------------------------------------------------------ information management
DATA_INFO = L(Z.DATA_INFO)
INFO_TERMS = L(Z.INFO_TERMS)
SOURCE = L(Z.SOURCE)
QTYPE = L(Z.QTYPE)
INFO_TF = L(Z.INFO_TF)

# ------------------------------------------------------------ emerging technologies
EMERGE = L(Z.EMERGE)
EMERGE_EX = L(Z.EMERGE_EX)
EMERGE_TF = L(Z.EMERGE_TF)

# ------------------------------------------------------------ e-commerce and online banking
ECOM = L([r if r[0] != "an EFT" else ("a bank transfer", "moving money electronically from one bank account to another, for example by NEFT or IMPS") for r in Z.ECOM])
ECOM += [("UPI", "the Unified Payments Interface, which sends money instantly between bank accounts with a mobile app or a QR code"),
         ("a UPI PIN", "the secret number you enter to approve a UPI payment; you never need it to receive money")]
SHOP = L(Z.SHOP)
SHOP["an unsafe practice"].append("entering your UPI PIN to “receive” money from a stranger")
SHOP["a safe practice"].append("checking the payment in your own bank app before handing over goods")
ECOM_ADV = L(Z.ECOM_ADV)
ECOM_TF = L(Z.ECOM_TF)
ECOM_TF = (ECOM_TF[0] + ["You do not need to enter your UPI PIN to receive money."], ECOM_TF[1] + [("You should tell your OTP to anyone who says they work for your bank.", "Banks never ask for your OTP or PIN.")])

# ------------------------------------------------------------ Indian IT law and cyber ethics
LAW_IN = [("the Information Technology Act, 2000", "gives legal recognition to electronic records and makes hacking and identity theft crimes"),
          ("the Digital Personal Data Protection Act, 2023", "protects personal data and needs consent before organisations use it"),
          ("the Copyright Act, 1957", "protects creative works such as books, music, films and software"),
          ("CERT-In", "the national agency that responds to cyber security incidents"),
          ("the National Cyber Crime Reporting Portal", "the website cybercrime.gov.in where people can report cyber crimes"),
          ("the helpline 1930", "the number to call at once after losing money in an online fraud"),
          ("the Data Protection Board of India", "handles complaints when personal data is misused"),
          ("a digital signature", "proves who signed an electronic document and that it was not changed"),
          ("a patent", "protects a new invention for a fixed number of years"),
          ("a trademark", "protects a brand name or logo")]

LAW_TF = (["Hacking into someone’s account is a crime under the IT Act, 2000.", "The Digital Personal Data Protection Act protects people’s personal data.",
           "Software is protected by copyright.", "Online fraud can be reported on cybercrime.gov.in.",
           "An organisation should ask for consent before it uses your personal data.", "The IT Act gives legal recognition to digital signatures."],
          [("Anything on the internet is free to copy because it is public.", "Most online work is protected by copyright."),
           ("The data protection law only applies to the government.", "It also applies to companies, schools and other organisations."),
           ("A shop may sell your phone number to anyone without asking you.", "The Digital Personal Data Protection Act needs consent."),
           ("Sending threatening messages online is legal because it is only words.", "Cyber stalking and threats are crimes."),
           ("A patent protects a brand logo.", "A trademark protects a logo; a patent protects an invention.")])

ETH_IN = L({"an ethical action": ["asking permission before posting a friend’s photo", "acknowledging the source of a picture in your project", "using licensed software",
                                  "reporting cyberbullying to a teacher", "logging out of a shared school computer", "keeping customers’ data private"],
            "an unethical action": ["copying a classmate’s project and handing it in as your own", "installing pirated software", "posting fake news to get more followers",
                                    "reading a friend’s messages without permission", "selling pirated films", "sharing someone else’s password"]})
