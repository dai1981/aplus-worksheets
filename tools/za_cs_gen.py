# -*- coding: utf-8 -*-
"""South Africa / Computer Applications Technology (CAPS CAT Grades 10-12): our own tables and question makers.
Internet technologies, information management, emerging technologies, e-commerce and South African ICT law."""
from cs_common import nq, sq

NAMES = ["Thabo", "Lerato", "Sipho", "Naledi", "Pieter", "Anika", "Ayanda", "Zanele", "Johan", "Kagiso", "Mpho", "Fatima"]

# ------------------------------------------------------------ internet technologies
NET_TERMS = [("an ISP", "a company that connects homes and businesses to the internet"),
             ("a URL", "the full address of a web page, such as https://www.education.gov.za/Curriculum.aspx"),
             ("a web browser", "the program used to open and view web pages"),
             ("a search engine", "a website that finds web pages that contain the words you type"),
             ("bandwidth", "the amount of data that a connection can carry per second"),
             ("a data cap", "the largest amount of data you may use in a month on your contract"),
             ("a hotspot", "a place or device that shares a Wi-Fi internet connection"),
             ("fibre", "a fast wired connection that sends data as pulses of light"),
             ("LTE (4G)", "a fast mobile connection used by cellphones"),
             ("cloud storage", "saving files on servers on the internet so that you can open them from any device"),
             ("Bcc in an email", "sends a copy to people whose addresses the other receivers cannot see"),
             ("Cc in an email", "sends a copy to people whose addresses all the receivers can see"),
             ("an attachment", "a file that is sent together with an email"),
             ("a hyperlink", "text or a picture that opens another web page when you click it")]

CONN = {"a wired connection": ["fibre", "ADSL over a telephone line", "an Ethernet cable to the router"],
        "a wireless connection": ["LTE (4G)", "5G", "Wi-Fi", "satellite internet", "a cellphone hotspot"]}

DOMAINS = ["www.education.gov.za", "www.sanparks.org", "www.wits.ac.za", "www.takealot.com", "www.news24.com", "www.capetown.gov.za"]
PATHS = ["/Curriculum/NSC.aspx", "/kruger/maps.php", "/students/fees.html", "/books/index.html", "/sport/rugby.html", "/services/water.html"]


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
    mean = {"za": "South Africa", "org": "an organisation", "com": "a commercial company"}[tld]
    w = [x for x in ["South Africa", "an organisation", "a commercial company", "an educational institution"] if x != mean]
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
    total = use * days
    left = cap * 1000 - total
    if left <= 0:
        return None
    return nq("A data contract gives <b>%d GB</b> a month. Naledi uses about <b>%d MB</b> a day. How many MB are left after %d days? (1 GB = 1 000 MB)" % (cap, use, days),
              left, [cap * 1024 - total, total, cap * 1000 - use], "MB", "%d × %d = %d MB used; %d 000 − %d = %d MB left." % (use, days, total, cap, total, left))


NET_TF = (["An ISP connects you to the internet.", "Fibre is usually faster than ADSL.", "Bcc hides the addresses of the other receivers.",
           "A URL that starts with https uses an encrypted connection.", "Bandwidth is measured in bits per second.", "Cloud storage lets you open your files from any device with internet access."],
          [("A web browser and a search engine are the same thing.", "The browser is the program; a search engine is a website you open in it."),
           ("Bandwidth is measured in megabytes of storage.", "It is a speed, measured in bits per second, such as Mbps."),
           ("Cc hides the other receivers’ addresses.", "Cc shows them; Bcc hides them."),
           ("Data you use on Wi-Fi at home always counts against your cellphone data bundle.", "Data on home Wi-Fi uses the home connection, not the cellphone bundle."),
           ("A hotspot can only be a public building.", "A cellphone can also share its connection as a hotspot.")])

# ------------------------------------------------------------ information management
DATA_INFO = {"data": ["the number 37", "a list of learners’ surnames", "the readings from a rain gauge", "answers on a questionnaire before they are counted"],
             "information": ["the average mark of the class is 64%", "a graph showing that rainfall increased in March", "a report that most learners walk to school",
                             "a table of the top five sellers in the tuck shop"]}

INFO_TERMS = [("a primary source", "information you collect yourself, for example with a questionnaire or an interview"),
              ("a secondary source", "information that someone else has already collected, such as a book or a website"),
              ("an open question", "a question that the person answers in their own words"),
              ("a closed question", "a question with a set list of answers to choose from"),
              ("a target audience", "the group of people that a report or survey is meant for"),
              ("bias", "information that favours one side and does not give a fair picture"),
              ("currency of a source", "how up to date the information is"),
              ("authority of a source", "whether the author or organisation is an expert that can be trusted"),
              ("a sample", "the smaller group of people who are asked in a survey"),
              ("plagiarism", "using someone else’s work as your own without acknowledging it")]

