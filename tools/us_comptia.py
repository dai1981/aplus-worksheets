# -*- coding: utf-8 -*-
"""
CompTIA certification practice: A+ Core 1 (220-1201), A+ Core 2 (220-1202), Network+ (N10-009), Security+ (SY0-701).
country `us`, subject `comptia` (name "CompTIA"), grades a-plus-core-1, a-plus-core-2, network-plus, security-plus.
Each unit has 100 questions in 5 sets of 20 (from the exam objectives’ domains). Questions come from us_comptia_own
(computed questions: subnetting, RAID, ports, chmod, risk) and us_comptia_terms (term tables).
  python3 tools/us_comptia.py a-plus-core-1 [slug|n …] [--dry]
seed: 2500000 + 1000 × grade + sort.
"""
import json, os, random, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from ws_common import write_unit, balance
import us_adult  # noqa: F401  (American spelling and checks)
import us_ap as A
import us_comptia_own as O
import us_comptia_terms as TT
from us_ap_own import item, body

UPDATED = "2026-12-16"
GRADES = ["a-plus-core-1", "a-plus-core-2", "network-plus", "security-plus"]
EXAM = {"a-plus-core-1": ("A+ Core 1 (220-1201)", "https://www.comptia.org/certifications/a"),
        "a-plus-core-2": ("A+ Core 2 (220-1202)", "https://www.comptia.org/certifications/a"),
        "network-plus": ("Network+ (N10-009)", "https://www.comptia.org/certifications/network"),
        "security-plus": ("Security+ (SY0-701)", "https://www.comptia.org/certifications/security")}


def _pk(rows, i_ans, i_q, q, e):
    return lambda R, lv: O.pick(R, rows, i_ans, i_q, q, e)


M = dict(O.MAKERS)
M.update(TT.MAKERS)
M.update({
    "win_cmd": lambda R, lv: (_pk(O.WIN, 0, 1, "Which Windows command %s?", lambda r: "%s %s." % (r[0], r[1])) if R.random() < 0.5
                              else _pk(O.WIN, 1, 0, "What does the Windows command %s do?", lambda r: "%s %s." % (r[0], r[1])))(R, lv),
    "win_tool": lambda R, lv: (_pk(O.TOOLS, 0, 1, "Which Windows tool %s?", lambda r: "%s %s." % (r[0], r[1])) if R.random() < 0.5
                               else _pk(O.TOOLS, 1, 0, "What does %s do?", lambda r: "%s %s." % (r[0], r[1])))(R, lv),
    "linux": lambda R, lv: (_pk(O.LINUX, 0, 1, "Which Linux command %s?", lambda r: "%s %s." % (r[0], r[1])) if R.random() < 0.5
                            else _pk(O.LINUX, 1, 0, "What does the Linux command %s do?", lambda r: "%s %s." % (r[0], r[1])))(R, lv),
    "mac": lambda R, lv: (_pk(O.MAC, 0, 1, "Which macOS feature %s?", lambda r: "%s %s." % (r[0], r[1])) if R.random() < 0.5
                          else _pk(O.MAC, 1, 0, "What does %s do on a Mac?", lambda r: "%s %s." % (r[0], r[1])))(R, lv),
    "fs": _pk(O.FS, 0, 1, "Which file system is %s?", lambda r: "%s is %s." % (r[0], r[1])),
    "hwfacts": lambda R, lv: (lambda q: item(q[0], q[1], R.sample(q[2], 3), "%s Answer: %s." % (q[0], q[1])))(R.choice(O.HW)),
    "laser": lambda R, lv: O.hardware(R, 0.5) if False else _laser(R),
})


def _laser(R):
    L = O.LASER
    i = R.randrange(len(L) - 1)
    w = [x for j, x in enumerate(L) if j != i + 1]
    R.shuffle(w)
    if R.random() < 0.5:
        return item("In the laser printing process, which step comes after %s?" % L[i], L[i + 1], w, "Order: " + ", ".join(L) + ".")
    j = R.randrange(len(L))
    w = [x for k, x in enumerate(L) if k != j]
    R.shuffle(w)
    return item("What is step %d of the seven-step laser printing process?" % (j + 1), L[j], w, "Order: " + ", ".join(L) + ".")


DAYS = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]


