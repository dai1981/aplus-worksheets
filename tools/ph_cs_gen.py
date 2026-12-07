# -*- coding: utf-8 -*-
"""Philippines / ICT (Computer Systems Servicing): our own tables and question makers.
Computer assembly and tools, troubleshooting and maintenance, network cabling and IP configuration, servers and services, Philippine ICT law."""
from cs_common import it, nq, sq

NAMES = ["Juan", "Maria", "Jose", "Ana", "Paolo", "Bea", "Carlo", "Liza", "Miguel", "Joy", "Ramon", "Kristine"]

# ------------------------------------------------------------ computer assembly and tools
TOOLS = [("a Phillips screwdriver", "loosens and tightens the cross-head screws of the case and the parts inside", "t"),
         ("an anti-static wrist strap", "connects you to ground so that static electricity does not damage the parts", "t"),
         ("an anti-static mat", "gives a grounded surface to put computer parts on while you work", "t"),
         ("a multimeter", "measures voltage, current and resistance, for example to test a power supply", "t"),
         ("a crimping tool", "attaches an RJ45 connector to the end of a network cable", "t"),
         ("a LAN cable tester", "checks that every wire in a network cable is connected correctly", "t"),
         ("a part retriever", "picks up small screws or parts that fall into the case", "t"),
         ("compressed air", "blows dust out of fans, heat sinks and the power supply", "t"),
         ("thermal paste", "fills the tiny gaps between the CPU and the heat sink so that heat moves out well", "t"),
         ("a flashlight", "lights up the dark corners inside the case", "t"),
         ("isopropyl alcohol", "cleans old thermal paste and dirty contacts and dries quickly", "t")]

COMP = [("the motherboard", "the main circuit board that connects all the parts of the computer", "c"),
        ("the CPU", "carries out the instructions of programs", "c"),
        ("the power supply unit (PSU)", "changes AC power from the wall outlet into the DC voltages the parts need", "c"),
        ("RAM", "holds the programs and data the CPU is using now and is cleared when the power is off", "c"),
        ("the heat sink and fan", "keep the CPU from overheating", "c"),
        ("the hard disk drive (HDD)", "stores files on spinning magnetic platters", "c"),
        ("the solid-state drive (SSD)", "stores files in flash memory with no moving parts", "c"),
        ("the video card (GPU)", "makes the images that are shown on the monitor", "c"),
        ("the network interface card (NIC)", "connects the computer to a network", "c"),
        ("the CMOS battery", "keeps the BIOS settings and the clock when the computer is unplugged", "c"),
        ("the BIOS/UEFI", "tests the hardware when the computer starts and starts the operating system", "c")]

OHS = {"a safe practice": ["unplugging the computer before opening the case", "wearing an anti-static wrist strap", "holding RAM modules by their edges",
                           "keeping drinks away from the work area", "using the right size of screwdriver", "storing parts in anti-static bags",
                           "lifting heavy equipment with your legs, not your back"],
       "an unsafe practice": ["opening the power supply unit", "working on the computer while it is plugged in", "touching the gold contacts of a RAM module",
                              "using a magnetized screwdriver near a hard disk", "putting a cup of coffee on the motherboard box",
                              "wearing a metal bracelet while working inside the case", "pulling a cable out by the wire instead of the plug"]}

ASSEMBLY = ["Prepare the work area, tools and anti-static wrist strap",
            "Install the CPU on the motherboard",
            "Apply thermal paste and attach the heat sink and fan",
            "Install the RAM modules",
            "Mount the motherboard in the case",
            "Install the power supply unit",
            "Install the storage drives",
            "Install the video card in the expansion slot",
            "Connect the power and data cables",
            "Close the case and connect the peripherals",
            "Turn on the computer and check the POST"]

