# -*- coding: utf-8 -*-
"""Nigeria / Digital Technologies: our own tables and question makers.
The internet, information, emerging technologies and e-commerce tables are the South African ones (za_cs_gen) made Nigerian;
the Nigerian ICT law tables are our own."""
import re
import za_cs_gen as Z
from cs_common import nq, sq

NAMES = ["Chinedu", "Aisha", "Tunde", "Ngozi", "Emeka", "Fatima", "Bola", "Ifeoma", "Musa", "Kemi", "Uche", "Zainab"]

SUB = [(r"\blearners’", "students’"), (r"\blearners\b", "students"), (r"\blearner\b", "student"), (r"isiZulu", "Hausa"),
       (r"to the municipality", "to the electricity distribution company"), (r"in your PAT", "in your project"),
       (r"\(10 / 11 / 12\)", "(SSS 1 / SSS 2 / SSS 3)"), (r"\bcellphones\b", "mobile phones"), (r"\bcellphone\b", "mobile phone"),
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
NET_TERMS = L([r if r[0] != "a URL" else ("a URL", "the full address of a web page, such as https://www.nerdc.gov.ng/curriculum.html") for r in Z.NET_TERMS])
CONN = L(Z.CONN)
DOMAINS = ["www.nerdc.gov.ng", "www.unilag.edu.ng", "www.jumia.com.ng", "www.waecnigeria.org", "www.nitda.gov.ng", "www.nigerianstat.gov.ng"]
PATHS = ["/curriculum/digital.html", "/students/fees.html", "/phones/index.html", "/results/check.php", "/news/training.html", "/reports/population.pdf"]
TLD = {"ng": "Nigeria", "org": "an organisation"}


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
    w = [x for x in ["Nigeria", "an organisation", "a commercial company", "an educational institution"] if x != mean]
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
    return nq("A data plan gives <b>%d GB</b> a month. %s uses about <b>%d MB</b> a day. How many MB are left after %d days? (1 GB = 1 000 MB)" % (cap, name, use, days),
              left, [cap * 1024 - total, total, cap * 1000 - use], "MB", "%d × %d = %d MB used; %d 000 − %d = %d MB left." % (use, days, total, cap, total, left))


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
ECOM = L([r if r[0] != "an EFT" else ("a bank transfer", "moving money electronically from one bank account to another, for example with a banking app or USSD code") for r in Z.ECOM])
ECOM += [("a USSD code", "a short code such as *901# that you dial on any phone to use banking services without the internet"),
         ("a BVN", "the Bank Verification Number that links all of a customer’s bank accounts to their fingerprints and face")]
SHOP = L(Z.SHOP)
SHOP["an unsafe practice"].append("telling a caller your BVN and card PIN")
SHOP["a safe practice"].append("confirming the transfer alert in your own banking app before releasing goods")
ECOM_ADV = L(Z.ECOM_ADV)
ECOM_TF = L(Z.ECOM_TF)
ECOM_TF = (ECOM_TF[0] + ["USSD banking works on phones without internet access."], ECOM_TF[1] + [("You should give your BVN and PIN to anyone who says they work for your bank.", "Banks never ask for your PIN, and your BVN should be kept private.")])

# ------------------------------------------------------------ Nigerian ICT law and ethics
LAW_NG = [("the Nigeria Data Protection Act 2023", "protects personal data and sets rules for how organisations collect and use it"),
          ("the Nigeria Data Protection Commission (NDPC)", "enforces the data protection law and handles complaints about personal data"),
          ("the Cybercrimes (Prohibition, Prevention, etc.) Act 2015", "makes hacking, cyber fraud, identity theft and cyberstalking crimes"),
          ("the Copyright Act 2022", "protects creative works such as books, music, films and software"),
          ("the Nigerian Copyright Commission", "registers creative works and acts against piracy"),
          ("NITDA (National Information Technology Development Agency)", "plans and regulates the development of information technology in Nigeria"),
          ("the Nigerian Communications Commission (NCC)", "regulates telephone and internet service providers and SIM registration"),
          ("the EFCC (Economic and Financial Crimes Commission)", "investigates fraud, including internet fraud"),
          ("NIMC (National Identity Management Commission)", "issues the National Identification Number (NIN)"),
          ("the Evidence Act 2011", "allows computer-generated documents such as emails to be used as evidence in court")]

LAW_TF = (["Hacking into someone’s account is a crime under the Cybercrimes Act.", "The Nigeria Data Protection Act protects people’s personal data.",
           "Software is protected by copyright.", "Every SIM card in Nigeria must be registered and linked to the owner’s NIN.",
           "An organisation must have a lawful reason before it collects your personal data.", "Internet fraud is investigated by the EFCC."],
          [("Anything on the internet is free to copy because it is public.", "Most online work is protected by copyright."),
           ("The data protection law only applies to the government.", "It also applies to companies, schools and other organisations."),
           ("A shop may sell your phone number to anyone without asking you.", "The Nigeria Data Protection Act requires a lawful basis such as consent."),
           ("Sending threatening messages online is legal because it is only words.", "Cyberstalking and threats are crimes under the Cybercrimes Act."),
           ("An email can never be used as evidence in a Nigerian court.", "The Evidence Act 2011 allows computer-generated evidence.")])

ETH_NG = L({"an ethical action": ["asking permission before posting a friend’s photo", "acknowledging the source of a picture in your project", "using licensed software",
                                  "reporting cyberbullying to a teacher", "logging out of a shared school computer", "keeping customers’ data private"],
            "an unethical action": ["copying a classmate’s spreadsheet and handing it in as your own", "installing pirated software", "posting fake news to get more followers",
                                    "reading a friend’s messages without permission", "selling pirated films at the market", "sharing someone else’s password"]})