SOURCE = {"a sign of a reliable source": ["the author and their qualifications are given", "the page was updated this year", "other trusted sources give the same facts",
                                          "the website belongs to a government department or university", "the facts have references"],
          "a sign of an unreliable source": ["there is no author or date", "the page is full of spelling mistakes and adverts", "the facts cannot be found anywhere else",
                                             "the website is selling the product it praises", "the headline is shocking but the article is vague"]}

QTYPE = {"an open question": ["What do you like most about the school library?", "How could the tuck shop be improved?", "Why do you use social media?"],
         "a closed question": ["Do you walk to school? (Yes / No)", "How many hours do you sleep? (less than 6 / 6–8 / more than 8)", "Which grade are you in? (10 / 11 / 12)"]}

INFO_TF = (["A questionnaire is a primary source.", "Closed questions are easier to count and graph than open questions.", "Information is data that has been processed so that it has meaning.",
            "The date of a web page helps you judge if it is current.", "A sample should represent the whole group."],
           [("A website is always reliable if it appears first in the search results.", "The order of search results does not show reliability."),
            ("Data and information mean exactly the same.", "Data is raw facts; information is processed data with meaning."),
            ("An open question gives a list of answers to choose from.", "That is a closed question."),
            ("Copying a paragraph from a website into your report is fine without a reference.", "That is plagiarism; you must acknowledge the source."),
            ("A textbook is a primary source.", "It is a secondary source.")])

# ------------------------------------------------------------ emerging technologies
EMERGE = [("cloud computing", "using software, storage and processing power over the internet instead of on your own computer"),
          ("the Internet of Things (IoT)", "everyday devices with sensors that are connected to the internet and send data"),
          ("artificial intelligence (AI)", "computer systems that do tasks that normally need human intelligence, such as recognising speech"),
          ("virtual reality (VR)", "a computer-made 3D world that you enter with a headset"),
          ("augmented reality (AR)", "computer images added on top of the real world seen through a camera"),
          ("3D printing", "building an object layer by layer from a digital design"),
          ("a drone", "an aircraft without a pilot on board that is flown by remote control or software"),
          ("wearable technology", "devices worn on the body, such as a fitness tracker or a smartwatch"),
          ("location-based services", "apps that use GPS to give information about where you are"),
          ("big data", "very large sets of data that are analysed to find patterns"),
          ("machine learning", "a kind of AI in which a computer improves by learning from examples"),
          ("a blockchain", "a shared digital record of transactions that is very hard to change")]

EMERGE_EX = {"an example of IoT": ["a smart meter that sends electricity use to the municipality", "a fridge that tells you when the milk is finished",
                                   "a sensor that waters a farm when the soil is dry", "a smart doorbell with a camera"],
             "an example of AI": ["a chatbot that answers customers’ questions", "an app that translates isiZulu speech into English", "a spam filter that learns which emails are junk",
                                  "a phone that unlocks when it recognises your face"],
             "an example of AR or VR": ["a game that shows creatures on the street through the phone camera", "a headset that lets learners walk through a 3D model of the heart",
                                        "an app that shows how a sofa would look in your lounge", "a flight simulator for training pilots"]}

EMERGE_TF = (["IoT devices collect data with sensors.", "Cloud computing needs an internet connection.", "AR adds computer images to the real world.",
              "Machine learning is a kind of artificial intelligence.", "A 3D printer builds an object layer by layer.", "Location-based services use GPS."],
             [("Virtual reality adds images on top of the real world.", "That is augmented reality; VR replaces the real world with a computer-made one."),
              ("Files saved in the cloud are stored only on your own hard drive.", "They are stored on servers on the internet."),
              ("A drone always needs a pilot on board.", "A drone has no pilot on board."),
              ("AI systems can never make mistakes.", "AI can be wrong, especially if it learned from biased or poor data."),
              ("IoT devices cannot be hacked.", "Connected devices can be attacked if they are not secured.")])