ASM_TF = (["You should wear an anti-static wrist strap while working inside the case.", "The CPU only fits in its socket one way.",
           "Thermal paste goes between the CPU and the heat sink.", "The 24-pin cable from the power supply connects to the motherboard.",
           "The CMOS battery keeps the BIOS settings when the computer is unplugged.", "SATA cables connect most hard disks and SSDs to the motherboard.",
           "The POST checks the hardware each time the computer starts."],
          [("You can install RAM while the computer is turned on.", "Always turn off and unplug the computer before installing RAM."),
           ("Thermal paste should cover the whole motherboard.", "Only a small amount goes on top of the CPU."),
           ("A power supply unit can be opened safely by a student.", "The capacitors inside can still hold a dangerous charge."),
           ("Static electricity cannot damage computer parts.", "A small static discharge can destroy chips."),
           ("The CPU can be forced into the socket if it does not fit.", "Forcing it bends the pins; check the arrow or notch first."),
           ("The SSD changes AC power into DC power.", "That is the job of the power supply unit.")])


def asm_order(R):
    i, j = sorted(R.sample(range(len(ASSEMBLY)), 2))
    a, b = ASSEMBLY[i], ASSEMBLY[j]
    if R.random() < 0.5:
        q = "When you assemble a computer, which step comes <b>first</b>?<br>A: %s<br>B: %s" % (a, b)
        return sq(q, "A: " + a, ["B: " + b, "Both at the same time", "The order does not matter"],
                  "“%s” is step %d and “%s” is step %d." % (a, i + 1, b, j + 1))
    k = R.randrange(len(ASSEMBLY) - 1)
    q = "When you assemble a computer, which step comes right after this one?<br><b>%s</b>" % ASSEMBLY[k]
    w = [ASSEMBLY[x] for x in R.sample([x for x in range(len(ASSEMBLY)) if x not in (k, k + 1)], 3)]
    return sq(q, ASSEMBLY[k + 1], w, "Step %d is “%s”; step %d is “%s”." % (k + 1, ASSEMBLY[k], k + 2, ASSEMBLY[k + 1]))


# ------------------------------------------------------------ troubleshooting and maintenance
SYMPTOM = [("The computer is completely dead: no lights and no fan.", "the power cable, the wall outlet or the power supply unit"),
           ("The computer beeps many times and shows nothing on the screen.", "a RAM module that is loose or faulty"),
           ("The date and time go back to an old date every time the computer is unplugged.", "a weak CMOS battery"),
           ("The computer turns itself off after a few minutes of heavy use.", "overheating, for example a dusty heat sink or a broken fan"),
           ("The hard disk makes a clicking sound and files will not open.", "a failing hard disk drive"),
           ("The monitor stays black but the computer fan is running.", "a loose video cable or a faulty video card"),
           ("Ads pop up everywhere and the browser home page has changed.", "malware such as adware"),
           ("The computer shows a network cable unplugged message.", "a loose or broken network cable"),
           ("The computer says “No bootable device”.", "a boot drive that is not detected or a wrong boot order in the BIOS"),
           ("The printer prints blank pages.", "an empty or dried-out ink cartridge")]

TROUBLE = ["Identify the problem", "Establish a theory of probable cause", "Test the theory to determine the cause",
           "Establish a plan of action and implement the solution", "Verify full system functionality", "Document findings, actions and outcomes"]

MAINT = {"preventive maintenance": ["cleaning the dust out of the fans every few months", "updating the operating system and the antivirus",
                                    "backing up important files every week", "running a disk check on a schedule", "using a surge protector or an AVR",
                                    "keeping the computer in a cool, dry place", "checking the UPS battery every month",
                                    "removing unused programs and temporary files", "checking cables and connectors for wear", "scanning the computer for malware every week"],
         "corrective maintenance": ["replacing a hard disk that has already failed", "reinstalling the operating system after a virus attack",
                                    "replacing a broken keyboard", "fixing a loose network cable after the network stops working",
                                    "replacing a burnt power supply unit", "restoring deleted files from a backup",
                                    "replacing a cracked laptop screen", "reseating a RAM module after the computer stops starting", "repairing a network port that no longer works",
                                    "removing a virus that has already infected the computer"]}

