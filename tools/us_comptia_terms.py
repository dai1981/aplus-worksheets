# -*- coding: utf-8 -*-
"""Term tables for the CompTIA practice: (term, what it is or does). Each row makes two questions:
term → meaning and meaning → term. Wrong answers come from the same tables."""
from us_ap_own import item

T = {}

T["hw"] = [
    ("CPU", "the chip that carries out program instructions"), ("chipset", "the motherboard chips that control data flow between the CPU, memory and devices"),
    ("CPU socket", "the motherboard connector that holds the processor"), ("thermal paste", "a compound that fills gaps between the CPU and its heat sink"),
    ("heat sink", "a metal block with fins that draws heat away from a chip"), ("BIOS/UEFI", "firmware that tests hardware and starts the boot process"),
    ("POST", "the power-on self-test that checks hardware at startup"), ("hyper-threading", "lets one CPU core work on two threads at once"),
    ("multicore processor", "a CPU with several processing units on one chip"), ("virtualization support (VT-x/AMD-V)", "a CPU feature that must be enabled to run virtual machines well"),
    ("DIMM", "a full-size memory module for desktop PCs"), ("SODIMM", "a small memory module for laptops"), ("ECC RAM", "memory that detects and corrects errors, used in servers"),
    ("dual-channel memory", "two matched modules accessed together for more bandwidth"), ("virtual memory", "disk space used when RAM is full"),
    ("PCIe x16 slot", "the expansion slot used by most graphics cards"), ("M.2 slot", "a small connector for SSDs and wireless cards"),
    ("ATX", "the standard full-size motherboard form factor"), ("Mini-ITX", "a small motherboard form factor for compact PCs"),
    ("modular power supply", "a PSU whose cables can be removed when not needed"), ("80 Plus rating", "a measure of power supply efficiency"),
    ("UPS", "a battery unit that keeps equipment running during a short power outage"), ("surge protector", "a power strip that blocks voltage spikes"),
    ("KVM switch", "lets one keyboard, monitor and mouse control several computers"), ("docking station", "connects a laptop to monitors and peripherals through one connection"),
    ("webcam", "a camera for video calls"), ("digitizer", "the layer that senses touch or a stylus on a screen"), ("refresh rate", "how many times per second a display redraws the image"),
    ("resolution", "the number of pixels across and down a screen"), ("GPU", "the processor that draws graphics and video"),
]
T["storage"] = [
    ("HDD", "a drive that stores data on spinning magnetic platters"), ("SSD", "a drive with no moving parts that stores data in flash memory"),
    ("NVMe", "a protocol that connects SSDs directly to PCIe for high speed"), ("SATA", "the common interface for 2.5-inch and 3.5-inch drives"),
    ("RPM", "how fast an HDD’s platters spin, such as 5,400 or 7,200"), ("RAID 0", "striping across drives with no fault tolerance"),
    ("RAID 1", "mirroring two drives so either can fail"), ("RAID 5", "striping with parity that survives one drive failure"),
    ("RAID 6", "striping with double parity that survives two drive failures"), ("RAID 10", "a stripe of mirrored pairs"),
    ("hot-swappable drive", "a drive that can be replaced while the system is running"), ("NAS", "a file storage device on the network"),
    ("SAN", "a dedicated high-speed network of shared block storage"), ("external enclosure", "a case that turns an internal drive into a USB drive"),
    ("flash drive", "a small removable USB storage device"), ("optical drive", "a drive that reads CDs, DVDs or Blu-ray discs"),
    ("MBR", "the older partition style limited to four primary partitions and 2 TB disks"), ("GPT", "the partition style used with UEFI that supports very large disks"),
    ("partition", "a section of a disk treated as a separate drive"), ("TRIM", "a command that helps an SSD manage deleted blocks"),
    ("SMART", "drive self-monitoring that warns of coming failure"), ("defragmentation", "rearranging an HDD’s files so they are stored together"),
]
T["printers"] = [
    ("laser printer", "a printer that fuses toner onto paper with heat"), ("inkjet printer", "a printer that sprays tiny drops of ink"),
    ("thermal printer", "a printer that heats special paper, used for receipts"), ("impact printer", "a printer that strikes a ribbon, used for carbon forms"),
    ("fuser", "the heated rollers that melt toner onto the paper"), ("imaging drum", "the part that holds the toner image before it is transferred"),
    ("transfer belt", "the part that carries toner from the drum to the paper in some color laser printers"), ("duplexing assembly", "the part that prints on both sides of the page"),
    ("print head", "the inkjet part with nozzles that place the ink"), ("toner", "the fine powder used by laser printers"),
    ("pickup roller", "the roller that pulls paper into the printer"), ("separation pad", "the pad that keeps several sheets from feeding at once"),
    ("print spooler", "the Windows service that queues print jobs"), ("printer driver", "software that translates documents into the printer’s language"),
    ("PCL", "a printer language from HP"), ("PostScript", "a printer language used for high-quality graphics"),
    ("calibration", "adjusting a printer so colors and alignment are correct"), ("maintenance kit", "a set of replacement rollers and fuser parts for a laser printer"),
    ("tractor feed", "sprockets that pull continuous paper with holes on the edges"), ("ADF", "the automatic document feeder of a scanner or copier"),
    ("multifunction device", "a printer that also scans, copies and faxes"), ("print server", "a device or computer that shares printers on a network"),
]
T["mobile"] = [
    ("Bluetooth pairing", "connecting two Bluetooth devices so they trust each other"), ("NFC", "very short-range wireless used for tap-to-pay"),
    ("hotspot", "a phone sharing its cellular data over Wi-Fi"), ("tethering", "sharing a phone’s internet connection with a computer"),
    ("MDM", "software that manages and secures company mobile devices"), ("BYOD", "a policy that lets employees use their own devices for work"),
    ("geotracking", "recording a device’s location"), ("airplane mode", "a setting that turns off all wireless radios"),
    ("smartwatch", "a wearable device that pairs with a phone"), ("digitizer pen", "a stylus used to write or draw on a touch screen"),
    ("5G", "the current generation of cellular networks, with high speed and low latency"), ("SIM card", "the chip that identifies a subscriber on a cellular network"),
    ("eSIM", "a SIM built into the device that can be set up by software"), ("IMEI", "the number that identifies a mobile device itself"),
    ("remote wipe", "erasing a lost device’s data from a distance"), ("screen lock", "a PIN, pattern or biometric that protects a phone"),
    ("lithium-ion battery", "the rechargeable battery used in most phones and laptops"), ("USB-C", "the reversible connector used by many phones and laptops"),
    ("Lightning connector", "Apple’s older connector for iPhones"), ("magnetic stripe reader", "a card reader that plugs into a phone or tablet"),
    ("GPS", "satellite positioning used for maps and location services"), ("accelerometer", "a sensor that detects movement and screen rotation"),
    ("Wi-Fi calling", "making phone calls over a Wi-Fi network"), ("cellular data", "internet access through the mobile carrier"),
    ("Bluetooth headset", "a wireless audio device paired with a phone"), ("wireless charging (Qi)", "charging a phone by placing it on a pad"),
    ("touch screen calibration", "adjusting a screen so touches register in the right place"), ("app store", "the official place to download mobile apps"),
    ("sideloading", "installing an app from outside the official store"), ("jailbreaking", "removing the built-in restrictions of an iPhone"),
    ("rooting", "gaining full administrator control of an Android device"), ("synchronization", "keeping contacts, mail and calendars the same on all devices"),
    ("Find My Device", "a feature that locates a lost phone"), ("port replicator", "a simple dock that copies a laptop’s ports"),
]
T["cloud"] = [
    ("IaaS", "a cloud service that provides virtual servers, storage and networks"), ("PaaS", "a cloud service that provides a platform to run code"),
    ("SaaS", "a cloud service that delivers ready-made applications"), ("public cloud", "cloud services shared by many customers from a provider"),
    ("private cloud", "cloud resources used by only one organization"), ("hybrid cloud", "a mix of private and public clouds"),
    ("community cloud", "a cloud shared by organizations with common needs"), ("rapid elasticity", "resources that grow and shrink with demand"),
    ("metered utilization", "paying only for the resources used"), ("high availability", "designing systems to stay running with little downtime"),
    ("Type 1 hypervisor", "a hypervisor that runs directly on the hardware"), ("Type 2 hypervisor", "a hypervisor that runs on top of an operating system"),
    ("virtual machine", "a software computer that runs its own operating system"), ("container", "a lightweight package of an app that shares the host’s kernel"),
    ("snapshot", "a saved state of a virtual machine that can be restored"), ("VDI", "virtual desktops run on servers and viewed by users over the network"),
    ("sandbox", "an isolated virtual environment for testing"), ("file synchronization", "keeping files the same across devices through the cloud"),
    ("shared resources", "hardware pooled among many cloud customers"), ("multitenancy", "several customers sharing the same cloud infrastructure"),
    ("DaaS", "a cloud service that provides complete virtual desktops"), ("cloud storage", "files kept on a provider’s servers"),
    ("virtual switch", "a software switch that connects virtual machines"), ("guest operating system", "the operating system inside a virtual machine"),
    ("host operating system", "the operating system that runs a Type 2 hypervisor"), ("resource pooling", "a provider serving many customers from shared hardware"),
    ("on-premises", "hardware kept and run in the organization’s own building"), ("emulator", "software that imitates other hardware, such as a phone"),
    ("virtual NIC", "a network adapter given to a virtual machine"), ("vCPU", "a share of a physical CPU given to a virtual machine"),
    ("cross-platform virtualization", "running a different operating system, such as Linux on a Mac"),
]
T["netdev"] = [
    ("router", "forwards packets between networks"), ("switch", "forwards frames inside a LAN by MAC address"), ("hub", "repeats every signal out of every port"),
    ("access point", "lets wireless devices join a wired network"), ("firewall", "allows or blocks traffic by rules"), ("modem", "connects a network to a provider’s line"),
    ("patch panel", "a panel where network cables end and are connected to switches"), ("PoE injector", "adds power to an Ethernet cable for one device"),
    ("cable tester", "checks that each wire in a cable is connected correctly"), ("toner probe", "traces a cable through walls by sending a tone"),
    ("crimper", "attaches RJ45 connectors to cable ends"), ("punchdown tool", "seats wires into a patch panel or keystone jack"),
    ("loopback plug", "sends a port’s signal back to itself for testing"), ("Wi-Fi analyzer", "shows nearby wireless networks, channels and signal strength"),
    ("network tap", "copies traffic from a link for monitoring"), ("ONT", "the box that ends a fiber-to-the-home connection"),
    ("DSL", "internet service over telephone lines"), ("cable internet", "internet service over coaxial TV cable"), ("fiber internet", "internet service over glass fiber"),
    ("satellite internet", "internet service that has high latency because of the distance to space"), ("WISP", "a provider that delivers internet by fixed wireless"),
    ("LAN", "a network in one building or campus"), ("WAN", "a network that spans large distances"), ("PAN", "a very small network around one person, such as Bluetooth"),
    ("MAN", "a network across a city"), ("SOHO", "a small office or home office network"),
]
T["netsvc"] = [
    ("DHCP", "assigns IP addresses and settings automatically"), ("DNS", "turns host names into IP addresses"), ("A record", "a DNS record that maps a name to an IPv4 address"),
    ("AAAA record", "a DNS record that maps a name to an IPv6 address"), ("CNAME record", "a DNS record that makes one name an alias of another"),
    ("MX record", "a DNS record that names a domain’s mail server"), ("PTR record", "a DNS record used for reverse lookups"),
    ("TXT record", "a DNS record that holds text, used for SPF and domain checks"), ("NS record", "a DNS record that names a zone’s authoritative servers"),
    ("SRV record", "a DNS record that locates a service such as SIP or LDAP"), ("SPF", "a DNS rule that lists which servers may send a domain’s email"),
    ("DKIM", "a signature in email headers that proves the message was not changed"), ("DMARC", "a policy that tells receivers what to do with mail failing SPF or DKIM"),
    ("DHCP scope", "the range of addresses a DHCP server can give out"), ("DHCP reservation", "always giving the same address to one MAC address"),
    ("lease time", "how long a DHCP address may be used before renewal"), ("default gateway", "the router a host sends traffic to for other networks"),
    ("NAT", "translates private addresses to a public address"), ("PAT", "lets many hosts share one public address by using different ports"),
    ("proxy server", "makes web requests on behalf of clients"), ("syslog", "a standard for sending log messages to a central server"),
    ("SNMP", "monitors and manages network devices"), ("NTP", "keeps device clocks synchronized"),
]
T["switching"] = [
    ("VLAN", "a logical network that separates switch ports into groups"), ("802.1Q", "the standard for tagging VLAN frames on a trunk"),
    ("trunk port", "a switch port that carries several VLANs"), ("access port", "a switch port that carries one VLAN"),
    ("Spanning Tree Protocol (STP)", "prevents switching loops by blocking redundant paths"), ("link aggregation (LACP)", "bundles several links into one faster link"),
    ("port mirroring", "copies a port’s traffic to another port for analysis"), ("MAC address table", "the switch’s list of which MAC address is on which port"),
    ("jumbo frame", "an Ethernet frame larger than the usual 1,500-byte payload"), ("PoE (802.3af)", "Power over Ethernet supplying up to 15.4 watts per port"),
    ("PoE+ (802.3at)", "Power over Ethernet supplying up to 30 watts per port"), ("static route", "a route an administrator enters by hand"),
    ("dynamic routing", "routers sharing routes automatically with a protocol"), ("OSPF", "a link-state routing protocol used inside an organization"),
    ("BGP", "the routing protocol that connects networks across the internet"), ("routing table", "the list a router uses to choose where to send packets"),
    ("administrative distance", "how trustworthy a route source is; lower is preferred"), ("subinterface", "a logical part of a router port used for one VLAN"),
    ("SSID", "the name of a wireless network"), ("band steering", "moving dual-band clients to the 5 GHz band"), ("roaming", "a device moving between access points without losing its connection"),
    ("channel width", "how much spectrum a Wi-Fi channel uses, such as 20 or 80 MHz"), ("MU-MIMO", "lets an access point send to several devices at once"),
    ("SD-WAN", "software-controlled WAN that chooses the best link for traffic"), ("MPLS", "a provider WAN service that forwards traffic by labels"),
    ("collision domain", "the part of a network where frames can collide; each switch port is its own"),
    ("broadcast domain", "the area a broadcast reaches; routers and VLANs separate them"), ("ARP", "finds the MAC address that matches an IP address"),
    ("first hop redundancy (VRRP/HSRP)", "lets a backup router take over the default gateway address"), ("default route", "the route used when no other route matches (0.0.0.0/0)"),
    ("route summarization", "combining several routes into one larger route"), ("WPA3-Personal", "Wi-Fi security that uses SAE with a shared passphrase"),
    ("WPA3-Enterprise", "Wi-Fi security that checks each user with 802.1X and a RADIUS server"), ("captive portal", "a web page users must accept before getting online"),
    ("site survey", "measuring signal strength to plan access point placement"), ("heat map", "a picture of wireless signal strength across a building"),
    ("wireless LAN controller", "centrally manages many access points"), ("mesh network", "access points that link to each other wirelessly"),
    ("omnidirectional antenna", "an antenna that sends in all directions"), ("directional antenna", "an antenna that focuses the signal in one direction"),
]
T["nettools"] = [
    ("baseline", "a record of normal network performance to compare against"), ("latency", "the delay before data arrives"), ("jitter", "variation in packet delay"),
    ("packet loss", "packets that never reach their destination"), ("throughput", "the amount of data actually delivered per second"),
    ("bandwidth", "the maximum data rate a link can carry"), ("QoS", "giving priority to important traffic such as voice"), ("NetFlow", "data about who talked to whom on the network"),
    ("protocol analyzer", "captures and decodes packets, such as Wireshark"), ("port scanner", "finds open ports on hosts, such as Nmap"),
    ("OTDR", "finds breaks and losses along a fiber cable"), ("TDR", "finds the location of a fault in a copper cable"), ("spectrum analyzer", "shows radio interference by frequency"),
    ("light meter", "measures the light power on a fiber link"), ("attenuation", "the loss of signal strength over distance"), ("crosstalk", "signal from one pair leaking into another"),
    ("EMI", "electrical noise from motors and other equipment that disrupts signals"), ("duplex mismatch", "one side using full duplex and the other half duplex"),
    ("broadcast storm", "a flood of broadcasts, often from a switching loop"), ("MTU", "the largest packet a link can carry without fragmenting"),
    ("uptime", "the time a system has been running without failure"), ("SLA", "an agreement that sets the service levels a provider must meet"),
    ("rogue DHCP server", "an unauthorized server handing out wrong addresses"), ("DHCP snooping", "a switch feature that blocks rogue DHCP servers"),
    ("port security", "limits which MAC addresses may use a switch port"), ("ARP inspection", "blocks forged ARP replies"),
    ("MAC flooding", "filling a switch’s table so it sends frames out every port"), ("VLAN hopping", "an attack that reaches a VLAN it should not"),
    ("deauthentication attack", "forcing wireless clients to disconnect"), ("DNS poisoning", "putting false records into a DNS cache"),
    ("screened subnet", "another name for a DMZ"), ("ACL", "a list of rules that permits or denies traffic"), ("implicit deny", "blocking anything not explicitly allowed"),
]
T["win"] = [
    ("BitLocker", "encrypts an entire Windows drive"), ("EFS", "encrypts individual files and folders on NTFS"), ("UAC", "asks for approval before changes that need administrator rights"),
    ("Windows Defender Firewall", "filters network traffic on a Windows PC"), ("Microsoft Defender Antivirus", "the antivirus built into Windows"),
    ("Windows Hello", "signs in with a face, fingerprint or PIN"), ("domain", "a group of computers managed centrally with Active Directory"),
    ("workgroup", "a small peer-to-peer group of computers with local accounts"), ("Group Policy", "settings an administrator pushes to many computers"),
    ("Remote Desktop", "lets a user control a Windows PC over the network"), ("Safe Mode", "starts Windows with only basic drivers and services"),
    ("System Restore", "returns system files and settings to an earlier restore point"), ("Windows Recovery Environment", "a set of repair tools that runs before Windows starts"),
    ("Reset this PC", "reinstalls Windows, with or without keeping personal files"), ("Windows Update", "downloads and installs security and feature updates"),
    ("NTFS permissions", "control access to files on the local disk"), ("share permissions", "control access to a folder over the network"),
    ("Home edition", "the Windows edition that cannot join a domain or use BitLocker management"), ("Pro edition", "the Windows edition that can join a domain and use Group Policy"),
    ("local account", "an account that exists only on one computer"), ("Microsoft account", "an online account that syncs settings across devices"),
    ("Administrator account", "an account with full control of the computer"), ("standard user", "an account that cannot make system-wide changes"),
    ("registry", "the database of Windows settings"), ("page file", "disk space Windows uses as extra memory"),
]
T["install"] = [
    ("clean install", "installing an operating system on an erased drive"), ("in-place upgrade", "upgrading the operating system while keeping apps and files"),
    ("image deployment", "copying a prepared system image to many computers"), ("PXE boot", "starting a computer from the network to install an operating system"),
    ("unattended installation", "an install that runs from an answer file without questions"), ("recovery partition", "a hidden partition used to restore the factory system"),
    ("dual boot", "installing two operating systems and choosing one at startup"), ("product key", "the code that activates a software license"),
    ("driver", "software that lets the operating system use a device"), ("32-bit vs 64-bit", "64-bit systems can use more than 4 GB of RAM"),
    ("NTFS", "the Windows file system with permissions, encryption and journaling"), ("FAT32", "a file system with a 4 GB limit for a single file"),
    ("exFAT", "a file system for flash drives without the 4 GB file limit"), ("ext4", "a common Linux file system"), ("APFS", "the file system of current macOS"),
    ("quick format", "erasing the file table without checking for bad sectors"), ("full format", "erasing the volume and checking for bad sectors"),
    ("end-of-life (EOL)", "when a vendor stops giving updates for a product"), ("compatibility check", "confirming hardware and apps work before an upgrade"),
    ("boot order", "the list of devices the firmware tries to start from"),
]
T["malware"] = [
    ("virus", "malware that attaches to files and spreads when they run"), ("worm", "malware that spreads across a network by itself"),
    ("Trojan", "malware disguised as useful software"), ("ransomware", "malware that encrypts files and demands payment"), ("spyware", "malware that secretly collects information"),
    ("keylogger", "malware that records keystrokes"), ("rootkit", "malware that hides in the operating system and conceals itself"), ("botnet", "a network of infected computers controlled by an attacker"),
    ("cryptominer", "malware that uses the victim’s computer to mine cryptocurrency"), ("boot sector virus", "malware that infects the start-up code of a disk"),
    ("adware", "software that shows unwanted ads"), ("fileless malware", "malware that runs in memory without saving files to disk"),
    ("phishing", "fake messages that trick people into giving information"), ("spear phishing", "phishing aimed at one specific person or group"),
    ("whaling", "phishing aimed at top executives"), ("vishing", "phishing by voice call"), ("smishing", "phishing by text message"),
    ("tailgating", "following an authorized person through a secure door"), ("shoulder surfing", "watching someone type a password or PIN"),
    ("impersonation", "pretending to be someone else to gain trust"), ("dumpster diving", "searching trash for useful information"),
    ("evil twin", "a fake access point that copies a real network’s name"), ("zero-day attack", "an attack on a flaw that has no patch yet"),
    ("brute-force attack", "trying every possible password"), ("dictionary attack", "trying words from a list as passwords"),
]
T["swtrouble"] = [
    ("BSOD", "a Windows stop error screen caused by a serious fault"), ("slow boot", "often caused by too many startup programs"),
    ("application crash", "a program closing unexpectedly"), ("service fails to start", "often fixed by checking its dependencies in Services"),
    ("pop-ups in the browser", "a sign of adware or a malicious extension"), ("browser redirect", "a sign of a hijacked browser or changed DNS settings"),
    ("certificate warning", "a sign of a wrong clock or an untrusted site"), ("missing system files", "fixed with System File Checker"),
    ("profile won’t load", "may be fixed by creating a new user profile"), ("high CPU usage", "checked in Task Manager to find the process"),
    ("low disk space", "may be fixed with Disk Cleanup"), ("app won’t install", "often needs administrator rights or compatible hardware"),
    ("time drift", "a clock that is wrong, which can break sign-in and certificates"), ("rogue antivirus", "fake security software that demands payment"),
    ("quarantine", "isolating an infected file or computer"), ("disable System Restore", "a malware-removal step so infected restore points are not used"),
    ("remediate", "remove the malware with up-to-date tools"), ("educate the end user", "the last malware-removal step, to prevent repeat infections"),
]
T["ops"] = [
    ("ticketing system", "software that records and tracks support requests"), ("asset tag", "a label that identifies a company device in inventory"),
    ("knowledge base", "a collection of articles about known problems and fixes"), ("change advisory board", "the group that approves or rejects changes"),
    ("rollback plan", "steps to undo a change that fails"), ("sandbox testing", "trying a change in an isolated environment first"),
    ("full backup", "a copy of all selected data"), ("incremental backup", "copies data changed since the last backup of any kind"),
    ("differential backup", "copies data changed since the last full backup"), ("grandfather-father-son", "a backup rotation of daily, weekly and monthly copies"),
    ("ESD strap", "grounds a technician to prevent static damage"), ("safety data sheet", "information on handling a chemical safely"),
    ("chain of custody", "a record of who handled evidence and when"), ("PII", "information that can identify a person"),
    ("PHI", "health information about a person"), ("EULA", "the license agreement a user accepts to use software"),
    ("open-source license", "a license that allows using, changing and sharing the code"), ("AUP", "a policy that says how company systems may be used"),
    ("NDA", "an agreement to keep information secret"), ("scripting", "automating tasks with files such as .ps1, .sh, .py or .bat"),
    ("remote access tool", "software such as RDP or SSH used to support a computer from afar"), ("professionalism", "being on time, polite and avoiding jargon with customers"),
]
T["threats"] = [
    ("nation-state actor", "a government-backed attacker with large resources"), ("hacktivist", "an attacker with a political or social cause"),
    ("insider threat", "a current or former employee who misuses access"), ("organized crime", "an attacker group mainly after money"),
    ("unskilled attacker", "an attacker who uses ready-made tools with little skill"), ("shadow IT", "systems or services used without IT approval"),
    ("attack surface", "all the points where an attacker could get in"), ("threat vector", "the path an attacker uses, such as email or USB drives"),
    ("supply chain attack", "an attack through a vendor or its products"), ("zero-day vulnerability", "a flaw unknown to the vendor with no patch"),
    ("misconfiguration", "a weakness caused by wrong settings"), ("default credentials", "factory passwords that were never changed"),
    ("privilege escalation", "gaining higher rights than one should have"), ("lateral movement", "moving from one compromised system to others"),
    ("indicator of compromise", "evidence that a system has been breached"), ("CVE", "an identifier for a publicly known vulnerability"),
    ("CVSS", "a score from 0 to 10 for a vulnerability’s severity"), ("patching", "installing updates that fix vulnerabilities"),
    ("hardening", "reducing the attack surface by removing unneeded services"), ("segmentation", "splitting a network into zones to limit spread"),
    ("allow list", "only approved applications may run"), ("deny list", "listed applications are blocked"), ("decommissioning", "safely retiring a system and its data"),
]
T["iam"] = [
    ("SSO", "signing in once to reach many systems"), ("federation", "trusting identities from another organization"), ("SAML", "an XML standard for exchanging sign-in data for web SSO"),
    ("OAuth", "a standard for granting an app limited access without sharing the password"), ("OpenID Connect", "an identity layer on top of OAuth"),
    ("LDAP", "a protocol for querying a directory of users"), ("RADIUS", "a protocol for central authentication of network access"),
    ("TACACS+", "a Cisco-designed protocol that separates authentication, authorization and accounting"), ("Kerberos", "a ticket-based sign-in protocol used by Active Directory"),
    ("MFA", "requiring two or more kinds of authentication factors"), ("TOTP", "a one-time code that changes every 30 seconds or so"),
    ("password manager", "software that stores and creates strong passwords"), ("passwordless authentication", "signing in with keys or biometrics instead of a password"),
    ("privileged access management", "controlling and monitoring administrator accounts"), ("just-in-time access", "giving rights only for the time they are needed"),
    ("account lockout", "disabling an account after too many failed sign-ins"), ("provisioning", "creating accounts and access for a new user"),
    ("deprovisioning", "removing access when a user leaves"), ("attestation", "regularly reviewing and confirming who has access"),
    ("802.1X", "port-based network access control that checks devices before they connect"), ("NAC", "checks a device’s health before letting it on the network"),
]
T["netsec"] = [
    ("DMZ", "a zone for public servers between the internet and the internal network"), ("WAF", "a firewall that protects web applications"),
    ("NGFW", "a firewall that also inspects applications and content"), ("UTM", "one device that combines firewall, antivirus and filtering"),
    ("IDS", "detects and alerts on attacks"), ("IPS", "detects and blocks attacks inline"), ("jump server", "a hardened host used to reach sensitive systems"),
    ("VPN", "an encrypted tunnel over an untrusted network"), ("IPsec", "a protocol suite that encrypts IP traffic"), ("TLS", "the protocol that secures HTTPS"),
    ("SASE", "cloud-delivered networking and security for remote users"), ("microsegmentation", "fine-grained isolation between workloads"),
    ("air gap", "keeping a system physically disconnected from other networks"), ("load balancer", "spreads requests across servers for availability"),
    ("honeypot", "a decoy system that attracts attackers"), ("SIEM", "collects and correlates logs and raises alerts"), ("EDR", "monitors endpoints and responds to threats"),
    ("XDR", "detection and response across endpoints, network and cloud"), ("DLP", "stops sensitive data from leaving the organization"),
    ("sinkhole", "redirects malicious traffic to a safe destination"), ("geofencing", "allowing or blocking access by physical location"),
    ("tokenization", "replacing sensitive data with a meaningless token"), ("data masking", "hiding parts of data, such as showing only the last four digits"),
    ("hashing", "turning data into a fixed-length value that cannot be reversed"), ("steganography", "hiding data inside another file such as an image"),
]
T["govern"] = [
    ("policy", "a high-level statement of what the organization requires"), ("standard", "a specific mandatory rule that supports a policy"),
    ("procedure", "step-by-step instructions for a task"), ("guideline", "recommended but optional advice"), ("risk register", "a list of risks with owners and responses"),
    ("risk acceptance", "deciding to live with a risk"), ("risk avoidance", "stopping the activity that causes the risk"), ("risk transference", "shifting the risk to someone else, such as an insurer"),
    ("risk mitigation", "reducing the risk with controls"), ("risk appetite", "how much risk the organization is willing to take"),
    ("business impact analysis", "identifies critical functions and the effect of losing them"), ("SLA", "an agreement on the level of service a vendor must provide"),
    ("MOU", "an informal agreement of intent between parties"), ("MSA", "a master agreement that sets terms for future work"), ("SOW", "a document describing the work to be done"),
    ("NDA", "an agreement to keep information confidential"), ("right-to-audit clause", "lets a customer audit a vendor"), ("internal audit", "a review by the organization’s own staff"),
    ("penetration test", "an authorized simulated attack to find weaknesses"), ("known environment test", "a penetration test with full information about the systems"),
    ("unknown environment test", "a penetration test with no prior information"), ("tabletop exercise", "a discussion-based practice of an incident response plan"),
    ("data owner", "the senior person responsible for a set of data"), ("data custodian", "the person who handles day-to-day protection of data"),
    ("data retention", "how long records must be kept"), ("hot site", "a backup site ready to take over almost at once"), ("cold site", "a backup site with space and power but no ready equipment"),
    ("warm site", "a backup site with some equipment ready"),
]


