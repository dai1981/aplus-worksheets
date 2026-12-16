# -*- coding: utf-8 -*-
"""Own question makers for the CompTIA practice (us_adult.py comptia): A+ Core 1 and Core 2, Network+ and Security+.
maker(R, lv) -> {"q", "c", "a", "e"} or None. Facts follow the published exam objectives; numbers are computed."""
import ipaddress
from us_ap_own import item, num

COMPANIES = ["a dental office", "a law firm", "a school district", "a small hospital", "a retail chain", "a city library", "a bank branch",
             "a startup", "a warehouse", "a hotel", "an accounting firm", "a university lab", "a call center", "a manufacturing plant"]


def pick(R, rows, i_ans, i_q, q, e=None, n=3):
    """rows: tuples; ask field i_q, answer field i_ans; wrongs = other rows' answers"""
    r = R.choice(rows)
    a = r[i_ans]
    pool = sorted({x[i_ans] for x in rows if x[i_ans] != a})
    R.shuffle(pool)
    return item(q % r[i_q], a, pool, e(r) if e else "%s: %s." % (r[i_q], a))


# ------------------------------------------------------------------ ports and protocols
PORTS = [  # (port text, protocol, transport, purpose)
    ("20 and 21", "FTP", "TCP", "transfers files without encryption"), ("22", "SSH", "TCP", "gives an encrypted remote command line"),
    ("23", "Telnet", "TCP", "gives an unencrypted remote command line"), ("25", "SMTP", "TCP", "sends email between mail servers"),
    ("53", "DNS", "TCP and UDP", "turns host names into IP addresses"), ("67 and 68", "DHCP", "UDP", "assigns IP addresses automatically"),
    ("69", "TFTP", "UDP", "transfers files simply, with no login"), ("80", "HTTP", "TCP", "serves web pages without encryption"),
    ("110", "POP3", "TCP", "downloads email from a server"), ("123", "NTP", "UDP", "synchronizes clocks"),
    ("137 to 139", "NetBIOS", "TCP and UDP", "supports legacy Windows naming and file sharing"), ("143", "IMAP", "TCP", "reads email while keeping it on the server"),
    ("161 and 162", "SNMP", "UDP", "monitors and manages network devices"), ("389", "LDAP", "TCP", "queries a directory service"),
    ("443", "HTTPS", "TCP", "serves web pages with TLS encryption"), ("445", "SMB", "TCP", "shares files and printers on Windows networks"),
    ("514", "Syslog", "UDP", "sends log messages to a log server"), ("587", "SMTP submission", "TCP", "lets mail clients send email securely"),
    ("636", "LDAPS", "TCP", "queries a directory service over TLS"), ("993", "IMAPS", "TCP", "reads email over TLS"),
    ("995", "POP3S", "TCP", "downloads email over TLS"), ("1433", "Microsoft SQL Server", "TCP", "connects to a Microsoft SQL database"),
    ("3306", "MySQL", "TCP", "connects to a MySQL database"), ("3389", "RDP", "TCP", "gives a remote Windows desktop"),
    ("5060 and 5061", "SIP", "TCP and UDP", "sets up voice over IP calls"),
]
SECURE = [("Telnet", "SSH"), ("HTTP", "HTTPS"), ("FTP", "SFTP or FTPS"), ("LDAP", "LDAPS"), ("IMAP", "IMAPS"), ("POP3", "POP3S"),
          ("SNMPv1", "SNMPv3"), ("DNS", "DNS over HTTPS or DNSSEC")]


def ports(R, lv):
    k = R.randrange(5)
    if k == 0:
        return pick(R, PORTS, 1, 0, "Which protocol uses port %s by default?", lambda r: "Port %s is %s (%s), which %s." % (r[0], r[1], r[2], r[3]))
    if k == 1:
        return pick(R, PORTS, 0, 1, "Which default port does %s use?", lambda r: "%s uses port %s (%s)." % (r[1], r[0], r[2]))
    if k == 2:
        return pick(R, PORTS, 1, 3, "Which protocol %s?", lambda r: "%s (port %s) %s." % (r[1], r[0], r[3]))
    if k == 3:
        a, b = R.choice(SECURE)
        pool = [s for _, s in SECURE if s != b] + ["Telnet", "HTTP", "FTP"]
        pool = [x for x in pool if x != a]
        R.shuffle(pool)
        return item("Which protocol should replace %s to protect data in transit?" % a, b, pool, "%s is the secure replacement for %s." % (b, a))
    r = R.choice([p for p in PORTS if p[2] != "TCP and UDP"])
    other = "UDP" if r[2] == "TCP" else "TCP"
    return item("Which transport protocol does %s (port %s) normally use?" % (r[1], r[0]), r[2], [other, "ICMP", "IPsec"],
                "%s normally runs over %s." % (r[1], r[2]))


# ------------------------------------------------------------------ IPv4 subnetting
def _rand_net(R, lv):
    pre = R.choice([24, 25, 26, 27, 28, 29, 30] if lv < 0.5 else [16, 18, 19, 20, 21, 22, 23, 25, 26, 27, 28, 29, 30])
    a = R.choice([10, 172, 192])
    if a == 10:
        ip = "10.%d.%d.%d" % (R.randrange(256), R.randrange(256), R.randrange(1, 255))
    elif a == 172:
        ip = "172.%d.%d.%d" % (R.randrange(16, 32), R.randrange(256), R.randrange(1, 255))
    else:
        ip = "192.168.%d.%d" % (R.randrange(256), R.randrange(1, 255))
    return ipaddress.ip_interface("%s/%d" % (ip, pre))


def subnet(R, lv):
    k = R.randrange(6)
    i = _rand_net(R, lv)
    n = i.network
    pre = n.prefixlen
    if k == 0:
        w = [str(ipaddress.ip_network("%s/%d" % (i.ip, p), strict=False).network_address) for p in (pre - 1, pre + 1, pre - 2, pre + 2) if 8 <= p <= 30]
        w += [str(i.ip)]
        a = str(n.network_address)
        return item("What is the network address of %s?" % i, a, [x for x in dict.fromkeys(w) if x != a],
                    "AND the address with the /%d mask (%s): the network address is %s." % (pre, n.netmask, a))
    if k == 1:
        a = str(n.broadcast_address)
        w = [str(ipaddress.ip_network("%s/%d" % (i.ip, p), strict=False).broadcast_address) for p in (pre - 1, pre + 1, pre - 2, pre + 2) if 8 <= p <= 30]
        w += [str(n.network_address)]
        return item("What is the broadcast address of the subnet that contains %s?" % i, a, [x for x in dict.fromkeys(w) if x != a],
                    "The subnet is %s; its last address, %s, is the broadcast address." % (n, a))
    if k == 2:
        h = 2 ** (32 - pre) - 2
        return item("How many usable host addresses are in a /%d subnet?" % pre, "{:,}".format(h),
                    ["{:,}".format(x) for x in (2 ** (32 - pre), 2 ** (32 - pre) - 1, 2 ** (31 - pre) - 2 if pre < 31 else 1, 2 ** (33 - pre) - 2)],
                    "2^(32 − %d) − 2 = %s (minus the network and broadcast addresses)." % (pre, "{:,}".format(h)))
    if k == 3:
        m = str(n.netmask)
        w = [str(ipaddress.ip_network("0.0.0.0/%d" % p).netmask) for p in (pre - 1, pre + 1, pre - 8 if pre > 16 else pre + 2, pre + 2) if 8 <= p <= 32]
        return item("Which subnet mask matches the prefix /%d?" % pre, m, [x for x in dict.fromkeys(w) if x != m],
                    "/%d means %d one-bits: %s." % (pre, pre, m))
    if k == 4:
        m = str(n.netmask)
        return item("Which CIDR prefix matches the subnet mask %s?" % m, "/%d" % pre, ["/%d" % p for p in (pre - 1, pre + 1, pre + 2 if pre < 30 else pre - 2)],
                    "%s has %d one-bits, so it is /%d." % (m, pre, pre))
    need = R.choice([5, 10, 12, 20, 25, 30, 50, 60, 100, 120, 200, 250, 500, 1000])
    p = 32
    while 2 ** (32 - p) - 2 < need:
        p -= 1
    return item("%s needs a subnet with at least %d usable host addresses. What is the smallest subnet (longest prefix) that works?"
                % (R.choice(COMPANIES).capitalize(), need), "/%d" % p, ["/%d" % x for x in (p + 1, p - 1, p - 2)],
                "/%d gives %d usable hosts; /%d gives only %d." % (p, 2 ** (32 - p) - 2, p + 1, 2 ** (31 - p) - 2))