MAINT_TF = (["Backing up files regularly is part of preventive maintenance.", "An AVR or UPS protects a computer from sudden changes in voltage.",
             "Dust inside the case can make a computer overheat.", "You should test a fix before telling the user the problem is solved.",
             "Writing down what you fixed helps the next technician.", "An uninterruptible power supply (UPS) gives the computer time to shut down safely during a brownout."],
            [("Corrective maintenance is done before anything breaks.", "Preventive maintenance is done before; corrective maintenance fixes a problem that has happened."),
             ("You should replace the motherboard first whenever a computer has a problem.", "Start with the simplest and most likely causes, such as cables and power."),
             ("Cleaning the inside of a computer with a wet cloth is safe.", "Use compressed air or a dry anti-static brush."),
             ("The first step in troubleshooting is to replace parts.", "The first step is to identify the problem."),
             ("An antivirus program only needs to be updated once.", "New malware appears every day, so it must be updated often.")])


STEP_EX = [["asking the user what happened just before the computer stopped working", "checking the error message on the screen", "asking the user if any new software was installed"],
           ["thinking that the RAM may be loose because the computer beeps", "guessing that a dusty fan is causing the overheating", "suspecting a loose cable because the network icon shows an X"],
           ["reseating the RAM to see if the beeping stops", "trying a known good power cable", "swapping in a working monitor to see if the old one is broken"],
           ["ordering a new hard disk and installing it", "deciding to reinstall the driver and then doing it", "replacing the faulty network cable"],
           ["checking that the computer starts, connects and prints after the repair", "asking the user to test the program again", "making sure the fix did not cause a new problem"],
           ["writing the problem and the fix in the service log", "recording which parts were replaced", "noting the time spent on the repair for the job order"]]


def trouble_order(R):
    k = R.randrange(len(TROUBLE) - 1)
    r = R.random()
    if r < 0.45:
        n = R.randrange(len(TROUBLE))
        a = R.choice(STEP_EX[n])
        w = [TROUBLE[x] for x in R.sample([x for x in range(len(TROUBLE)) if x != n], 3)]
        return sq("A technician is %s. Which troubleshooting step is this?" % a, TROUBLE[n], w, "This is step %d: %s." % (n + 1, TROUBLE[n][:1].lower() + TROUBLE[n][1:]))
    if r < 0.6:
        k = k + 1
        q = "In the six-step troubleshooting process, which step comes right before “%s”?" % TROUBLE[k]
        w = [TROUBLE[x] for x in R.sample([x for x in range(len(TROUBLE)) if x not in (k, k - 1)], 3)]
        return sq(q, TROUBLE[k - 1], w, "Step %d is “%s”; step %d is “%s”." % (k, TROUBLE[k - 1], k + 1, TROUBLE[k]))
    if r < 0.8:
        q = "In the six-step troubleshooting process, which step comes right after “%s”?" % TROUBLE[k]
        w = [TROUBLE[x] for x in R.sample([x for x in range(len(TROUBLE)) if x not in (k, k + 1)], 3)]
        return sq(q, TROUBLE[k + 1], w, "Step %d is “%s”; step %d is “%s”." % (k + 1, TROUBLE[k], k + 2, TROUBLE[k + 1]))
    n = R.randrange(len(TROUBLE))
    q = "Which is step <b>%d</b> of the six-step troubleshooting process?" % (n + 1)
    w = [TROUBLE[x] for x in R.sample([x for x in range(len(TROUBLE)) if x != n], 3)]
    return sq(q, TROUBLE[n], w, "The steps are: %s." % "; ".join("%d %s" % (i + 1, t[:1].lower() + t[1:]) for i, t in enumerate(TROUBLE)))


