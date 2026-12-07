# -*- coding: utf-8 -*-
"""
Philippines / ICT. country ph, subject computer-science (name «ICT»), grade grade-11 · grade-12.
  DepEd Strengthened Senior High School curriculum: the computing electives are in the TechPro cluster
  «ICT Support and Computer Programming Technologies».
  Grade 11: Computer Programming (Java) — the AP CSA units (us_cs_csa, Java).
  Grade 12: Computer Systems Servicing — GCSE units (systems, networks, security) and our own units (ph_cs_gen):
            computer assembly and tools, network cabling and IP, servers and services, troubleshooting, Philippine ICT law.
  python3 ph_cs.py grade-11 [slug|n ...]      seed: 380000 + 1000 * grade + sort
"""
import re
import sys
import copy
from cs_common import build, Level, U
import cs_facts as F
import uk_cs_gcse as GC
import us_cs_hs as HS
import us_cs_csa as CSA
import ph_cs_gen as S
import cs_common

URL = "https://www.deped.gov.ph/strengthened-shs-program/"
COURSE = {11: "Computer Programming (Java)", 12: "Computer Systems Servicing"}
DOM = {"U1": "Java Fundamentals and Objects", "U2": "Selection and Iteration", "U3": "Classes and Methods", "U4": "Arrays, Algorithms and Files",
       "IC": "Installing and Configuring Computer Systems", "NW": "Setting Up Computer Networks", "SV": "Setting Up Computer Servers",
       "MT": "Maintaining Computer Systems and Networks", "OH": "Safety, Ethics and ICT Law"}


def u_assembly():
    return U("computer-assembly-and-tools", "IC", "Computer assembly, tools and safety", "Computer assembly",
             "the parts of a computer, the tools of a computer technician, safe work practices and the steps for assembling a computer",
             "Unplug, ground yourself, then assemble", "Turn off and unplug the computer and wear an anti-static wrist strap. Install the CPU, cooler and RAM on the motherboard before it goes into the case.",
             "<p>A technician first prepares a clean work area and the right <b>tools</b>: a Phillips screwdriver, an <b>anti-static wrist strap</b> and mat, a multimeter, a crimping tool and a LAN cable tester. "
             "<b>Static electricity</b> can destroy chips, so you ground yourself and hold parts by their edges. "
             "Assembly order: install the <b>CPU</b>, thermal paste and <b>heat sink</b>, and the <b>RAM</b> on the motherboard; mount the <b>motherboard</b> and the <b>power supply</b> in the case; "
             "install the drives and expansion cards; connect the power and data cables; then close the case and check the <b>POST</b> when you turn it on.</p>",
             [("Which tool keeps static electricity from damaging the RAM while you install it?", ["Static builds up on your body.", "The strap connects you to ground."], "An anti-static wrist strap"),
              ("Which part changes AC power from the outlet into DC power?", ["Wall outlets give AC power.", "The parts inside need DC voltages."], "The power supply unit (PSU)")],
             ["Working inside the case while the computer is still plugged in.", "Touching the gold contacts of RAM modules.", "Putting on so much thermal paste that it drips onto the motherboard."],
             [("Why should you never open the power supply unit?", "Its capacitors can hold a dangerous charge even after it is unplugged. A faulty PSU is replaced, not repaired."),
              ("What is the POST?", "The power-on self-test that the BIOS/UEFI runs each time the computer starts. Beeps or error messages show which hardware failed.")],
             lambda K, L: [("Tools of the technician", [(K.P(S.TOOLS, "What does {k} do?", "Which tool {v}?"), 20)]),
                           ("Parts of a computer", [(K.P(S.COMP, "What does {k} do?", "Which part {v}?"), 20)]),
                           ("Safe work practices", [(K.G(S.OHS, "Which is {g}?", "Which is NOT {g}?"), 20)]),
                           ("Steps of assembly", [(K.F(S.asm_order), 14), (K.TF(*S.ASM_TF, topic="computer assembly"), 6)]),
                           ("Mixed practice", [(K.P(S.TOOLS, "Which tool would you use? It {v}.", None), 5), (K.P(S.COMP, "Which part {v}?", None), 5),
                                               (K.F(S.asm_order), 5), (K.TF(*S.ASM_TF, topic="assembling a computer"), 5)])])