def backup(R, lv):
    """restore sets for full + incremental / differential schedules"""
    kind = R.choice(["incremental", "differential"])
    f = R.randrange(7)
    k = R.randint(3, 6)
    fail = DAYS[(f + k) % 7]
    nights = [DAYS[(f + i) % 7] for i in range(1, k)]
    if R.random() < 0.5:
        n = 1 + (len(nights) if kind == "incremental" else 1)
        w = sorted({1 + len(nights), 2, 1, len(nights), len(nights) + 2} - {n} - {0})
        R.shuffle(w)
        return item("A full backup runs on %s night and %s backups run on the other nights. The server fails on %s morning. How many backup sets are needed to restore?"
                    % (DAYS[f], kind, fail), str(n), [str(x) for x in w],
                    "Restore the full backup, then %s." % ("every incremental backup made since it (%d)" % len(nights) if kind == "incremental" else "only the latest differential backup"))
    last = nights[-1]
    a = "the full backup and %s" % ("the incremental backups from " + ", ".join(nights) if kind == "incremental" else "the differential backup from " + last)
    w = ["only the full backup", "the full backup and the %s backup from %s" % ("differential" if kind == "incremental" else "incremental", last),
         "only the %s backup from %s" % (kind, last), "the full backup and the %s backup from %s" % (kind, nights[0])]
    w = [x for x in w if x != a]
    return item("Full backups run on %s night and %s backups on the other nights. The server fails on %s morning. Which backups are needed?"
                % (DAYS[f], kind, fail), a, w, "An %s backup holds changes since the last backup of any kind; a differential holds changes since the last full backup." % kind
                if kind == "incremental" else "A differential backup holds every change since the last full backup, so only the latest one is needed.")


M["backup"] = backup


def S(title, *mk):
    return (title, list(mk))


def U(slug, dom, title, kb, ks, std, sets, think, ex, mist, faq):
    return dict(slug=slug, dom=dom, title=title, kb=kb, ks=ks, std=std, sets=sets, body=body(think, ex, mist), faq=[{"q": q, "a": a} for q, a in faq])