# ------------------------------------------------------------ network cabling and IP configuration
T568B = ["white-orange", "orange", "white-green", "blue", "white-blue", "green", "white-brown", "brown"]
T568A = ["white-green", "green", "white-orange", "blue", "white-blue", "orange", "white-brown", "brown"]
ORD = ["1st", "2nd", "3rd", "4th", "5th", "6th", "7th", "8th"]


def color_code(R):
    std, lst = R.choice([("T568B", T568B), ("T568A", T568A)])
    p = R.randrange(8)
    if R.random() < 0.6:
        q = "In the <b>%s</b> color code, which wire goes in pin <b>%d</b> of the RJ45 connector?" % (std, p + 1)
        w = [c for c in lst if c != lst[p]]
        R.shuffle(w)
        return sq(q, lst[p], w, "%s order: %s." % (std, ", ".join(lst)))
    q = "In the <b>%s</b> color code, which pin does the <b>%s</b> wire go in?" % (std, lst[p])
    w = ["Pin %d" % (x + 1) for x in R.sample([x for x in range(8) if x != p], 3)]
    return sq(q, "Pin %d" % (p + 1), w, "%s order: %s." % (std, ", ".join(lst)))


CABLE = {"a straight-through cable": ["a computer to a switch", "a switch to a router", "a computer to a hub", "a printer to a switch", "an access point to a switch"],
         "a crossover cable": ["a computer directly to another computer", "a switch to another switch", "a router directly to a computer", "a hub to another hub"]}

PRIV = [(10, 0, 0, 0, 8), (172, 16, 0, 0, 12), (192, 168, 0, 0, 16)]


def ip_q(R):
    k = R.randrange(4)
    if k == 0:
        n = R.choice([24, 25, 26, 27, 28, 29, 30, 23, 22])
        hosts = 2 ** (32 - n) - 2
        return nq("A network uses the subnet mask <b>/%d</b>. How many usable host addresses does it have?" % n, hosts,
                  [hosts + 2, 2 ** (32 - n - 1), 32 - n, hosts * 2 + 2], "",
                  "32 − %d = %d host bits, so 2<sup>%d</sup> − 2 = %d (the network and broadcast addresses cannot be used)." % (n, 32 - n, 32 - n, hosts))
    if k == 1:
        n = R.choice([8, 16, 24, 25, 26, 27, 28, 30])
        bits = "1" * n + "0" * (32 - n)
        mask = ".".join(str(int(bits[i:i + 8], 2)) for i in range(0, 32, 8))
        w = set()
        for d in (-1, 1, 2, -2):
            m = n + d
            if 1 <= m <= 31:
                b = "1" * m + "0" * (32 - m)
                w.add(".".join(str(int(b[i:i + 8], 2)) for i in range(0, 32, 8)))
        return sq("Which subnet mask is the same as <b>/%d</b>?" % n, mask, sorted(w),
                  "/%d means %d ones followed by zeros: %s." % (n, n, mask))
    if k == 2:
        a = R.choice([10, 172, 192, 8, 64, 100, 200])
        if a == 10:
            ip = "10.%d.%d.%d" % (R.randrange(256), R.randrange(256), R.randrange(1, 255))
            ok = True
        elif a == 172:
            b = R.choice([16, 20, 25, 31, 15, 32, 40])
            ip = "172.%d.%d.%d" % (b, R.randrange(256), R.randrange(1, 255))
            ok = 16 <= b <= 31
        elif a == 192:
            b = R.choice([168, 168, 169, 167])
            ip = "192.%d.%d.%d" % (b, R.randrange(256), R.randrange(1, 255))
            ok = b == 168
        else:
            ip = "%d.%d.%d.%d" % (a, R.randrange(256), R.randrange(256), R.randrange(1, 255))
            ok = False
        ans = "Yes, it is a private address" if ok else "No, it is a public address"
        return sq("Is <b>%s</b> a private IPv4 address?" % ip, ans,
                  ["No, it is a public address" if ok else "Yes, it is a private address", "It is not a valid IPv4 address", "It is a MAC address"],
                  "The private ranges are 10.0.0.0/8, 172.16.0.0–172.31.255.255 and 192.168.0.0/16.")
    parts = [R.choice([192, 10, 172]), R.randrange(256), R.randrange(256), R.randrange(1, 255)]
    bad = R.randrange(4)
    if R.random() < 0.6:
        parts[bad] = R.choice([256, 300, 999, 260])
        ip = ".".join(map(str, parts))
        return sq("Which is wrong with the IPv4 address <b>%s</b>?" % ip, "One number is greater than 255", ["It has too many numbers", "It uses letters", "Nothing is wrong"],
                  "Each of the 4 numbers in an IPv4 address must be from 0 to 255.")
    ip = ".".join(map(str, parts))
    return sq("Which is wrong with the IPv4 address <b>%s</b>?" % ip, "Nothing is wrong", ["One number is greater than 255", "It has too many numbers", "It uses letters"],
              "It has 4 numbers and each is from 0 to 255, so it is valid.")