ADDR = [("10.0.0.0/8", "a private (RFC 1918) range"), ("172.16.0.0/12", "a private (RFC 1918) range"), ("192.168.0.0/16", "a private (RFC 1918) range"),
        ("169.254.0.0/16", "APIPA (link-local) addresses, used when DHCP fails"), ("127.0.0.0/8", "loopback addresses"),
        ("224.0.0.0/4", "multicast addresses")]
V6 = [("::1", "the IPv6 loopback address"), ("fe80::/10", "IPv6 link-local addresses"), ("fc00::/7", "IPv6 unique local addresses"),
      ("2000::/3", "IPv6 global unicast addresses"), ("ff00::/8", "IPv6 multicast addresses")]


def addresses(R, lv):
    k = R.randrange(4)
    if k == 0:
        net, d = R.choice(ADDR)
        nn = ipaddress.ip_network(net)
        ip = str(nn.network_address + R.randrange(1, min(nn.num_addresses - 1, 60000)))
        opts = sorted({x[1] for x in ADDR} | {"a public address"})
        return item("A computer has the address %s. What kind of address is it?" % ip, d, [o for o in opts if o != d],
                    "%s is in %s, which is %s." % (ip, net, d))
    if k == 1:
        ip = "%d.%d.%d.%d" % (R.choice([8, 23, 34, 52, 64, 98, 151, 203]), R.randrange(256), R.randrange(256), R.randrange(1, 255))
        return item("A computer has the address %s. What kind of address is it?" % ip, "a public address",
                    ["a private (RFC 1918) range", "APIPA (link-local) addresses, used when DHCP fails", "loopback addresses"],
                    "%s is not in any private, loopback, link-local or multicast range, so it is public." % ip)
    if k == 2:
        a, d = R.choice(V6)
        return item("What does %s describe?" % a, d, [x[1] for x in V6 if x[1] != d], "%s is %s." % (a, d))
    groups = [R.choice([0, 0, 0, R.randrange(1, 0xffff)]) for _ in range(8)]
    groups[0] = R.choice([0x2001, 0xfe80, 0x2600, 0xfd12])
    full = ":".join("%04x" % g for g in groups)
    short = str(ipaddress.IPv6Address(full))
    if short == full:
        return None
    wrong1 = ":".join("%x" % g for g in groups)
    wrong2 = short.replace("::", ":0:") if "::" in short else short + "::"
    wrong3 = ":".join(("%04x" % g).lstrip("0") or "" for g in groups)
    return item("What is the shortest correct way to write the IPv6 address %s?" % full, short, [wrong1, wrong2, wrong3],
                "Drop leading zeros in each group and replace one run of all-zero groups with “::”: %s." % short)


# ------------------------------------------------------------------ OSI model, devices, cables, wireless
OSI = [(1, "Physical", "bits", "hubs, cables and repeaters"), (2, "Data Link", "frames", "switches and MAC addresses"), (3, "Network", "packets", "routers and IP addresses"),
       (4, "Transport", "segments", "TCP and UDP ports"), (5, "Session", "data", "setting up and ending sessions"),
       (6, "Presentation", "data", "encryption and data formatting"), (7, "Application", "data", "HTTP, DNS and other application protocols")]
DEVICES = [("router", "forwards packets between different networks using IP addresses"), ("switch", "forwards frames inside a LAN using MAC addresses"),
           ("hub", "repeats every signal out of every port"), ("wireless access point", "lets Wi-Fi devices join a wired network"),
           ("firewall", "allows or blocks traffic based on rules"), ("load balancer", "spreads requests across several servers"),
           ("proxy server", "makes requests on behalf of clients and can filter or cache content"), ("IDS", "detects suspicious traffic and alerts"),
           ("IPS", "detects suspicious traffic and blocks it"), ("modem", "converts signals between a provider’s line and a digital network"),
           ("VPN concentrator", "terminates many encrypted remote-access tunnels"), ("PoE switch", "sends power and data over Ethernet cables")]
CABLES = [("Cat 5e", "1 Gbps up to 100 meters"), ("Cat 6", "10 Gbps up to about 55 meters (1 Gbps up to 100 meters)"), ("Cat 6a", "10 Gbps up to 100 meters"),
          ("Cat 8", "25 or 40 Gbps up to about 30 meters"), ("single-mode fiber", "very long distances, many kilometers, with a laser"),
          ("multimode fiber", "shorter distances, hundreds of meters, with LEDs or lasers"), ("RG-6 coaxial", "cable TV and cable modems")]
CONN = [("RJ45", "twisted-pair Ethernet"), ("RJ11", "telephone lines"), ("LC", "small fiber connections"), ("SC", "square push-pull fiber connections"),
        ("ST", "bayonet-style fiber connections"), ("F-type", "coaxial cable TV and modems"), ("BNC", "older coaxial networks and video")]
WIFI = [("802.11a", "5 GHz", "54 Mbps"), ("802.11b", "2.4 GHz", "11 Mbps"), ("802.11g", "2.4 GHz", "54 Mbps"), ("802.11n (Wi-Fi 4)", "2.4 and 5 GHz", "600 Mbps"),
        ("802.11ac (Wi-Fi 5)", "5 GHz", "about 6.9 Gbps"), ("802.11ax (Wi-Fi 6/6E)", "2.4, 5 and 6 GHz", "about 9.6 Gbps")]