def term_maker(*keys):
    rows = [r for k in keys for r in T[k]]

    def mk(R, lv):
        t, d = R.choice(rows)
        others = [r for r in rows if r[0] != t]
        R.shuffle(others)
        if R.random() < 0.5:
            return item("Which term matches this description: %s?" % d, t, [o[0] for o in others], "%s: %s." % (t, d))
        return item("What best describes %s?" % t, d[0].upper() + d[1:], [o[1][0].upper() + o[1][1:] for o in others], "%s: %s." % (t, d))
    return mk


MAKERS = {"t_hw": term_maker("hw"), "t_storage": term_maker("storage"), "t_printers": term_maker("printers"), "t_mobile": term_maker("mobile"),
          "t_cloud": term_maker("cloud"), "t_netdev": term_maker("netdev"), "t_netsvc": term_maker("netsvc"), "t_switching": term_maker("switching"),
          "t_nettools": term_maker("nettools"), "t_win": term_maker("win"), "t_install": term_maker("install"), "t_malware": term_maker("malware"),
          "t_swtrouble": term_maker("swtrouble"), "t_ops": term_maker("ops"), "t_threats": term_maker("threats"), "t_iam": term_maker("iam"),
          "t_netsec": term_maker("netsec"), "t_govern": term_maker("govern")}