IPTERMS = [("an IP address", "a number that identifies a device on a network, such as 192.168.1.10"),
           ("a subnet mask", "shows which part of an IP address is the network and which part is the host"),
           ("the default gateway", "the router address that a computer uses to reach other networks"),
           ("a MAC address", "a hardware address burned into a network card, such as 00-1A-2B-3C-4D-5E"),
           ("DHCP", "gives IP addresses to computers automatically"),
           ("DNS", "changes a domain name such as deped.gov.ph into an IP address"),
           ("ping", "a command that tests whether another device can be reached"),
           ("ipconfig", "a Windows command that shows the IP address, subnet mask and default gateway"),
           ("a static IP address", "an address that is typed in by hand and does not change")]

NET_TF = (["A straight-through cable connects a computer to a switch.", "Each number in an IPv4 address is from 0 to 255.",
           "192.168.1.1 is a private IP address.", "The ping command tests if another device can be reached.",
           "A /24 network has 254 usable host addresses.", "Cat 6 cable has 8 wires in 4 twisted pairs."],
          [("An IPv4 address has 6 numbers.", "It has 4 numbers separated by dots."),
           ("DHCP changes domain names into IP addresses.", "That is DNS; DHCP gives out IP addresses."),
           ("A MAC address changes every time you join a new network.", "The MAC address is fixed in the network card; the IP address can change."),
           ("The T568A and T568B color codes are the same.", "The orange and green pairs are swapped."),
           ("A crossover cable is used to connect a computer to a switch.", "Use a straight-through cable; crossover is for two devices of the same type.")])

# ------------------------------------------------------------ servers and services
SERVICE = [("a DHCP server", "gives IP addresses to the computers on the network automatically"),
           ("a DNS server", "changes domain names into IP addresses"),
           ("a file server", "stores shared files that users on the network can open"),
           ("a print server", "lets many users share the same printers"),
           ("a web server", "sends web pages to browsers"),
           ("a mail server", "sends, receives and stores email"),
           ("a domain controller", "checks user names and passwords and controls who can log in to the network"),
           ("a proxy server", "makes web requests for the users and can filter or cache websites")]

PORTS = [("HTTP", 80), ("HTTPS", 443), ("FTP", 21), ("SSH", 22), ("SMTP", 25), ("DNS", 53), ("POP3", 110), ("IMAP", 143), ("RDP", 3389), ("DHCP (server)", 67),
         ("Telnet", 23), ("NTP", 123), ("SNMP", 161), ("LDAP", 389), ("SMB (file sharing)", 445), ("MySQL", 3306)]