def u_cabling():
    return U("network-cabling-and-ip-configuration", "NW", "Network cabling and IP configuration", "Cabling and IP",
             "the T568A and T568B color codes, straight-through and crossover cables, IPv4 addresses, subnet masks, the default gateway, DHCP and private addresses",
             "Four numbers from 0 to 255", "An IPv4 address has 4 numbers from 0 to 255. A /24 mask leaves 8 host bits: 2⁸ − 2 = 254 usable hosts.",
             "<p>A UTP network cable has 8 wires in 4 twisted pairs and ends in <b>RJ45</b> connectors. The <b>T568B</b> order is white-orange, orange, white-green, blue, white-blue, green, white-brown, brown; "
             "<b>T568A</b> swaps the orange and green pairs. A <b>straight-through</b> cable (same standard at both ends) connects different devices, such as a computer to a switch; "
             "a <b>crossover</b> cable (T568A at one end, T568B at the other) connects two devices of the same type. "
             "An <b>IPv4 address</b> has 4 numbers from 0 to 255. The <b>subnet mask</b> (such as 255.255.255.0 or /24) shows the network part; with h host bits there are 2<sup>h</sup> − 2 usable host addresses. "
             "The <b>default gateway</b> is the router, and <b>DHCP</b> can give out addresses automatically. Private ranges are 10.0.0.0/8, 172.16.0.0–172.31.255.255 and 192.168.0.0/16.</p>",
             [("How many usable hosts does a /26 network have?", ["32 − 26 = 6 host bits.", "2⁶ − 2 = 62."], "62"),
              ("Which cable connects a computer to a switch?", ["The devices are of different types.", "Both ends use the same color code."], "A straight-through cable")],
             ["Forgetting to subtract 2 for the network and broadcast addresses.", "Mixing up the orange and green pairs of T568A and T568B.", "Thinking 192.169.1.1 is private because it starts with 192."],
             [("Why are the wires twisted?", "Twisting the pairs reduces interference (crosstalk) between the wires."),
              ("Why does a computer need a default gateway?", "To send data to devices outside its own network, such as websites on the internet.")],
             lambda K, L: [("Color codes", [(K.F(S.color_code), 20)]),
                           ("Cables and devices", [(K.G(S.CABLE, "Which connection uses {g}?", "Which connection does NOT use {g}?"), 14), (K.TF(*S.NET_TF, topic="network cables"), 6)]),
                           ("IP addresses and subnet masks", [(K.F(S.ip_q), 20)]),
                           ("Network settings", [(K.P(S.IPTERMS, "What is {k}?", "Which term means: {v}?"), 20)]),
                           ("Mixed practice", [(K.F(S.color_code), 5), (K.F(S.ip_q), 8), (K.P(S.IPTERMS, "What is {k}?", None), 3), (K.TF(*S.NET_TF, topic="IP configuration"), 4)])])