UNITS = {
    "a-plus-core-1": [
        U("hardware-components", "Hardware", "Motherboards, CPUs, Memory and Power",
          "Match each part to its job", "CPUs, motherboards, memory, expansion cards, power supplies, displays and peripherals.",
          "Install and configure motherboards, CPUs, RAM, add-on cards, power supplies and display devices",
          [S("Parts and their jobs", "t_hw"), S("Hardware facts", "hwfacts", "t_hw"), S("Numbers in computing", "units_calc"),
           S("Choose the part", "t_hw", "hwfacts"), S("Mixed review", "hwfacts", "t_hw", "units_calc")],
          ["Learn each component with its <b>job</b> and its <b>connector or form factor</b>: DIMM for desktops, SODIMM for laptops, PCIe x16 for graphics, the 24-pin connector for the motherboard.",
           "Know the numbers: an ATX power supply gives +3.3 V, +5 V and +12 V; SATA III runs at 6 Gbps; USB 3.2 Gen 2 at 10 Gbps.",
           "Firmware (BIOS/UEFI) runs POST, holds settings in CMOS and can enforce Secure Boot; a TPM stores encryption keys."],
          [("Which memory module fits most laptops?", ["Desktops use DIMMs", "Laptops use the smaller SODIMM"], "SODIMM")],
          ["Confusing a SODIMM with a DIMM.", "Thinking ECC memory is faster; it corrects errors.", "Mixing up the CMOS battery (keeps settings and the clock) with the TPM (stores keys)."],
          [("What does ECC memory do?", "It detects and corrects single-bit memory errors, so servers stay stable."),
           ("Why does a PC lose its date and time when unplugged?", "The CMOS battery on the motherboard is dead and must be replaced.")]),
        U("storage-printers-and-peripherals", "Hardware", "Storage, RAID and Printers",
          "Know the RAID levels and print steps", "HDD and SSD types, NVMe, RAID levels and capacity, and laser, inkjet, thermal and impact printers.",
          "Install storage devices, RAID and printers; know the laser printing process",
          [S("Storage terms", "t_storage"), S("RAID", "raid"), S("Printers", "t_printers"), S("The laser printing process", "laser", "t_printers"),
           S("Mixed review", "raid", "t_storage", "t_printers")],
          ["<b>RAID 0</b> stripes (no fault tolerance), <b>RAID 1</b> mirrors, <b>RAID 5</b> uses one drive of parity, <b>RAID 6</b> two, <b>RAID 10</b> mirrors and stripes.",
           "Usable space: RAID 5 = (n − 1) drives, RAID 6 = (n − 2) drives, RAID 1 and 10 = half.",
           "Laser printing: processing, charging, exposing, developing, transferring, fusing, cleaning."],
          [("Four 4 TB drives are in RAID 5. What is the usable space?", ["(4 − 1) × 4 TB"], "12 TB")],
          ["Calling RAID 0 a backup; it has no redundancy.", "Forgetting that RAID 6 needs at least four drives.", "Blaming the toner when pages smear; the fuser is usually at fault."],
          [("Is RAID a backup?", "No. RAID keeps a system running when a drive fails, but it does not protect against deletion, ransomware or fire. Keep separate backups."),
           ("Which printer is used for receipts?", "A thermal printer, which heats special paper.")]),
        U("networking", "Networking", "Networking Hardware, Cables and Ports",
          "Ports, cables and devices", "TCP and UDP ports, network devices, cable categories, connectors and Wi-Fi standards.",
          "Compare TCP and UDP ports and protocols; compare networking hardware, cables, connectors and wireless standards",
          [S("Ports and protocols", "ports"), S("Network devices", "t_netdev"), S("Cables, connectors and Wi-Fi", "net_basics"),
           S("Addresses", "addresses"), S("Mixed review", "ports", "net_basics", "t_netdev")],
          ["Memorize the common ports: 22 SSH, 25 SMTP, 53 DNS, 67/68 DHCP, 80 HTTP, 110 POP3, 143 IMAP, 443 HTTPS, 445 SMB, 3389 RDP.",
           "Cat 5e carries 1 Gbps and Cat 6a carries 10 Gbps up to 100 meters; fiber goes much farther.",
           "An address starting 169.254 means the computer could not reach a DHCP server (APIPA)."],
          [("Which port does RDP use?", ["Remote Desktop Protocol"], "3389")],
          ["Mixing up POP3 (110) and IMAP (143).", "Thinking a hub and a switch are the same; a switch forwards by MAC address.", "Using Telnet instead of SSH."],
          [("What is the difference between TCP and UDP?", "TCP sets up a connection and resends lost data; UDP sends without a connection and is faster but not guaranteed."),
           ("What does a 169.254.x.x address mean?", "The computer gave itself an APIPA address because it could not reach a DHCP server.")]),
        U("mobile-devices-virtualization-and-cloud", "Mobile Devices / Virtualization and Cloud Computing", "Mobile Devices, Virtualization and Cloud",
          "IaaS, PaaS, SaaS", "Mobile connectivity and management, hypervisors, virtual machines and cloud service and deployment models.",
          "Configure mobile devices and accessories; summarize virtualization and cloud computing concepts",
          [S("Mobile devices", "t_mobile"), S("Mobile management", "t_mobile"), S("Virtualization", "t_cloud"), S("Cloud models", "t_cloud", "hwfacts"),
           S("Mixed review", "t_mobile", "t_cloud")],
          ["<b>IaaS</b> gives virtual servers, <b>PaaS</b> a platform for code, <b>SaaS</b> a finished application.",
           "A <b>Type 1</b> hypervisor runs on bare metal; a <b>Type 2</b> hypervisor runs on an operating system.",
           "Mobile devices connect by Wi-Fi, cellular, Bluetooth and NFC; companies manage them with MDM."],
          [("A company rents virtual machines and manages their operating systems. Which model is this?", ["The customer manages the OS, so it is infrastructure"], "IaaS")],
          ["Calling web email IaaS; it is SaaS.", "Thinking a container includes its own kernel; containers share the host’s kernel.", "Confusing tethering (sharing a phone’s connection) with pairing."],
          [("What is the difference between a virtual machine and a container?", "A virtual machine runs a full operating system on virtual hardware; a container packages an app and shares the host’s kernel, so it is lighter."),
           ("What does MDM do?", "Mobile device management lets a company enforce policies, push apps and wipe lost devices.")]),
        U("hardware-and-network-troubleshooting", "Hardware and Network Troubleshooting", "Hardware and Network Troubleshooting",
          "Identify, theorize, test, fix, verify, document", "The troubleshooting method and common hardware, printer, display, storage and network problems.",
          "Apply the troubleshooting methodology; troubleshoot motherboards, RAM, CPU, power, storage, displays, mobile devices, printers and networks",
          [S("The troubleshooting method", "method"), S("Hardware problems", "hw_trouble"), S("Network problems", "net_trouble"),
           S("Commands", "net_cmds"), S("Mixed review", "hw_trouble", "net_trouble", "method")],
          ["Use the six-step method (plus documentation): identify the problem, theorize, test the theory, plan and implement, verify, then document.",
           "Start from the symptom: overheating points to fans and thermal paste, smeared prints to the fuser, a 169.254 address to DHCP."],
          [("A user has a 169.254.x.x address. What is the likely cause?", ["APIPA is assigned when no DHCP server answers"], "the DHCP server could not be reached")],
          ["Changing several things at once, so the real cause is unknown.", "Skipping verification and documentation."],
          [("Why document at the end?", "So the fix can be reused and the history of the problem is known."),
           ("What should be done before making changes?", "Back up data and consider the effect on the business; follow change management.")]),
    ],
    "a-plus-core-2": [
        U("windows-tools-and-commands", "Operating Systems", "Windows Tools and Commands",
          "Know which tool does what", "Command-line tools, Control Panel and Settings tools, editions, accounts and Windows security features.",
          "Use Microsoft Windows command-line and graphical tools; configure Windows settings, editions, accounts and security features",
          [S("Commands", "win_cmd"), S("Tools", "win_tool"), S("Windows features", "t_win"), S("Commands and tools", "win_cmd", "win_tool"),
           S("Mixed review", "win_cmd", "win_tool", "t_win")],
          ["Learn tools by task: <b>Event Viewer</b> for logs, <b>Device Manager</b> for drivers, <b>Disk Management</b> for partitions, <b>Task Manager</b> for processes.",
           "Commands: <b>sfc /scannow</b> repairs system files, <b>chkdsk</b> checks a disk, <b>gpupdate /force</b> applies policy, <b>robocopy</b> copies folders.",
           "Pro editions can join a domain and use Group Policy and BitLocker management; Home cannot."],
          [("Which tool shows why an app crashed yesterday?", ["Crashes are logged"], "Event Viewer")],
          ["Using format to fix errors; format erases the volume.", "Confusing gpupdate (apply policy) with gpresult (show policy)."],
          [("What is the difference between NTFS and share permissions?", "NTFS permissions apply locally and over the network; share permissions apply only over the network. The more restrictive one wins over the network."),
           ("When should Safe Mode be used?", "To troubleshoot problems caused by drivers or startup programs, because it loads only basic drivers.")]),
        U("linux-macos-and-installation", "Operating Systems", "Linux, macOS and Installation",
          "chmod 754 = rwxr-xr--", "Linux and macOS commands and features, file permissions, file systems and installing operating systems.",
          "Use Linux and macOS features and tools; install and upgrade operating systems; compare file systems",
          [S("Linux commands", "linux"), S("File permissions", "chmod"), S("macOS features", "mac"), S("Installation and file systems", "t_install", "fs"),
           S("Mixed review", "linux", "chmod", "mac", "t_install")],
          ["In Linux, <b>r = 4, w = 2, x = 1</b>; three digits set owner, group and others: chmod 754 = rwxr-xr--.",
           "<b>sudo</b> runs a command as root; <b>apt</b> or <b>dnf</b> install packages; <b>grep</b> searches text.",
           "FAT32 limits single files to 4 GB; exFAT does not; NTFS adds permissions and encryption."],
          [("What does chmod 640 give?", ["6 = rw-, 4 = r--, 0 = ---"], "rw-r-----")],
          ["Reading chmod digits as user, others, group; the order is owner, group, others.", "Formatting a flash drive FAT32 for an 8 GB video file."],
          [("What is the difference between a clean install and an in-place upgrade?", "A clean install erases the drive; an in-place upgrade keeps apps, settings and files."),
           ("Which Mac feature makes backups?", "Time Machine.")]),
        U("security-for-a-plus", "Security", "Security Threats and Protection",
          "Spot the attack, apply the fix", "Malware, social engineering, Windows security settings, wireless security and malware removal.",
          "Compare malware and social engineering; configure security settings and workstation and wireless security; remove malware",
          [S("Malware and attacks", "t_malware"), S("Recognize the attack", "attacks"), S("Security concepts", "security"),
           S("Removing malware", "t_swtrouble"), S("Mixed review", "t_malware", "attacks", "security")],
          ["Malware types: viruses need a host file, worms spread by themselves, Trojans pretend to be useful, ransomware encrypts files.",
           "Social engineering: phishing (email), vishing (voice), smishing (text), tailgating (following through a door).",
           "Malware removal: identify, quarantine, disable System Restore, remediate, schedule scans, enable System Restore, educate the user."],
          [("A free game opens a back door. What is it?", ["It hides inside useful-looking software"], "a Trojan")],
          ["Calling every malware a virus.", "Forgetting to disable System Restore before removing malware."],
          [("Which wireless security should be used?", "WPA3 where possible, otherwise WPA2 with AES; never WEP."),
           ("What is the best defense against phishing?", "User training, email filtering and multifactor authentication.")]),
        U("software-troubleshooting-and-operational-procedures", "Software Troubleshooting / Operational Procedures", "Software Troubleshooting and Operational Procedures",
          "Back up, change carefully, document", "Windows and app problems, malware symptoms, backups, change management, safety, privacy and professionalism.",
          "Troubleshoot Windows, applications and mobile software; apply documentation, change management, backup, safety and professionalism",
          [S("Software problems", "t_swtrouble"), S("Support procedures", "t_ops"), S("Backups", "backup", "ops"), S("Mixed practice", "t_swtrouble", "t_ops", "backup"),
           S("Mixed review", "ops", "t_ops", "t_swtrouble", "backup")],
          ["Incremental backups copy changes since the last backup; differential backups copy changes since the last full backup.",
           "Change management: request, risk analysis, approval by the change board, testing, implementation with a rollback plan, documentation.",
           "Safety: use an ESD strap, lift with the legs, and check the safety data sheet for chemicals."],
          [("A restore needs the full backup plus every backup since. Which type was used?", ["Each backup holds changes since the previous one"], "incremental")],
          ["Confusing incremental and differential backups.", "Making a change without a rollback plan."],
          [("What is the 3-2-1 rule?", "Keep three copies of data, on two kinds of media, with one copy off site."),
           ("What is PII?", "Personally identifiable information, such as a name with a Social Security number.")]),
    ],
    "network-plus": [
        U("networking-concepts", "Networking Concepts", "OSI Model, Ports and Protocols",
          "Seven layers, many ports", "The OSI model, network devices, ports and protocols, and transport protocols.",
          "Explain the OSI model, networking appliances, ports, protocols and traffic types",
          [S("The OSI model", "net_basics"), S("Ports", "ports"), S("Network devices", "t_netdev"), S("Protocols and services", "t_netsvc"),
           S("Mixed review", "ports", "net_basics", "t_netsvc")],
          ["OSI layers: 1 Physical, 2 Data Link, 3 Network, 4 Transport, 5 Session, 6 Presentation, 7 Application.",
           "Switches work at layer 2 with MAC addresses; routers at layer 3 with IP addresses.",
           "Know the well-known ports and which protocols use UDP (DNS queries, DHCP, TFTP, SNMP, NTP, syslog)."],
          [("At which layer do routers work?", ["Routers use IP addresses"], "layer 3, the Network layer")],
          ["Placing switches at layer 3; basic switches are layer 2.", "Mixing up SMTP (25) and SNMP (161)."],
          [("What are the PDUs at each layer?", "Bits (1), frames (2), packets (3) and segments (4)."),
           ("Which protocols are secure versions?", "SSH for Telnet, HTTPS for HTTP, SFTP for FTP, LDAPS for LDAP, SNMPv3 for older SNMP.")]),
        U("ip-addressing-and-subnetting", "Networking Concepts", "IP Addressing and Subnetting",
          "Hosts = 2^(32 − prefix) − 2", "Subnet masks and CIDR, network and broadcast addresses, private ranges and IPv6.",
          "Given a scenario, configure IPv4 and IPv6 addressing; calculate subnets",
          [S("Masks and prefixes", "subnet"), S("Network and broadcast addresses", "subnet"), S("Address types", "addresses"), S("IPv6", "addresses"),
           S("Mixed review", "subnet", "addresses")],
          ["A /26 has 32 − 26 = 6 host bits: 2⁶ = 64 addresses, 62 usable.",
           "The network address has all host bits 0; the broadcast address has all host bits 1.",
           "Private ranges: 10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16. IPv6 link-local starts fe80::."],
          [("What is the broadcast address of 192.168.1.70/26?", ["Block size 64: subnets 0, 64, 128", "70 is in 64–127"], "192.168.1.127")],
          ["Forgetting to subtract 2 for usable hosts.", "Using :: twice in one IPv6 address."],
          [("How do I find the block size?", "Subtract the last nonzero mask octet from 256: for 255.255.255.224 the block size is 32."),
           ("What is APIPA?", "A 169.254.x.x address a host gives itself when DHCP fails.")]),
        U("switching-routing-and-wireless", "Network Implementation", "Switching, Routing and Wireless",
          "VLANs separate, routers connect", "VLANs and trunks, spanning tree, routing protocols, Wi-Fi standards, security and planning.",
          "Configure switching (VLANs, 802.1Q, STP), routing and wireless devices",
          [S("Switching", "t_switching"), S("Routing and WAN", "t_switching"), S("Wireless", "net_basics", "t_switching"), S("Mixed practice", "t_switching"),
           S("Mixed review", "t_switching", "net_basics")],
          ["A <b>VLAN</b> splits a switch into separate networks; an <b>802.1Q trunk</b> carries several VLANs between switches.",
           "<b>STP</b> stops switching loops. <b>OSPF</b> routes inside an organization; <b>BGP</b> routes between organizations on the internet.",
           "2.4 GHz has three non-overlapping channels (1, 6, 11); 5 GHz has many."],
          [("Which protocol prevents switching loops?", ["Redundant links can cause broadcast storms"], "Spanning Tree Protocol")],
          ["Thinking VLANs need separate switches.", "Confusing access ports (one VLAN) with trunk ports (many)."],
          [("Why use VLANs?", "To separate traffic for security and performance without buying separate switches."),
           ("What is the difference between WPA3-Personal and WPA3-Enterprise?", "Personal uses a shared passphrase; Enterprise checks each user with 802.1X and a RADIUS server.")]),
        U("network-operations-and-troubleshooting", "Network Operations / Network Troubleshooting", "Network Operations and Troubleshooting",
          "Measure, compare with the baseline, fix", "Monitoring, performance terms, command-line tools, hardware tools and common network problems.",
          "Use network monitoring and tools; troubleshoot cabling, network services and performance problems",
          [S("Performance and monitoring", "t_nettools"), S("Commands", "net_cmds"), S("Network problems", "net_trouble"), S("Services", "t_netsvc"),
           S("Mixed review", "t_nettools", "net_trouble", "net_cmds")],
          ["Compare current data with a <b>baseline</b>. Latency is delay, jitter is variation in delay, packet loss is data that never arrives.",
           "Tools: ping and traceroute for reachability, nslookup and dig for DNS, a cable tester and TDR for copper, an OTDR for fiber.",
           "Copper Ethernet runs are limited to 100 meters."],
          [("Voice calls break up although bandwidth is fine. What should be checked?", ["Voice is sensitive to variation in delay"], "jitter")],
          ["Confusing bandwidth (capacity) with throughput (what is actually delivered).", "Using an OTDR on copper cable."],
          [("What does QoS do?", "It gives priority to traffic such as voice and video."),
           ("What is a broadcast storm?", "A flood of broadcasts, often caused by a switching loop.")]),
        U("network-security", "Network Security", "Network Security",
          "Defense in depth", "Firewalls and ACLs, DMZs, VPNs, network access control and common network attacks.",
          "Explain network security concepts, attacks and defenses",
          [S("Security devices and zones", "t_netsec"), S("Network attacks", "attacks"), S("Access and authentication", "t_iam"),
           S("Security facts", "security"), S("Mixed review", "t_netsec", "attacks", "t_iam")],
          ["Layer defenses: firewalls and ACLs at the edge, a DMZ for public servers, NAC and 802.1X for devices, VPNs for remote users.",
           "Switch attacks include MAC flooding, ARP poisoning and VLAN hopping; defenses include port security, DHCP snooping and ARP inspection."],
          [("Where should a public web server go?", ["Keep it apart from the internal network"], "in a DMZ (screened subnet)")],
          ["Thinking an IDS blocks traffic; an IPS blocks, an IDS alerts.", "Leaving default credentials on network devices."],
          [("What is implicit deny?", "A firewall blocks anything not explicitly allowed."),
           ("What is 802.1X?", "Port-based network access control: a device must authenticate, often through RADIUS, before it can use the port.")]),
    ],
    "security-plus": [
        U("general-security-concepts", "General Security Concepts", "Security Concepts, Controls and Cryptography",
          "Confidentiality, integrity, availability", "Security control categories and types, the CIA triad, zero trust, cryptography and PKI.",
          "Compare security controls; summarize security concepts; explain the importance of cryptographic solutions",
          [S("Controls and goals", "security"), S("Cryptography", "security"), S("Access and identity", "t_iam"), S("Data protection", "t_netsec"),
           S("Mixed review", "security", "t_iam")],
          ["Control categories: technical, managerial, operational, physical. Types: preventive, detective, corrective, deterrent, compensating, directive.",
           "Symmetric encryption (AES) uses one key; asymmetric (RSA, ECC) uses a public and a private key; hashing (SHA-256) gives integrity.",
           "Sign with your <b>private</b> key; encrypt for someone with their <b>public</b> key."],
          [("Which key verifies a digital signature?", ["Signed with the sender’s private key"], "the sender’s public key")],
          ["Calling hashing encryption; a hash cannot be reversed.", "Calling a camera a preventive control; it is detective."],
          [("What is zero trust?", "Never trust by default: verify every user, device and request."),
           ("What is non-repudiation?", "Proof that someone sent a message, usually from a digital signature.")]),
        U("threats-vulnerabilities-and-mitigations", "Threats, Vulnerabilities, and Mitigations", "Threats, Vulnerabilities and Mitigations",
          "Know the actor, the vector and the fix", "Threat actors, attack vectors, malware, application and network attacks, and mitigation techniques.",
          "Compare threat actors and motivations; explain threat vectors, vulnerabilities, indicators of malicious activity and mitigations",
          [S("Threat actors and vectors", "t_threats"), S("Malware", "t_malware"), S("Recognize the attack", "attacks"), S("Mitigations", "t_threats", "t_netsec"),
           S("Mixed review", "attacks", "t_threats", "t_malware")],
          ["Actors differ by resources and motive: nation-states (espionage), organized crime (money), hacktivists (a cause), insiders (access).",
           "Application attacks: SQL injection, XSS, CSRF, buffer overflow, directory traversal. Network attacks: DDoS, on-path, ARP and DNS poisoning.",
           "Mitigate with patching, segmentation, least privilege, hardening and allow lists."],
          [("' OR 1=1 -- in a login form is which attack?", ["It changes a database query"], "SQL injection")],
          ["Mixing up XSS (script runs in the victim’s browser) and CSRF (forged request from the victim’s browser).", "Thinking a zero-day has a patch."],
          [("What is an indicator of compromise?", "Evidence of a breach, such as unusual outbound traffic, new admin accounts or known malicious hashes."),
           ("What is password spraying?", "Trying a few common passwords against many accounts to avoid lockouts.")]),
        U("security-architecture-and-operations", "Security Architecture / Security Operations", "Security Architecture and Operations",
          "Detect, contain, recover, learn", "Secure network design, identity and access management, monitoring and incident response.",
          "Apply security principles to architecture; manage identity and access; explain incident response and digital forensics",
          [S("Secure architecture", "t_netsec"), S("Identity and access", "t_iam"), S("Incident response", "security"), S("Monitoring", "t_nettools", "t_netsec"),
           S("Mixed review", "t_netsec", "t_iam", "security")],
          ["Incident response: preparation, detection, analysis, containment, eradication, recovery, lessons learned.",
           "Collect evidence from most to least volatile: CPU cache, RAM, swap, disk, remote logs, backups. Keep a chain of custody.",
           "Identity: SSO with SAML or OpenID Connect; AAA with RADIUS or TACACS+; MFA with something you know, have and are."],
          [("What comes after containment?", ["Stop the spread first, then remove the cause"], "eradication")],
          ["Collecting the disk image before RAM; RAM is lost at power-off.", "Calling two passwords multifactor; both are something you know."],
          [("What is a SIEM?", "A system that collects and correlates logs from many sources and raises alerts."),
           ("What is the difference between SAML and OAuth?", "SAML exchanges sign-in information for SSO; OAuth grants an app limited access without sharing the password.")]),
        U("security-program-management", "Security Program Management and Oversight", "Risk Management and Governance",
          "ALE = SLE × ARO", "Risk analysis and responses, policies and procedures, third-party agreements, audits, compliance and data roles.",
          "Summarize governance, risk management, third-party risk, compliance, audits and assessments, and security awareness",
          [S("Risk calculations", "risk"), S("Governance terms", "t_govern"), S("Agreements and audits", "t_govern"), S("Compliance facts", "security"),
           S("Mixed review", "risk", "t_govern")],
          ["SLE = asset value × exposure factor; ALE = SLE × annualized rate of occurrence (ARO).",
           "Risk responses: accept, avoid, transfer (for example, insurance), mitigate.",
           "Policies say what, standards set specific rules, procedures give the steps, guidelines advise."],
          [("SLE is $20,000 and ARO is 0.5. What is the ALE?", ["$20,000 × 0.5"], "$10,000")],
          ["Multiplying asset value by ARO; use the SLE.", "Calling cyber insurance mitigation; it transfers the risk."],
          [("What is a business impact analysis?", "It finds critical functions and how losing them would affect the organization, which sets RTO and RPO."),
           ("What is the difference between an MOU and an SLA?", "An MOU states shared intent and is usually not binding; an SLA sets measurable service levels.")]),
    ],
}