def port_q(R):
    p, n = R.choice(PORTS)
    others = [x for x in PORTS if x[0] != p]
    if R.random() < 0.5:
        w = [str(x[1]) for x in R.sample(others, 3)]
        return sq("Which port number does <b>%s</b> use by default?" % p, str(n), w, "%s uses port %d." % (p, n))
    w = [x[0] for x in R.sample(others, 3)]
    return sq("Which protocol uses port <b>%d</b> by default?" % n, p, w, "Port %d is used by %s." % (n, p))


PERM = {"a user account": ["a learner who logs in to the school computers", "a teacher who saves lesson plans", "the guidance counselor"],
        "an administrator account": ["the network administrator who installs software", "the technician who creates user accounts", "the IT head who changes server settings"]}

SERVER_TF = (["A DHCP server can give out IP addresses automatically.", "A domain controller checks user names and passwords.",
              "Users should get only the permissions they need.", "HTTPS uses port 443 by default.", "A server should have a static IP address.",
              "A file server lets users share files over the network."],
             [("Every user should be given an administrator account.", "Give the least privilege that the job needs."),
              ("DNS gives IP addresses to computers.", "DNS changes names into IP addresses; DHCP gives out IP addresses."),
              ("A server should get a new IP address every day from DHCP.", "Servers usually have a static address so that clients can always find them."),
              ("HTTP uses port 443.", "HTTP uses port 80; HTTPS uses port 443."),
              ("A print server stores web pages.", "A print server shares printers; a web server sends web pages.")])

# ------------------------------------------------------------ Philippine ICT law and ethics
LAW_PH = [("the Data Privacy Act of 2012 (RA 10173)", "protects personal information and sets rules for how it is collected, used and shared"),
          ("the Cybercrime Prevention Act of 2012 (RA 10175)", "makes hacking, online fraud, identity theft and cyber libel crimes"),
          ("the Intellectual Property Code (RA 8293)", "protects copyright, trademarks and patents, including software"),
          ("the Electronic Commerce Act of 2000 (RA 8792)", "makes electronic documents and electronic signatures legally valid"),
          ("the Anti-Photo and Video Voyeurism Act (RA 9995)", "makes it a crime to share private photos or videos of a person without consent"),
          ("the Safe Spaces Act (RA 11313)", "punishes gender-based sexual harassment, including online harassment"),
          ("the National Privacy Commission (NPC)", "enforces the Data Privacy Act and handles complaints about personal data"),
          ("the DICT", "leads the government’s plans and programs for information and communications technology"),
          ("the CICC", "receives cybercrime reports from the public through the 1326 hotline")]

LAW_TF = (["Hacking into someone else’s account is a crime under the Cybercrime Prevention Act.", "Software is protected by copyright under the Intellectual Property Code.",
           "Schools must protect the personal information of learners.", "Sharing a private video of someone without consent is a crime.",
           "Electronic documents can have legal value under the E-Commerce Act.", "The National Privacy Commission enforces the Data Privacy Act.",
           "Copying a whole program without a license is software piracy."],
          [("Anything posted on social media is free to copy and sell.", "Photos, videos and other works are still protected by copyright."),
           ("Online libel is not a crime because it happens on the internet.", "Cyber libel is a crime under the Cybercrime Prevention Act."),
           ("A company can share your personal data with anyone without telling you.", "The Data Privacy Act requires consent and a lawful purpose."),
           ("Using someone else’s identity online is legal if it is just a joke.", "Computer-related identity theft is a crime."),
           ("A work is protected by copyright only after it is registered.", "Copyright applies automatically when the work is created.")])

ETH_PH = {"an ethical practice": ["asking permission before posting a classmate’s photo", "giving credit to the source of an image", "using licensed software",
                                  "logging out of a shared computer", "reporting cyberbullying to a teacher", "keeping a customer’s files private"],
          "an unethical practice": ["installing pirated software on client computers", "reading a customer’s files while repairing a laptop",
                                    "sharing a classmate’s password", "posting fake news to get more likes", "copying an essay and submitting it as your own",
                                    "using a school computer to download pirated movies"]}