def u_servers():
    return U("network-servers-and-services", "SV", "Network servers and services", "Servers and services",
             "the jobs of DHCP, DNS, file, print, web and mail servers, port numbers, user accounts and permissions",
             "Each server offers a service", "DHCP gives out addresses and DNS finds them by name. Give each user only the permissions the job needs.",
             "<p>A <b>server</b> is a computer that gives a <b>service</b> to the other computers (clients) on the network. A <b>DHCP server</b> gives out IP addresses, a <b>DNS server</b> changes names into addresses, "
             "a <b>file server</b> and a <b>print server</b> share files and printers, and a <b>domain controller</b> checks user names and passwords. "
             "Each service listens on a <b>port number</b>, such as 80 for HTTP and 443 for HTTPS. A server usually has a <b>static IP address</b>. "
             "Users get only the permissions they need (<b>least privilege</b>); only administrators can install software or change settings.</p>",
             [("Which server lets the whole office use one printer?", ["The printer is shared over the network.", "A print server manages the print queue."], "A print server"),
              ("Which port does HTTPS use by default?", ["HTTP uses 80.", "HTTPS, the secure version, uses 443."], "443")],
             ["Mixing up DHCP (gives addresses) and DNS (finds addresses by name).", "Giving every user an administrator account.", "Letting a server get a different IP address every day."],
             [("Why should a server have a static IP address?", "So that the clients can always find it at the same address."),
              ("What is least privilege?", "Giving each user only the access that their work needs, which limits the damage a mistake or an attacker can do.")],
             lambda K, L: [("Kinds of servers", [(K.P(S.SERVICE, "What does {k} do?", "Which server {v}?"), 20)]),
                           ("Port numbers", [(K.F(S.port_q), 20)]),
                           ("Accounts and permissions", [(K.G(S.PERM, "Who should have {g}?", "Who should NOT have {g}?"), 8), (K.TF(*S.SERVER_TF, topic="servers"), 12)]),
                           ("Network settings", [(K.P(S.IPTERMS, "What is {k}?", "Which term means: {v}?"), 14), (K.P(S.SERVICE, "Which server {v}?", None), 6)]),
                           ("Mixed practice", [(K.P(S.SERVICE, "What does {k} do?", None), 6), (K.F(S.port_q), 8), (K.TF(*S.SERVER_TF, topic="network services"), 6)])])


def u_trouble():
    return U("hardware-troubleshooting-and-maintenance", "MT", "Troubleshooting and maintenance", "Troubleshooting",
             "the six-step troubleshooting process, common symptoms and their causes, and preventive and corrective maintenance",
             "Identify the problem before you fix it", "Follow the six steps: identify, theorize, test, plan and fix, verify, and document. Check the simple causes first.",
             "<p>Technicians use a <b>six-step troubleshooting process</b>: identify the problem; establish a theory of probable cause; test the theory; plan and implement the solution; "
             "verify full system functionality; and document what you found and did. Check the <b>simple</b> causes first, such as power and cables. "
             "<b>Preventive maintenance</b> (cleaning, updates, backups, surge protection with an AVR or UPS) stops problems before they happen; "
             "<b>corrective maintenance</b> repairs a problem that has already happened.</p>",
             [("A computer’s clock resets to an old date every time it is unplugged. What is the likely cause?", ["The clock and BIOS settings are kept by a small battery.", "When it is weak, the settings are lost."], "A weak CMOS battery"),
              ("Is cleaning the fans every few months preventive or corrective maintenance?", ["Nothing is broken yet.", "It stops overheating before it happens."], "Preventive maintenance")],
             ["Replacing expensive parts before checking the power cable.", "Forgetting to test the computer after the repair.", "Not writing down what was fixed."],
             [("Why document the repair?", "A record helps the next technician, shows the customer what was done and helps find problems that come back."),
              ("What is the difference between an AVR and a UPS?", "An AVR keeps the voltage steady; an uninterruptible power supply (UPS) also has a battery that keeps the computer running for a short time during a brownout.")],
             lambda K, L: [("What is the likely cause?", [(K.P(S.SYMPTOM, "{k} What is the likely cause?", "Which symptom points to {v}?", fe="{k} Likely cause: {v}"), 20)]),
                           ("The troubleshooting process", [(K.F(S.trouble_order), 20)]),
                           ("Preventive or corrective?", [(K.G(S.MAINT, "Which is {g}?", "Which is NOT {g}?"), 20)]),
                           ("True or false?", [(K.TF(*S.MAINT_TF, topic="maintenance"), 12), (K.TF(*S.MAINT_TF, topic="troubleshooting"), 8)]),
                           ("Mixed practice", [(K.P(S.SYMPTOM, "{k} What is the likely cause?", None, fe="{k} Likely cause: {v}"), 7), (K.F(S.trouble_order), 6), (K.G(S.MAINT), 7)])])