def make(grade, u, sort, dry):
    R = random.Random(2500000 + 1000 * (GRADES.index(grade) + 1) + sort)
    seen = set()
    sets = []
    for si, (title, mks) in enumerate(u["sets"]):
        items, tries = [], 0
        allm = sorted({m for _, ms in u["sets"] for m in ms})
        while len(items) < 20 and tries < 40000:
            tries += 1
            mk = M[R.choice(mks if tries < 20000 else allm)]
            it = mk(R, min(0.99, si / 5 + R.random() / 5))
            if not it or not A.ok_item(it):
                continue
            k = A.key(it)
            if k in seen:
                continue
            seen.add(k)
            items.append(it)
        if len(items) < 20:
            raise SystemExit("not enough questions: %s / %s (%d)" % (u["slug"], title, len(items)))
        sets.append({"title": title, "items": items})
    exam, url = EXAM[grade]
    unit = {"slug": u["slug"], "title": "CompTIA %s: %s" % (exam.split(" (")[0], u["title"]),
            "seo_title": "CompTIA %s %s – Practice Questions with Answers" % (exam, u["title"]), "short_title": u["title"], "domain": u["dom"],
            "standard_code": "CompTIA %s · %s" % (exam, u["dom"]), "standard_url": url,
            "standard_text": u["std"] + " (summary of the CompTIA %s exam objectives)" % exam,
            "meta_desc": "Free CompTIA %s practice: %s 100 questions with answers and explanations." % (exam, u["ks"]),
            "key_big": u["kb"], "key_sub": u["ks"], "body_html": u["body"], "faq": u["faq"], "sets": sets, "pdf_url": "", "sort": sort, "updated": UPDATED}
    for t in (unit["title"], unit["key_big"], unit["key_sub"]):
        assert "<" not in t
    assert len(u["kb"]) <= 60 and len(u["ks"]) <= 150, (u["kb"], u["ks"])
    balance(unit["sets"], random.Random("pos:comptia" + u["slug"]))
    print(grade, u["slug"])
    if dry:
        if os.environ.get("ADDUMP"):
            json.dump(unit, open(os.path.join(os.environ["ADDUMP"], "ct-" + u["slug"] + ".json"), "w"), ensure_ascii=False, indent=0)
        return
    write_unit("us", "comptia", grade, unit)


if __name__ == "__main__":
    dry = "--dry" in sys.argv
    args = [a for a in sys.argv[1:] if a != "--dry"]
    gs = [args[0]] if args and args[0] in GRADES else GRADES
    want = args[1:] if args and args[0] in GRADES else args
    for g in gs:
        for i, u in enumerate(UNITS[g], 1):
            if not want or u["slug"] in want or str(i) in want:
                make(g, u, i, dry)