def net_basics(R, lv):
    k = R.randrange(9)
    if k == 0:
        return pick(R, OSI, 1, 3, "At which OSI layer do %s work?", lambda r: "Layer %d, the %s layer, deals with %s." % (r[0], r[1], r[3]))
    if k == 1:
        r = R.choice(OSI)
        return item("What is the name of OSI layer %d?" % r[0], "the %s layer" % r[1], ["the %s layer" % x[1] for x in R.sample([o for o in OSI if o != r], 3)],
                    "Layers 1–7: Physical, Data Link, Network, Transport, Session, Presentation, Application.")
    if k == 2:
        r = R.choice([o for o in OSI if o[2] != "data"])
        return item("What is the unit of data (PDU) at the %s layer?" % r[1], r[2], [x for x in ("bits", "frames", "packets", "segments") if x != r[2]],
                    "Physical: bits; Data Link: frames; Network: packets; Transport: segments.")
    if k == 3:
        return pick(R, DEVICES, 0, 1, "Which device %s?", lambda r: "A %s %s." % (r[0], r[1]))
    if k == 4:
        return pick(R, DEVICES, 1, 0, "What does a %s do?", lambda r: "A %s %s." % (r[0], r[1]))
    if k == 5:
        return pick(R, CABLES, 0, 1, "Which cable type is rated for %s?", lambda r: "%s: %s." % (r[0], r[1]))
    if k == 6:
        return pick(R, CONN, 0, 1, "Which connector is used for %s?", lambda r: "%s connectors are used for %s." % (r[0], r[1]))
    if k == 7:
        r = R.choice(WIFI)
        if R.random() < 0.5:
            return item("Which frequency band does %s use?" % r[0], r[1], [x for x in ("2.4 GHz", "5 GHz", "2.4 and 5 GHz", "2.4, 5 and 6 GHz", "6 GHz only") if x != r[1]][:4],
                        "%s uses %s, with a maximum of %s." % (r[0], r[1], r[2]))
        return pick(R, WIFI, 0, 2, "Which Wi-Fi standard has a maximum data rate of %s?", lambda r: "%s: %s at %s." % (r[0], r[2], r[1]))
    ch = R.choice(["1, 6 and 11", "36, 40, 44 and 48"])
    if ch == "1, 6 and 11":
        return item("In the 2.4 GHz band, which channels do not overlap (in the U.S.)?", "1, 6 and 11", ["1, 2 and 3", "1, 5 and 9", "3, 7 and 12"],
                    "2.4 GHz channels are 20 MHz wide but only 5 MHz apart, so only 1, 6 and 11 do not overlap.")
    return item("Why do 5 GHz networks usually have less interference than 2.4 GHz networks?", "they have many more non-overlapping channels",
                ["their signals travel farther through walls", "they use longer wavelengths", "they cannot be used by phones"],
                "5 GHz offers many non-overlapping channels, though it travels a shorter distance than 2.4 GHz.")


CMDS = [  # (command, what it does, platform)
    ("ping", "tests whether a host can be reached", "Windows and Linux"), ("tracert", "shows each router hop to a destination", "Windows"),
    ("traceroute", "shows each router hop to a destination", "Linux"), ("ipconfig", "shows the IP settings of each adapter", "Windows"),
    ("ip addr", "shows the IP settings of each interface", "Linux"), ("nslookup", "queries DNS for a name or address", "Windows and Linux"),
    ("dig", "queries DNS in detail", "Linux"), ("netstat", "lists open ports and active connections", "Windows and Linux"),
    ("arp -a", "shows the table of IP-to-MAC address mappings", "Windows and Linux"), ("pathping", "combines ping and tracert to show loss at each hop", "Windows"),
    ("nmap", "scans hosts for open ports and services", "Windows and Linux"), ("tcpdump", "captures packets from the command line", "Linux"),
    ("route print", "shows the routing table", "Windows"), ("ipconfig /release", "gives up the address from DHCP", "Windows"),
    ("ipconfig /renew", "asks DHCP for a new address", "Windows"), ("ipconfig /flushdns", "clears the DNS resolver cache", "Windows"),
]


def net_cmds(R, lv):
    if R.random() < 0.6:
        return pick(R, CMDS, 0, 1, "Which command %s?", lambda r: "%s %s (%s)." % (r[0], r[1], r[2]))
    return pick(R, CMDS, 1, 0, "What does the command %s do?", lambda r: "%s %s." % (r[0], r[1]))


TROUBLE = [
    ("A user’s PC has the address 169.254.10.7 and cannot reach the internet.", "the PC could not get an address from the DHCP server"),
    ("Users can reach web sites by IP address but not by name.", "DNS is not resolving names"),
    ("Two computers on the network show an “IP address conflict” message.", "two devices were given the same IP address"),
    ("A wired PC shows no link light on its network card.", "a bad cable or a disconnected port"),
    ("Wi-Fi in a conference room is slow only when the microwave in the break room runs.", "interference in the 2.4 GHz band"),
    ("A new switch port works at 100 Mbps instead of 1 Gbps, with many errors.", "a duplex or speed mismatch, or a damaged cable"),
    ("Users in one building cannot reach a server in another building, but can reach each other.", "a routing problem between the networks"),
    ("Network traffic floods the LAN after a second cable is connected between two switches.", "a switching loop (no spanning tree)"),
    ("A laptop sees the company Wi-Fi but cannot join after the password was changed.", "the saved wireless password is out of date"),
    ("A remote office’s VoIP calls are choppy while large backups run.", "no quality of service (QoS) for voice traffic"),
    ("Users on a new VLAN get addresses but cannot reach other networks.", "no default gateway or routing for the VLAN"),
    ("Many PCs suddenly get addresses in a strange range and lose internet access.", "a rogue DHCP server on the network"),
    ("A fiber link works only intermittently after a move.", "a dirty or damaged fiber connector"),
    ("A long cable run to a far warehouse corner has many errors.", "the run is longer than 100 meters"),
    ("Wi-Fi works near the access point but drops at the far end of the office.", "weak signal from too few access points"),
    ("A website loads but shows a certificate warning on every PC.", "the site’s certificate has expired"),
    ("Large file transfers fail but small ones work across a VPN.", "an MTU problem causing fragmentation"),
    ("A switch port turns off by itself when a user plugs in a personal hub.", "port security shut the port down"),
    ("A printer gets a new address every week and users cannot print.", "it should have a static address or a DHCP reservation"),
    ("Users can reach the internet but not the file server on another VLAN.", "an ACL blocks traffic between the VLANs"),
]


def net_trouble(R, lv):
    s, a = R.choice(TROUBLE)
    if R.random() < 0.5:
        w = [x[0] for x in TROUBLE if x[1] != a]
        R.shuffle(w)
        return item("Which symptom is most likely caused by this: %s?" % a, s, w, "%s Cause: %s." % (s, a))
    w = [x[1] for x in TROUBLE if x[1] != a]
    R.shuffle(w)
    return item("What is the most likely cause? " + s, a, w, "%s The most likely cause is %s." % (s, a))


STEPS = ["identify the problem", "establish a theory of probable cause", "test the theory to determine the cause",
         "establish a plan of action to resolve the problem", "implement the solution or escalate", "verify full system functionality",
         "document findings, actions and outcomes"]