def u_law():
    return U("philippine-ict-laws-and-ethics", "OH", "Philippine ICT laws and ethics", "ICT laws and ethics",
             "the Data Privacy Act, the Cybercrime Prevention Act, the Intellectual Property Code and other Philippine laws, and ethical work as an ICT technician",
             "Laws protect data, people and creators", "Personal data must be protected, hacking and cyber libel are crimes, and software is protected by copyright.",
             "<p>Important Philippine laws: the <b>Data Privacy Act of 2012 (RA 10173)</b>, enforced by the <b>National Privacy Commission</b>; the <b>Cybercrime Prevention Act of 2012 (RA 10175)</b> "
             "(hacking, online fraud, identity theft, cyber libel); the <b>Intellectual Property Code (RA 8293)</b> (copyright, including software); the <b>E-Commerce Act (RA 8792)</b>; "
             "and the <b>Anti-Photo and Video Voyeurism Act (RA 9995)</b>. Cybercrimes can be reported to the <b>CICC</b> through the 1326 hotline. "
             "An ethical technician uses licensed software, keeps customers’ files private and gives credit to sources.</p>",
             [("A technician copies photos from a customer’s laptop while repairing it. Which law protects the customer?", ["The photos are personal information.", "They were taken without consent."], "The Data Privacy Act of 2012")],
             ["Thinking anything posted online is free to copy.", "Thinking a joke account that uses someone else’s name is legal."],
             [("Is it legal to install a cracked copy of software for a customer?", "No. It is software piracy under the Intellectual Property Code, and cracked software often contains malware."),
              ("What is the digital divide?", "The gap between people who have good access to computers and the internet and people who do not, for example in remote barangays.")],
             lambda K, L: [("Laws and offices", [(K.P(S.LAW_PH, "What does {k} do?", "Which law or office {v}?"), 20)]),
                           ("Ethical or not?", [(K.G(S.ETH_PH, "Which is {g}?", "Which is NOT {g}?"), 20)]),
                           ("True or false?", [(K.TF(*S.LAW_TF, topic="ICT laws"), 12), (K.TF(*S.LAW_TF, topic="the law and computers"), 8)]),
                           ("Threats and issues", [(K.P(F.THREAT, "What is {k}?"), 10), (K.G(F.ETHICS, "Which is {g}?", "Which is NOT {g}?"), 10)]),
                           ("Mixed practice", [(K.P(S.LAW_PH, "What does {k} do?", None), 7), (K.G(S.ETH_PH), 7), (K.G(F.ETHICS), 6)])])


OWN = {"computer-assembly-and-tools": u_assembly, "network-cabling-and-ip-configuration": u_cabling, "network-servers-and-services": u_servers,
       "hardware-troubleshooting-and-maintenance": u_trouble, "philippine-ict-laws-and-ethics": u_law}

ROWS12 = [
    ("G10", "systems-architecture", "IC", "Identify the main components of a computer system, such as the CPU, and describe the fetch–execute cycle and the factors that affect performance."),
    ("PH", "computer-assembly-and-tools", "IC", "Prepare the tools and work area, follow occupational health and safety procedures and assemble a computer system."),
    ("G10", "memory-and-storage", "IC", "Describe RAM, ROM and storage devices and compare their capacity, speed, cost and durability."),
    ("G10", "systems-software", "IC", "Install and configure operating systems and utility software, and manage files and folders."),
    ("G10", "units-binary-and-hexadecimal", "NW", "Use units of data size and convert between binary, decimal and hexadecimal, as used in IP and MAC addresses."),
    ("G10", "networks-and-topologies", "NW", "Describe network types, devices and topologies, and wired and wireless connections."),
    ("PH", "network-cabling-and-ip-configuration", "NW", "Make and test network cables with the T568A and T568B standards, and configure IPv4 addresses, subnet masks and default gateways."),
    ("G10", "protocols-and-layers", "NW", "Describe network protocols such as TCP/IP, HTTP, DNS and email protocols, and the idea of layers."),
    ("PH", "network-servers-and-services", "SV", "Set up servers and network services such as DHCP, DNS, file and print sharing, and manage user accounts and permissions."),
    ("PH", "hardware-troubleshooting-and-maintenance", "MT", "Diagnose and repair faults with a systematic troubleshooting process, and carry out preventive and corrective maintenance."),
    ("G10", "network-security", "MT", "Identify threats to computer systems and networks and apply security measures such as firewalls, anti-malware software and strong passwords."),
    ("PH", "philippine-ict-laws-and-ethics", "OH", "Observe the Data Privacy Act, the Cybercrime Prevention Act, the Intellectual Property Code and ethical practices in ICT work."),
]