# ------------------------------------------------------------ e-commerce and online banking
ECOM = [("e-commerce", "buying and selling goods and services over the internet"),
        ("online banking", "managing a bank account and making payments over the internet"),
        ("an EFT", "an electronic funds transfer from one bank account to another"),
        ("an OTP", "a one-time PIN sent to your cellphone to confirm a transaction"),
        ("two-factor authentication", "logging in with two different things, such as a password and a code on your phone"),
        ("a digital certificate", "proves that a website really belongs to the company it says it is"),
        ("the padlock and https", "show that the connection between your browser and the website is encrypted"),
        ("phishing", "fake emails or SMSes that try to trick you into giving your banking details"),
        ("pharming", "sending you to a fake website even when you type the correct address"),
        ("a digital wallet", "an app that stores payment cards on your phone so that you can pay by tapping"),
        ("a chargeback", "asking your bank to reverse a card payment for goods that never arrived")]

SHOP = {"a safe practice": ["checking for https and the padlock before paying", "using a strong, different password for your banking app", "logging out after online banking",
                            "checking your bank statement for payments you did not make", "typing the bank’s address yourself instead of clicking a link", "keeping your OTP to yourself"],
        "an unsafe practice": ["giving your OTP to a caller who says they are from the bank", "paying a seller you do not know with an EFT before seeing the goods",
                               "doing online banking on a public computer and saving the password", "clicking a link in an SMS that says your account is blocked",
                               "using the same password for every website", "sending a photo of your bank card to a seller"]}

ECOM_ADV = {"an advantage of e-commerce": ["you can shop at any time of the day", "it is easy to compare prices", "the goods are delivered to your door",
                                           "small businesses can sell all over the country"],
            "a disadvantage of e-commerce": ["you cannot touch or try the goods before buying", "you have to wait for delivery", "there is a risk of online fraud",
                                             "people without internet access are left out"]}

ECOM_TF = (["A bank will never ask you for your OTP over the phone.", "Two-factor authentication makes an account harder to hack.", "Online shops let you compare prices quickly.",
            "A digital certificate helps you trust that a website is real.", "You should check your bank statement regularly."],
           [("The padlock means that the shop will deliver your goods.", "It only shows that the connection is encrypted."),
            ("Phishing messages always contain spelling mistakes.", "Many phishing messages look very real."),
            ("An OTP can be used again for the next payment.", "A one-time PIN works only once."),
            ("Pharming needs you to click a link in an email.", "Pharming can send you to a fake site even when you type the correct address."),
            ("E-commerce is only for large companies.", "Small businesses and individuals also sell online.")])

# ------------------------------------------------------------ South African ICT law and ethics
LAW_ZA = [("POPIA (Protection of Personal Information Act 4 of 2013)", "protects personal information and sets rules for how organisations collect and use it"),
          ("the Information Regulator", "enforces POPIA and handles complaints about personal information"),
          ("the Cybercrimes Act 19 of 2020", "makes hacking, cyber fraud and sending harmful data messages crimes"),
          ("ECTA (Electronic Communications and Transactions Act 25 of 2002)", "gives electronic documents and signatures legal value and protects online shoppers"),
          ("the Copyright Act 98 of 1978", "protects creative works such as books, music, pictures and software"),
          ("PAIA (Promotion of Access to Information Act)", "gives people the right to ask for information held by public and private bodies"),
          ("RICA", "requires every SIM card to be registered to its owner"),
          ("the Films and Publications Act", "makes it a crime to share private sexual photos or videos of a person without consent")]

LAW_TF = (["Hacking into someone’s account is a crime under the Cybercrimes Act.", "POPIA protects people’s personal information.",
           "Software is protected by copyright.", "Every SIM card in South Africa must be registered under RICA.",
           "An organisation must have a lawful reason before it collects your personal information.", "Sharing a private intimate photo of someone without consent is a crime."],
          [("Anything on the internet is free to copy because it is public.", "Most online work is protected by copyright."),
           ("POPIA only applies to the government.", "It also applies to companies, schools and other organisations."),
           ("A shop may sell your cellphone number to anyone without asking you.", "POPIA requires consent and a lawful purpose."),
           ("Spreading a computer virus is legal if no money is stolen.", "Sending harmful data or code is a crime under the Cybercrimes Act."),
           ("An email can never be used as evidence in a South African court.", "ECTA gives electronic documents legal value.")])

ETH_ZA = {"an ethical action": ["asking permission before posting a friend’s photo", "acknowledging the source of a picture in your PAT", "using licensed software",
                                "reporting cyberbullying to a teacher", "logging out of a shared school computer", "keeping customers’ data private"],
          "an unethical action": ["copying a classmate’s spreadsheet and handing it in as your own", "installing pirated software", "posting fake news to get more followers",
                                  "reading a friend’s messages without permission", "using a school computer to download pirated films", "sharing someone else’s password"]}