def method(R, lv):
    i = R.randrange(len(STEPS) - 1)
    if R.random() < 0.5:
        w = [s for j, s in enumerate(STEPS) if j != i + 1]
        R.shuffle(w)
        return item("In the CompTIA troubleshooting method, which step comes right after “%s”?" % STEPS[i], STEPS[i + 1], w,
                    "The steps are: " + "; ".join(STEPS) + ".")
    j = R.randrange(len(STEPS))
    w = [s for x, s in enumerate(STEPS) if x != j]
    R.shuffle(w)
    return item("What is step %d of the CompTIA troubleshooting method?" % (j + 1), STEPS[j], w, "The steps are: " + "; ".join(STEPS) + ".")


# ------------------------------------------------------------------ hardware (A+ Core 1)
def raid(R, lv):
    lvl = R.choice(["0", "1", "5", "6", "10"])
    size = R.choice([1, 2, 4, 6, 8, 12, 16])
    n = {"0": R.choice([2, 3, 4]), "1": 2, "5": R.choice([3, 4, 5, 6]), "6": R.choice([4, 5, 6, 8]), "10": R.choice([4, 6, 8])}[lvl]
    cap = {"0": n * size, "1": size, "5": (n - 1) * size, "6": (n - 2) * size, "10": n * size // 2}[lvl]
    if R.random() < 0.65:
        w = [n * size, (n - 1) * size, (n - 2) * size, n * size // 2, size, cap * 2]
        return item("A RAID %s array uses %d drives of %d TB each. How much usable space does it have?" % (lvl, n, size), "%d TB" % cap,
                    ["%d TB" % x for x in dict.fromkeys(w) if x != cap and x > 0],
                    {"0": "RAID 0 stripes with no redundancy: all %d × %d TB." % (n, size), "1": "RAID 1 mirrors: usable space is one drive, %d TB." % size,
                     "5": "RAID 5 uses one drive’s worth for parity: (%d − 1) × %d TB." % (n, size), "6": "RAID 6 uses two drives’ worth for parity: (%d − 2) × %d TB." % (n, size),
                     "10": "RAID 10 mirrors pairs and stripes them: half of %d × %d TB." % (n, size)}[lvl])
    facts = {"0": ("2", "no drive"), "1": ("2", "one drive"), "5": ("3", "one drive"), "6": ("4", "two drives"), "10": ("4", "one drive in each mirrored pair")}
    if R.random() < 0.5:
        return item("What is the minimum number of drives for RAID %s?" % lvl, facts[lvl][0], [x for x in ("2", "3", "4", "5") if x != facts[lvl][0]][:3],
                    "RAID 0: 2, RAID 1: 2, RAID 5: 3, RAID 6: 4, RAID 10: 4 drives.")
    return item("How many failed drives can RAID %s survive without losing data?" % lvl, facts[lvl][1],
                [x for x in ("no drive", "one drive", "two drives", "one drive in each mirrored pair") if x != facts[lvl][1]],
                "RAID 0 has no redundancy; RAID 1 and 5 survive one failure; RAID 6 survives two; RAID 10 survives one in each mirror.")


HW = [
    ("Which memory type is used in most current desktop PCs?", "DDR5 or DDR4 DIMMs", ["SODIMM DDR2", "SDRAM PC100", "Rambus RIMMs"]),
    ("Which memory module form factor is used in most laptops?", "SODIMM", ["DIMM", "RIMM", "SIMM"]),
    ("What does ECC memory do?", "detects and corrects single-bit memory errors", ["runs at twice the clock speed", "uses less power than DDR", "stores data when power is off"]),
    ("What does dual-channel memory need?", "matched modules installed in the paired slots", ["one module only", "ECC modules", "a special CPU cooler"]),
    ("Which storage interface gives an M.2 SSD the highest speed?", "NVMe over PCIe", ["SATA III", "USB 2.0", "IDE"]),
    ("What is the maximum speed of SATA III?", "6 Gbps", ["3 Gbps", "1.5 Gbps", "16 Gbps"]),
    ("Which motherboard form factor is the smallest?", "Mini-ITX", ["ATX", "microATX", "Extended ATX"]),
    ("Which expansion slot is used for most modern graphics cards?", "PCIe x16", ["PCIe x1", "PCI", "AGP"]),
    ("Which power supply connector powers the motherboard?", "the 24-pin ATX connector", ["the 6-pin PCIe connector", "the Molex connector", "the SATA power connector"]),
    ("Which voltages does a standard ATX power supply provide?", "+3.3 V, +5 V and +12 V", ["+1.5 V, +3 V and +9 V", "+5 V, +24 V and +48 V", "+12 V only"]),
    ("What does the CMOS battery keep powered?", "the real-time clock and firmware settings", ["the CPU cache", "the hard drive", "the network card"]),
    ("Which firmware feature checks that the boot loader is signed?", "Secure Boot", ["Fast Boot", "Wake-on-LAN", "PXE"]),
    ("What does a TPM chip store?", "encryption keys used by features such as BitLocker", ["the BIOS settings", "the video memory", "the printer drivers"]),
    ("Which display connector carries both video and audio and is common on TVs?", "HDMI", ["VGA", "DVI-D", "PS/2"]),
    ("Which connector is analog only?", "VGA", ["HDMI", "DisplayPort", "DVI-D"]),
    ("Which panel type has the best viewing angles and color among LCDs?", "IPS", ["TN", "VA", "CRT"]),
    ("Which panel type does not need a backlight?", "OLED", ["IPS", "TN", "VA"]),
    ("Which USB connector is reversible?", "USB-C", ["USB-A", "Micro-USB", "Mini-USB"]),
    ("What is the maximum speed of USB 3.2 Gen 2?", "10 Gbps", ["480 Mbps", "5 Gbps", "40 Gbps"]),
    ("Which printer type uses a fuser?", "laser", ["inkjet", "thermal", "impact"]),
    ("Which printer type is used for multipart carbon forms?", "impact (dot matrix)", ["laser", "inkjet", "thermal"]),
    ("Which printer type uses heat-sensitive paper for receipts?", "thermal", ["laser", "inkjet", "3-D"]),
    ("What does a 3-D printer use to build objects?", "layers of plastic filament or resin", ["toner and a fuser", "ink cartridges", "a print head on ribbon"]),
    ("Which mobile technology lets a phone pay at a store terminal?", "NFC", ["Bluetooth", "infrared", "GPS"]),
    ("What does a mobile hotspot do?", "shares the phone’s cellular data over Wi-Fi", ["charges other devices", "blocks calls", "backs up photos"]),
    ("Which cloud model gives the customer virtual machines to manage?", "IaaS", ["SaaS", "PaaS", "DaaS"]),
    ("Which cloud model delivers a finished application, such as web email?", "SaaS", ["IaaS", "PaaS", "on-premises hosting"]),
    ("Which cloud model gives developers a platform to run their code without managing servers?", "PaaS", ["IaaS", "SaaS", "colocation"]),
    ("Which hypervisor type runs directly on the hardware?", "Type 1 (bare metal)", ["Type 2 (hosted)", "a container engine", "an emulator"]),
    ("Which hypervisor type runs as an application on an existing operating system?", "Type 2 (hosted)", ["Type 1 (bare metal)", "a firmware hypervisor", "a container"]),
    ("Which cloud feature lets resources grow and shrink automatically with demand?", "rapid elasticity", ["metered utilization", "high availability", "file synchronization"]),
    ("What does a hybrid cloud combine?", "a private cloud and a public cloud", ["two public clouds only", "laptops and phones", "IaaS and SaaS from one vendor"]),
]
LASER = ["processing", "charging", "exposing", "developing", "transferring", "fusing", "cleaning"]


def hardware(R, lv):
    k = R.randrange(4)
    if k <= 1:
        q, a, w = R.choice(HW)
        w = list(w)
        R.shuffle(w)
        return item(q, a, w, "%s Answer: %s." % (q, a))
    if k == 2:
        i = R.randrange(6)
        w = [x for j, x in enumerate(LASER) if j != i + 1]
        R.shuffle(w)
        return item("In the laser printing process, which step comes after %s?" % LASER[i], LASER[i + 1], w,
                    "Order: " + ", ".join(LASER) + ".")
    return raid(R, lv)


HW_TROUBLE = [
    ("A PC beeps and shows nothing on screen right after a RAM upgrade.", "the new memory is not seated or is incompatible"),
    ("A laptop shuts down when its fan stops, especially under load.", "overheating"),
    ("A printer’s pages smear when rubbed.", "the fuser is not heating properly"),
    ("Printed pages have a repeating mark at the same spot.", "a dirty or damaged drum or roller"),
    ("The PC clock resets to a past date every time it is unplugged.", "a dead CMOS battery"),
    ("A hard drive makes clicking sounds and files go missing.", "the drive is failing mechanically"),
    ("A desktop shows “no boot device found” after a new drive was added.", "the boot order or boot drive setting is wrong"),
    ("A monitor shows “no signal” although the PC is running.", "the cable or the selected input is wrong"),
    ("A laptop battery swells and the case bulges.", "the lithium-ion battery is failing and must be replaced safely"),
    ("A smartphone gets hot and the battery drains quickly after an app update.", "an app is using too many resources"),
    ("A PC randomly reboots and the power supply fan is silent.", "a failing power supply"),
    ("Inkjet prints have missing lines of color.", "clogged print-head nozzles"),
    ("Paper jams again and again in the same printer tray.", "worn pickup rollers or the wrong paper type"),
    ("Several sheets feed into the printer at once.", "a worn separation pad"),
    ("A laser printer prints completely blank pages.", "an empty toner cartridge or a failed transfer step"),
    ("Printed pages show a faded vertical stripe.", "low toner or a dirty drum"),
    ("A laptop screen is very dim but the image can be seen with a flashlight.", "a failed backlight"),
    ("A desktop does nothing at all when the power button is pressed.", "no power from the outlet or a failed power supply"),
    ("A PC is very slow and the drive light stays on constantly.", "too little RAM, causing heavy use of virtual memory"),
    ("A new graphics card shows artifacts and the PC crashes in games.", "the card is overheating or lacks enough power"),
    ("A RAID 5 array is still working but shows a “degraded” warning.", "one drive in the array has failed"),
    ("A phone’s touch screen responds in the wrong places.", "the digitizer needs calibration or replacement"),
    ("A mobile device cannot connect to the corporate email after a password change.", "the saved credentials on the device are out of date"),
    ("A projector shows the image with the wrong colors.", "a loose or damaged video cable"),
    ("Fans spin at full speed and the CPU temperature is very high.", "dried thermal paste or a dust-clogged heat sink"),
    ("A USB device is not recognized after being plugged in.", "a missing or corrupted driver"),
]


def hw_trouble(R, lv):
    s, a = R.choice(HW_TROUBLE)
    if R.random() < 0.5:
        w = [x[0] for x in HW_TROUBLE if x[1] != a]
        R.shuffle(w)
        return item("Which symptom is most likely caused by this: %s?" % a, s, w, "%s Cause: %s." % (s, a))
    w = [x[1] for x in HW_TROUBLE if x[1] != a]
    R.shuffle(w)
    return item("What is the most likely cause? " + s, a, w, "%s Most likely: %s." % (s, a))


def units_calc(R, lv):
    k = R.randrange(3)
    if k == 0:
        size = R.choice([1, 2, 4, 5, 8, 10, 20, 50])
        sp = R.choice([10, 20, 50, 100, 200, 500])
        sec = size * 8000 / sp
        return item("About how long does it take to transfer a %d GB file over a %d Mbps link? (1 GB = 8,000 megabits.)" % (size, sp),
                    "%s seconds" % num(sec), ["%s seconds" % num(x) for x in (size * 1000 / sp, sec * 8, size * 8 / sp, sec / 2) if num(x) != num(sec)],
                    "%d × 8,000 = %s megabits; ÷ %d Mbps = %s seconds." % (size, num(size * 8000), sp, num(sec)))
    if k == 1:
        n = R.choice([2, 4, 8, 16, 32, 64, 128, 256, 512, 1024])
        b = n.bit_length() - 1
        return item("How many bits are needed to give %d different values?" % n, str(b), [str(x) for x in (b + 1, b - 1, n // 2, n) if x > 0 and x != b],
                    "2^%d = %d." % (b, n))
    x = R.randrange(16, 256)
    if R.random() < 0.5:
        rev = int(("%X" % x)[::-1], 16)
        return item("What is the decimal number %d in hexadecimal?" % x, "%X" % x, ["%X" % y for y in (x + 16, x - 1, rev if rev != x else x + 2)],
                    "%d = %d × 16 + %d, so it is %X." % (x, x // 16, x % 16, x))
    return item("What is the hexadecimal number %X in decimal?" % x, str(x), [str(y) for y in (x + 16, x - 16, x + 1)],
                "%X = %d × 16 + %d = %d." % (x, x // 16, x % 16, x))


# ------------------------------------------------------------------ operating systems (A+ Core 2)
WIN = [
    ("chkdsk", "checks a drive for file system errors and bad sectors"), ("sfc /scannow", "checks and repairs protected Windows system files"),
    ("diskpart", "manages disks, partitions and volumes from the command line"), ("gpupdate /force", "applies Group Policy changes right away"),
    ("gpresult", "shows which Group Policy settings apply to a user or computer"), ("robocopy", "copies folders reliably, with retries and mirroring"),
    ("xcopy", "copies files and folder trees"), ("net use", "maps a drive letter to a network share"), ("net user", "manages local user accounts"),
    ("shutdown /r /t 0", "restarts the computer immediately"), ("format", "prepares a volume with a file system, erasing it"), ("tasklist", "lists running processes"),
    ("taskkill", "ends a running process"), ("winver", "shows the Windows version and build"), ("whoami", "shows the signed-in user name"),
    ("dism", "repairs the Windows system image"), ("md", "makes a new directory"), ("rmdir", "removes a directory"), ("hostname", "shows the computer’s name"),
]
TOOLS = [
    ("Event Viewer", "shows logs of application, security and system events"), ("Device Manager", "shows hardware devices and their drivers"),
    ("Disk Management", "creates, formats and resizes partitions"), ("Task Manager", "shows and ends running apps and processes and their resource use"),
    ("Services (services.msc)", "starts, stops and sets the startup type of background services"), ("Performance Monitor", "records performance counters over time"),
    ("Registry Editor (regedit)", "edits the Windows registry"), ("System Configuration (msconfig)", "sets boot options and startup services"),
    ("Resource Monitor", "shows detailed live CPU, memory, disk and network use"), ("Local Security Policy", "sets password and account lockout policies on one computer"),
    ("Certificate Manager (certmgr.msc)", "views and manages a user’s certificates"), ("Task Scheduler", "runs programs automatically at set times or events"),
]
LINUX = [
    ("ls", "lists the files in a directory"), ("pwd", "prints the current working directory"), ("cd", "changes the current directory"),
    ("cp", "copies files"), ("mv", "moves or renames files"), ("rm", "deletes files"), ("chmod", "changes file permissions"),
    ("chown", "changes the owner of a file"), ("sudo", "runs a command with administrator (root) rights"), ("grep", "searches text for a pattern"),
    ("find", "searches for files by name or other attributes"), ("ps", "lists running processes"), ("top", "shows a live view of processes and resource use"),
    ("kill", "sends a signal to end a process"), ("df", "shows free disk space on each file system"), ("du", "shows how much space files and folders use"),
    ("cat", "shows the contents of a file"), ("nano", "edits a text file in the terminal"), ("man", "shows the manual page for a command"),
    ("apt", "installs and updates packages on Debian and Ubuntu"), ("dnf", "installs and updates packages on Red Hat and Fedora"),
]
MAC = [("Time Machine", "backs up a Mac automatically"), ("Spotlight", "searches files, apps and settings"), ("Keychain Access", "stores passwords and certificates"),
       ("FileVault", "encrypts the startup disk"), ("Finder", "browses files and folders"), ("Mission Control", "shows all open windows and desktops"),
       ("Disk Utility", "checks, repairs and formats drives"), ("Activity Monitor", "shows running processes and resource use")]
FS = [("NTFS", "the default Windows file system, with permissions and encryption"), ("FAT32", "an old file system limited to 4 GB per file"),
      ("exFAT", "a file system for flash drives, with no 4 GB file limit"), ("ext4", "a common Linux file system"), ("APFS", "the current macOS file system")]


def chmod(R, lv):
    d = [R.choice([7, 7, 6, 5, 4]), R.choice([5, 4, 6, 0, 7]), R.choice([4, 0, 5, 1])]
    def sym(n):
        return ("r" if n & 4 else "-") + ("w" if n & 2 else "-") + ("x" if n & 1 else "-")
    code = "%d%d%d" % tuple(d)
    s = "".join(sym(x) for x in d)
    if R.random() < 0.5:
        w = ["".join(sym(x) for x in (d[1], d[0], d[2])), "".join(sym(x ^ 1) for x in d), "".join(sym(x) for x in (d[0], d[2], d[1])),
             "".join(sym(7 - x) for x in d)]
        return item("Which permission string matches chmod %s?" % code, s, [x for x in dict.fromkeys(w) if x != s],
                    "r = 4, w = 2, x = 1: %s." % ", ".join("%d = %s" % (x, sym(x)) for x in d))
    w = ["%d%d%d" % (d[1], d[0], d[2]), "%d%d%d" % tuple(7 - x for x in d), "%d%d%d" % (d[0], d[2], d[1]), "%d%d%d" % (d[0], min(7, d[1] + 1), d[2])]
    return item("Which numeric mode gives the permissions %s?" % s, code, [x for x in dict.fromkeys(w) if x != code],
                "r = 4, w = 2, x = 1 for owner, group and others: %s." % code)


def os_cmds(R, lv):
    k = R.randrange(8)
    if k == 0:
        return pick(R, WIN, 0, 1, "Which Windows command %s?", lambda r: "%s %s." % (r[0], r[1]))
    if k == 1:
        return pick(R, WIN, 1, 0, "What does the Windows command %s do?", lambda r: "%s %s." % (r[0], r[1]))
    if k == 2:
        return pick(R, TOOLS, 0, 1, "Which Windows tool %s?", lambda r: "%s %s." % (r[0], r[1]))
    if k == 3:
        return pick(R, LINUX, 0, 1, "Which Linux command %s?", lambda r: "%s %s." % (r[0], r[1]))
    if k == 4:
        return pick(R, LINUX, 1, 0, "What does the Linux command %s do?", lambda r: "%s %s." % (r[0], r[1]))
    if k == 5:
        return pick(R, MAC, 0, 1, "Which macOS feature %s?", lambda r: "%s %s." % (r[0], r[1]))
    if k == 6:
        return pick(R, FS, 0, 1, "Which file system is %s?", lambda r: "%s is %s." % (r[0], r[1]))
    return chmod(R, lv)


OPS = [
    ("Which backup type copies only the files changed since the last full or incremental backup?", "incremental", ["differential", "full", "synthetic full"]),
    ("Which backup type copies all files changed since the last full backup?", "differential", ["incremental", "full", "snapshot"]),
    ("What does the 3-2-1 backup rule say?", "keep 3 copies on 2 kinds of media with 1 copy off site", ["back up 3 times a day for 2 weeks", "use 3 drives in RAID 2 with 1 spare", "test 3 backups every 2 months"]),
    ("What should a technician wear to prevent electrostatic discharge damage?", "an antistatic wrist strap", ["rubber gloves", "safety glasses", "a back brace"]),
    ("Where should a technician find how to handle a chemical safely?", "the safety data sheet (SDS)", ["the user manual", "the warranty card", "the change log"]),
    ("What is the first step in change management?", "submit a request for change with its purpose and scope", ["install the change in production", "tell users after the change", "roll back the change"]),
    ("Which document tells what to do if a change fails?", "a rollback (backout) plan", ["an acceptable use policy", "a service level agreement", "a network diagram"]),
    ("What kind of data is a patient’s medical record?", "protected health information (PHI)", ["public information", "intellectual property", "open data"]),
    ("What kind of data is a customer’s full name with a Social Security number?", "personally identifiable information (PII)", ["public information", "metadata", "open data"]),
    ("Which license lets software be used, changed and shared freely?", "an open-source license", ["a single-user commercial license", "an enterprise site license", "a trial license"]),
    ("What should a technician do first when finding illegal content on a customer’s PC?", "stop, preserve the evidence and report it through proper channels", ["delete it right away", "copy it to a USB drive", "ignore it"]),
    ("Which document defines what users may and may not do on company systems?", "an acceptable use policy (AUP)", ["a rollback plan", "a network topology diagram", "an inventory list"]),
    ("What is the safest way to lift a heavy server?", "bend the knees, keep the back straight and get help if needed", ["bend at the waist", "lift with the arms only", "twist while lifting"]),
    ("What should be used to put out a fire in electrical equipment?", "a Class C (CO₂ or dry chemical) extinguisher", ["water", "a Class A foam extinguisher only", "a wet towel"]),
    ("Which communication skill is most important when a customer describes a problem?", "listen actively and do not interrupt", ["finish their sentences", "use technical jargon", "check your phone while they talk"]),
]


def ops(R, lv):
    q, a, w = R.choice(OPS)
    w = list(w)
    R.shuffle(w)
    return item(q, a, w, "%s Answer: %s." % (q, a))


# ------------------------------------------------------------------ security
ATTACKS = [
    ("An email that looks like it comes from the bank asks users to “verify” their password on a linked site.", "phishing"),
    ("A caller pretends to be from the help desk and asks an employee to read out a one-time code.", "vishing"),
    ("A text message says a package is held and asks the user to pay a fee through a link.", "smishing"),
    ("A carefully written email targets the company’s CEO with a fake legal notice.", "whaling"),
    ("An attacker registers a domain that differs from the company’s by one letter.", "typosquatting"),
    ("Attackers infect a web site that employees of a target company often visit.", "a watering hole attack"),
    ("A person follows an employee through a secure door without badging in.", "tailgating"),
    ("Someone looks over a user’s shoulder to read a PIN.", "shoulder surfing"),
    ("An attacker searches the trash for printed passwords and invoices.", "dumpster diving"),
    ("Files on a server are encrypted and a note demands cryptocurrency for the key.", "ransomware"),
    ("Malware spreads by itself from computer to computer across the network.", "a worm"),
    ("A free game secretly installs a program that gives an attacker remote control.", "a Trojan (remote access Trojan)"),
    ("Malware hides deep in the operating system and conceals its own processes.", "a rootkit"),
    ("Software records every key a user types and sends it to an attacker.", "a keylogger"),
    ("Code planted by an insider deletes records on a set date.", "a logic bomb"),
    ("A web form input of ' OR 1=1 -- returns every row in the database.", "SQL injection"),
    ("A comment field stores a script that runs in other users’ browsers.", "cross-site scripting (XSS)"),
    ("A link makes a logged-in user’s browser send an unwanted funds transfer request.", "cross-site request forgery (CSRF)"),
    ("A program writes more data than a memory buffer can hold, overwriting nearby memory.", "a buffer overflow"),
    ("A request uses repeated “dot-dot-slash” parent-folder steps in a file name to read files outside the web folder.", "directory traversal"),
    ("Thousands of hijacked devices flood a web site with traffic until it goes down.", "a distributed denial-of-service (DDoS) attack"),
    ("An attacker secretly relays and reads traffic between a user and a web site.", "an on-path (man-in-the-middle) attack"),
    ("Fake ARP replies link the attacker’s MAC address to the gateway’s IP address.", "ARP poisoning"),
    ("An attacker tries one common password against many different accounts.", "password spraying"),
    ("Usernames and passwords leaked from one site are tried on many other sites.", "credential stuffing"),
    ("A captured login message is sent again later to gain access.", "a replay attack"),
    ("A rogue access point copies the name of the company’s Wi-Fi network.", "an evil twin"),
]
ATK_NAMES = sorted({a for _, a in ATTACKS})


def attacks(R, lv):
    s, a = R.choice(ATTACKS)
    near = {"phishing": ["vishing", "smishing", "whaling"], "vishing": ["phishing", "smishing", "pretexting"], "smishing": ["phishing", "vishing", "whaling"],
            "whaling": ["phishing", "vishing", "typosquatting"]}
    w = near.get(a) or [x for x in ATK_NAMES if x != a]
    if a not in near:
        R.shuffle(w)
    return item("Which attack does this describe? " + s, a, list(w), "%s This is %s." % (s, a))


CRYPTO = [("AES", "symmetric encryption"), ("3DES", "symmetric encryption"), ("ChaCha20", "symmetric encryption"), ("RSA", "asymmetric encryption"),
          ("ECC", "asymmetric encryption"), ("Diffie-Hellman", "key exchange"), ("SHA-256", "hashing"), ("MD5", "hashing"), ("HMAC", "message authentication with a shared key"),
          ("bcrypt", "password hashing with key stretching")]
CRYPTO_Q = [
    ("Which key does a sender use to create a digital signature?", "the sender’s private key", ["the sender’s public key", "the receiver’s public key", "a shared session key"]),
    ("Which key is used to encrypt a message so that only the receiver can read it?", "the receiver’s public key", ["the receiver’s private key", "the sender’s private key", "a hash of the message"]),
    ("What does adding a salt before hashing a password prevent?", "attacks with precomputed (rainbow) tables", ["phishing", "buffer overflows", "denial of service"]),
    ("What does a certificate revocation list (CRL) show?", "certificates that are no longer trusted", ["certificates waiting to be signed", "all root certificates", "expired passwords"]),
    ("What does OCSP do?", "checks the revocation status of a single certificate online", ["issues new certificates", "encrypts web traffic", "stores private keys"]),
    ("Which file does a server send to a CA to request a certificate?", "a certificate signing request (CSR)", ["a CRL", "a private key", "a PFX file with the CA key"]),
    ("Which property does hashing provide?", "integrity", ["confidentiality", "availability", "non-repudiation by itself"]),
    ("What is key stretching?", "making a key harder to crack by hashing it many times", ["using a longer cable", "sharing a key with more users", "storing the key in the cloud"]),
]
CONTROLS = [
    ("A company installs a firewall to block unwanted traffic.", "technical", "preventive"),
    ("Security guards check badges at the entrance.", "physical", "preventive"),
    ("The company writes a policy that all staff must complete security training.", "managerial", "directive"),
    ("A camera records the server room door.", "physical", "detective"),
    ("Logs are reviewed every week for unusual sign-ins.", "operational", "detective"),
    ("Backups are restored after a ransomware attack.", "operational", "corrective"),
    ("A sign warns that the area is under video surveillance.", "physical", "deterrent"),
    ("An intrusion detection system alerts on suspicious traffic.", "technical", "detective"),
    ("A temporary manual review is used because a system cannot enforce separation of duties.", "operational", "compensating"),
    ("Antivirus software quarantines a malicious file.", "technical", "corrective"),
    ("A fence surrounds the data center.", "physical", "preventive"),
]
CIA = [("Encrypting a laptop’s drive so a thief cannot read the files.", "confidentiality"), ("Using hashes to show that a downloaded file was not changed.", "integrity"),
       ("Adding a second power supply so a server stays up if one fails.", "availability"), ("Requiring a digital signature so a sender cannot deny sending a message.", "non-repudiation"),
       ("Limiting a medical record to the doctors who treat the patient.", "confidentiality"), ("Keeping a standby site that can take over during a disaster.", "availability"),
       ("Detecting that an attacker changed the amount in a payment record.", "integrity")]
AUTHF = [("a password", "something you know"), ("a PIN", "something you know"), ("a fingerprint", "something you are"), ("a face scan", "something you are"),
         ("a smart card", "something you have"), ("a hardware security key", "something you have"), ("a code from an authenticator app on a phone", "something you have"),
         ("signing in only from inside the office network", "somewhere you are")]
ACM = [("Access is based on the user’s job title, such as “nurse” or “accountant.”", "role-based access control (RBAC)"),
       ("Classification labels such as Secret and Top Secret decide who can read files.", "mandatory access control (MAC)"),
       ("The owner of a file decides who else may open it.", "discretionary access control (DAC)"),
       ("Access depends on several attributes, such as department, location and time of day.", "attribute-based access control (ABAC)"),
       ("A firewall rule allows remote access only between 8 a.m. and 6 p.m.", "rule-based access control")]
IR = ["preparation", "detection", "analysis", "containment", "eradication", "recovery", "lessons learned"]
VOL = ["CPU registers and cache", "RAM", "swap or page file", "local disk", "remote logs", "archived backups"]


def risk(R, lv):
    av = R.choice([20000, 50000, 80000, 100000, 120000, 200000, 250000, 500000])
    ef = R.choice([10, 20, 25, 40, 50, 75, 100])
    aro = R.choice([0.1, 0.2, 0.25, 0.5, 1, 2, 3])
    sle = av * ef / 100
    ale = sle * aro
    f = lambda x: "${:,.0f}".format(x)
    if R.random() < 0.5:
        return item("An asset is worth %s and one incident would destroy %d%% of its value. What is the single loss expectancy (SLE)?" % (f(av), ef), f(sle),
                    [f(x) for x in (av, av * ef, sle * 2, av - sle) if f(x) != f(sle)], "SLE = asset value × exposure factor = %s × %d%% = %s." % (f(av), ef, f(sle)))
    return item("The SLE of an incident is %s and it is expected %s time%s a year. What is the annualized loss expectancy (ALE)?"
                % (f(sle), num(aro), "" if aro == 1 else "s"), f(ale), [f(x) for x in (sle, sle / aro, sle + aro, ale * 10) if f(x) != f(ale)],
                "ALE = SLE × ARO = %s × %s = %s." % (f(sle), num(aro), f(ale)))


SEC_FACTS = [
    ("What does RPO (recovery point objective) measure?", "the most data, in time, that can be lost", ["how long a system can be down", "the average time between failures", "the cost of a single incident"]),
    ("What does RTO (recovery time objective) measure?", "how long a system can be down before it must be restored", ["the most data that can be lost", "the time to detect an attack", "the number of backups"]),
    ("What does MTBF describe?", "the average time a device runs between failures", ["the time to repair a device", "the time data can be lost", "the time to restore a backup"]),
    ("Which principle gives users only the access they need for their job?", "least privilege", ["separation of duties", "defense in depth", "implicit trust"]),
    ("Which principle says no single person should complete a sensitive task alone?", "separation of duties", ["least privilege", "job rotation", "single sign-on"]),
    ("What is zero trust?", "never trusting a request by default and verifying every access", ["trusting all devices on the internal network", "turning off all firewalls", "using no passwords"]),
    ("Which regulation protects health information in the United States?", "HIPAA", ["PCI DSS", "GDPR", "SOX"]),
    ("Which standard applies to companies that process credit card payments?", "PCI DSS", ["HIPAA", "FERPA", "GDPR"]),
    ("Which regulation protects the personal data of people in the European Union?", "GDPR", ["HIPAA", "PCI DSS", "SOX"]),
    ("What does a data processor do?", "handles personal data on behalf of the controller", ["decides why and how data is used", "owns the company", "audits the controller"]),
    ("Which document lists vulnerabilities with a severity score?", "a vulnerability scan report with CVSS scores", ["an acceptable use policy", "a network diagram", "a change request"]),
    ("Which tool gathers and correlates logs from many systems for analysis?", "a SIEM", ["a load balancer", "a hypervisor", "a KVM switch"]),
    ("What is the purpose of a honeypot?", "to lure attackers to a decoy system and study them", ["to speed up web traffic", "to back up servers", "to filter spam"]),
    ("What does DLP (data loss prevention) do?", "detects and blocks sensitive data from leaving the organization", ["recovers deleted files", "balances network load", "encrypts the hard drive"]),
    ("What does a VPN create?", "an encrypted tunnel over an untrusted network", ["a faster internet connection", "a new IP address range for the LAN", "a backup of the network"]),
    ("Which wireless security protocol is the most secure?", "WPA3", ["WPA2-TKIP", "WEP", "WPA"]),
    ("What does MDM software let a company do?", "manage and secure employees’ mobile devices", ["design web pages", "back up servers", "route network traffic"]),
    ("What is sandboxing?", "running code in an isolated environment so it cannot harm the system", ["deleting old files", "adding RAM", "encrypting email"]),
]


def security(R, lv):
    k = R.randrange(10)
    if k == 0:
        return attacks(R, lv)
    if k == 1:
        n, t = R.choice(CRYPTO)
        w = [x for x in sorted({c[1] for c in CRYPTO}) if x != t]
        R.shuffle(w)
        return item("What kind of cryptography is %s?" % n, t, w, "%s is %s." % (n, t))
    if k == 2:
        q, a, w = R.choice(CRYPTO_Q + SEC_FACTS)
        w = list(w)
        R.shuffle(w)
        return item(q, a, w, "%s Answer: %s." % (q, a))
    if k == 3:
        s, c, t = R.choice(CONTROLS)
        if R.random() < 0.5:
            return item("Which control category is this? " + s, c, [x for x in ("technical", "managerial", "operational", "physical") if x != c],
                        "%s It is a %s control (%s)." % (s, c, t))
        return item("Which control type is this? " + s, t, [x for x in ("preventive", "detective", "corrective", "deterrent", "compensating", "directive") if x != t][:4],
                    "%s It is a %s control." % (s, t))
    if k == 4:
        s, a = R.choice(CIA)
        return item("Which security goal does this support? " + s, a, [x for x in ("confidentiality", "integrity", "availability", "non-repudiation") if x != a],
                    "%s This supports %s." % (s, a))
    if k == 5:
        f, a = R.choice(AUTHF)
        return item("Which authentication factor is %s?" % f, a, [x for x in ("something you know", "something you have", "something you are", "somewhere you are") if x != a],
                    "%s is %s." % (f[0].upper() + f[1:], a))
    if k == 6:
        s, a = R.choice(ACM)
        return item("Which access control model is this? " + s, a, [x[1] for x in ACM if x[1] != a], "%s This is %s." % (s, a))
    if k == 7:
        i = R.randrange(len(IR) - 1)
        w = [x for j, x in enumerate(IR) if j != i + 1]
        R.shuffle(w)
        return item("In the incident response process, which phase comes after %s?" % IR[i], IR[i + 1], w, "Order: " + ", ".join(IR) + ".")
    if k == 8:
        a, b = sorted(R.sample(range(len(VOL)), 2))
        x, y = VOL[a], VOL[b]
        if R.random() < 0.5:
            x, y = y, x
        first = VOL[a]
        others = [v for v in VOL if v not in (x, y)]
        R.shuffle(others)
        return item("By the order of volatility, which should be collected first: %s or %s?" % (x, y), first, [VOL[b], others[0], "it does not matter"],
                    "Collect the most volatile first: " + ", ".join(VOL) + ".")
    return risk(R, lv)


MAKERS = {"ports": ports, "subnet": subnet, "addresses": addresses, "net_basics": net_basics, "net_cmds": net_cmds, "net_trouble": net_trouble,
          "method": method, "hardware": hardware, "raid": raid, "hw_trouble": hw_trouble, "units_calc": units_calc, "os_cmds": os_cmds, "chmod": chmod,
          "ops": ops, "attacks": attacks, "security": security, "risk": risk}