FIX = [(r"\bdenary\b", "decimal"), (r"\bDenary\b", "Decimal"), (r"\bmobile phones?\b", lambda m: "cellphones" if m.group(0).endswith("s") else "cellphone"),
       (r"\bpostcode", "ZIP code"), (r"\bpetrol\b", "gasoline"), (r"\brubbish\b", "garbage"), (r"\bfull stop\b", "period"), (r"\bholidays\b", "vacations"),
       (r"\badverts?\b", lambda m: "ads" if m.group(0).endswith("s") else "ad"), (r"\bon the exam\b", "in this course"),
       (r"GCSE specifications use 1,000 for a kilobyte; 1,024 is usually also accepted\.", "Many courses use 1,000 for a kilobyte (the SI prefix); 1,024 bytes is called a kibibyte and is also used."),
       (r"the postcode matches a pattern such as AA9 9AA", "the ZIP code has exactly 4 digits, such as 1100")]


def fix(s):
    for a, b in FIX:
        s = re.sub(a, b, s)
    return s


def lv(g):
    return int(g.split("-")[1])


def seo(g, title, short):
    s = "Grade %d %s: %s Worksheets" % (lv(g), COURSE[lv(g)], title)
    return s if len(s) <= 95 else s.replace(title, short)


def meta(g, short, what, code):
    sh = short[:1].lower() + short[1:] if short[1:2].islower() else short
    return "Free Philippine Grade %d %s worksheets (Strengthened SHS, TechPro) on %s: %s. 100 practice questions with answers and a printable worksheet." % (lv(g), COURSE[lv(g)], sh, what)


CFG = dict(country="ph", subject="computer-science", kids=(), us=True, fix=fix, url=lambda g: URL, label=lambda g: "Grade %d" % lv(g), seo=seo, meta=meta,
           std_tail=lambda g: " (summary of the %s elective, ICT Support and Computer Programming Technologies cluster, DepEd Strengthened Senior High School curriculum)" % COURSE[lv(g)],
           domain=lambda d, g: DOM[d],
           leak=r"\bGCSE|\bOCR\b|\bA level|\bAP\b|College Board|\bexam\b|Data Protection Act|Computer Misuse Act|Copyright, Designs|\bUK\b|Britain|British|England|£|\bpence\b|\bCEOP\b|National Curriculum|Key Stage|Year \d|\bpupils?\b|\bAQA\b|Ofcom|\bNHS\b|\$\d|\bdollars?\b|\bcents?\b|COPPA|FERPA|\bU\.S\.|America")


def units(g):
    n = lv(g)
    out = []
    if n == 11:
        for u, code, std, _ in CSA.UNITS("ap-computer-science-a"):
            u = copy.copy(u)
            out.append((u, "Strengthened SHS TechPro · %s · %s" % (COURSE[n], DOM[u["dom"]]), std, "java"))
        return out
    src = {u["slug"]: u for u, _, _ in GC._y10("py")}
    for s, slug, d, std in ROWS12:
        u = OWN[slug]() if s == "PH" else copy.copy(src[slug])
        u["dom"] = d
        if s != "PH":
            u.update(HS.OVR.get(slug, {}))
        out.append((u, "Strengthened SHS TechPro · %s · %s" % (COURSE[n], DOM[d]), std, "py"))
    return out


def main():
    cs_common.UPDATED = "2026-12-08"
    g = sys.argv[1]
    only = sys.argv[2:]
    n = lv(g)
    for i, (u, code, std, d) in enumerate(units(g)):
        sort = i + 1
        if only and u["slug"] not in only and str(sort) not in only:
            continue
        build(CFG, g, u, sort, code, std, 380000 + 1000 * n + sort, Level(d=d, cc="ph", n=n))
        print("wrote", g, u["slug"])


if __name__ == "__main__":
    main()
