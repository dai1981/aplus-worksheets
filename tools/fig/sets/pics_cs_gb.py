"""Pictures for computing in the UK: a BBC micro:bit, a floor robot, flowchart symbols, topologies, a school network, a class in
OCR pseudocode, and the shared pictures (pics_cs.py) with their own words."""
from pics_sci import P, E, R, T, HIT, K
from pics_cs import M, HR, SC, G2, G3, BLU, monitor, PIC as BASE
PIC = {}
W = {
 "pc": {"mon": ("monitor", "is where you see your work"), "tow": ("computer case", "has the working parts inside"), "key": ("keyboard", "has a key for every letter"), "mou": ("mouse", "moves the arrow and clicks"), "spk": ("speaker", "lets you hear music and voices")},
 "tablet": {"scr": ("touchscreen", "knows where your finger is"), "app": ("app icon", "opens one app"), "cam": ("camera", "takes a photo of what is in front of it"), "spk": ("speaker", "plays the sound"), "pow": ("on/off button", "wakes the tablet up"), "plu": ("charging cable", "brings electricity to the battery")},
 "devices": {"lap": ("laptop", "folds shut and goes in a bag"), "pho": ("smartphone", "makes calls and runs apps"), "wat": ("smartwatch", "counts your steps"), "tra": ("traffic light", "follows a program all day"), "con": ("games controller", "tells the game which button you press")},
 "sensors": {"cam": ("camera", "is an input: it sees what is ahead"), "lamp": ("lamp", "is an output: it lights up"), "proc": ("processor", "follows the program and decides"), "whe": ("motor and wheel", "is an output: it drives the robot"), "bum": ("bump sensor", "is an input: it feels a wall"), "spk": ("buzzer", "is an output: it beeps")},
 "storage": {"ssd": ("solid state drive (SSD)", "stores data in flash memory with no moving parts"), "hdd": ("hard disk drive (HDD)", "stores data magnetically on spinning platters"), "usb": ("USB memory stick", "is pocket-sized flash storage"), "dvd": ("DVD", "is an optical disc read by a laser"), "clo": ("cloud storage", "is on someone else’s servers, reached over the internet")},
 "inside": {"mbo": ("motherboard", "is the circuit board that everything plugs into"), "cpu": ("CPU", "fetches, decodes and executes instructions"), "ram": ("RAM", "is volatile: it holds what is running now"), "gpu": ("graphics card", "does the sums for the picture on the screen"), "ssd": ("solid state drive", "is non-volatile: it keeps files without power"), "psu": ("power supply", "changes mains electricity into a low voltage")},
 "homenet": {"cloud": ("the internet", "links networks in every country"), "rou": ("router", "passes data between your home and the internet"), "wifi": ("Wi-Fi", "sends data by radio waves"), "pho": ("phone", "is on the network without a wire"), "cab": ("Ethernet cable", "is a fast, reliable wired link"), "pc": ("desktop computer", "is plugged into the router here"), "pri": ("printer", "is shared by the whole household")},
 "browser": {"tab": ("tab", "holds one page, so several can be open"), "back": ("back button", "returns to the last page"), "url": ("address bar", "is where the web address goes"), "lock": ("padlock", "means the data is encrypted, not that the site is honest"), "link": ("hyperlink", "jumps to another page"), "img": ("image", "is loaded from its own file"), "scr": ("scroll bar", "slides a long page up and down")},
 "sheet": {"bar": ("formula bar", "shows what is really typed in the cell"), "col": ("column heading", "is a letter"), "row": ("row heading", "is a number"), "act": ("selected cell", "has a thick border around it"), "lab": ("label", "tells a reader what the numbers mean")},
 "ide": {"run": ("run button", "starts the program without leaving the editor"), "num": ("line number", "makes it easy to find an error"), "ed": ("code editor", "is where code is typed, often with colours and auto-complete"), "err": ("error diagnostics tool", "points to the line with a syntax error"), "out": ("run-time environment", "shows the program’s output")},
 "func": {"nam": ("identifier", "is the name used to call the function"), "par": ("parameter", "is a variable listed in the definition"), "bod": ("body", "is the indented code that runs on each call"), "ret": ("return statement", "hands one value back to the caller"), "cal": ("call", "makes the function run"), "arg": ("argument", "is an actual value passed in")},
 "cpureg": {"ram": ("main memory", "holds instructions and data side by side (von Neumann)"), "pc": ("program counter (PC)", "holds the address of the next instruction and goes up by 1"), "mar": ("memory address register (MAR)", "holds the address about to be used"), "mdr": ("memory data register (MDR)", "holds the data or instruction just fetched"), "cu": ("control unit (CU)", "decodes instructions and sends control signals"), "alu": ("arithmetic logic unit (ALU)", "does the calculations and logical comparisons"), "acc": ("accumulator (ACC)", "stores the results of the ALU")},
 "layers": {"app": ("application layer", "is where HTTP, FTP and the e-mail protocols work"), "tra": ("transport layer", "splits data into packets and checks that all arrive (TCP)"), "int": ("internet layer", "adds IP addresses and routes the packets (IP)"), "lnk": ("link layer", "sends the bits through the hardware (Ethernet, Wi-Fi)")},
 "packet": {"src": ("sender’s IP address", "is needed for the reply"), "dst": ("receiver’s IP address", "is read by every router"), "num": ("packet number", "puts the data back in order"), "dat": ("payload", "is the actual data being carried"), "chk": ("checksum", "reveals an error in transmission")},
 "webpage": {"h1": ("&lt;h1&gt;", "is the largest heading"), "p": ("&lt;p&gt;", "starts a paragraph"), "img": ("&lt;img&gt;", "shows an image and has no closing tag"), "ul": ("&lt;ul&gt;", "starts a bulleted list"), "a": ("&lt;a&gt;", "makes a hyperlink")},
 "phish": {"sen": ("odd sender address", "is not the bank’s real domain"), "hey": ("impersonal greeting", "is a clue: your bank knows your name"), "urg": ("pressure to hurry", "is meant to stop you checking"), "lin": ("suspicious link", "goes to a copy of the login page"), "ask": ("request for a password", "is something no bank or school will ever send"), "att": ("double file extension", "hides a program behind the name of a document")},
}
for k, w in W.items():
    t, b, p = BASE[k]; assert {x[0] for x in p} == set(w), k
    PIC[k + "_gb"] = (t, b, [(x[0],) + w[x[0]] + tuple(x[3:]) for x in p])
def seg(x, y, w, t, c, z=14): return R(x, y, w, 44, c, 2.2, 6) + M(x + w / 2, y + 23, t, z, K, "middle")
PIC["url_gb"] = ("The parts of a URL", M(180, 46, "https://www.example.org.uk/clubs/chess.html", 13, "#1a3f63", "middle"), [
 ("pro", "protocol", "says how the data travels (HTTPS is encrypted)", seg(6, 96, 76, "https://", "#ffd89a"), 44, 158),
 ("dom", "domain name", "is turned into an IP address by DNS", seg(86, 96, 134, "example.org.uk", "#bfe6cb"), 153, 158),
 ("pat", "path", "is the folder on the web server", seg(224, 96, 56, "clubs/", "#d9e8f7"), 252, 158),
 ("fil", "file name", "is the page itself", seg(284, 96, 72, "chess", "#e9def4"), 320, 158)])
led = [(1, 0), (3, 0), (0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (0, 2), (1, 2), (2, 2), (3, 2), (4, 2), (1, 3), (2, 3), (3, 3), (2, 4)]
PIC["microbit"] = ("A small programmable board (micro:bit)", R(60, 26, 240, 176, "#2b3a45", 2.6, 16) + R(60, 168, 240, 34, "#2b3a45", 0), [
 ("led", "LED display", "is an output: 25 lights show pictures and scrolling text", R(136, 64, 88, 88, "#1c272f", 1.4, 6) + "".join(R(144 + x * 16, 70 + y * 16, 7, 12, "#ff5a4d" if (x, y) in led else "#5b6a75", 0, 2) for x in range(5) for y in range(5)), 180, 52),
 ("a", "button A", "is an input you can press", E(98, 108, 20, 20, "#c4ccd0", 2) + E(98, 108, 11, 11, "#111", 1) + T(98, 78, "A", 15, "#fff"), 98, 140),
 ("b", "button B", "is a second input: press A and B together for a third", E(262, 108, 20, 20, "#c4ccd0", 2) + E(262, 108, 11, 11, "#111", 1) + T(262, 78, "B", 15, "#fff"), 262, 140),
 ("usb", "USB socket", "brings your program from the computer", R(162, 18, 36, 20, "#c4ccd0", 2, 3) + R(168, 24, 24, 8, "#59656e", 0, 2) + HIT(180, 28, 22, 14), 226, 14),
 ("pin", "edge pin", "connects a motor, a light or another part", R(66, 170, 228, 32, "#e2b13b", 1.6, 2) + "".join(E(x, 185, 9, 9, "#fff", 1.8) for x in (84, 132, 180, 228, 276)) + "".join(P("M%d,172V200" % x, "none", 1.4, "#a57c1a") for x in (108, 156, 204, 252)), 180, 220),
 ("bat", "battery connector", "powers the board away from the computer", R(268, 30, 24, 18, "#f1f4f5", 1.8, 2) + HIT(280, 39, 18, 14) + P("M280,30C286,8 310,10 330,14", "none", 3, "#c94b2f"), 334, 32)])
def btn(x, y, c, s): return R(x - 20, y - 20, 40, 40, c, 2.2, 9) + s
PIC["floorbot"] = ("A floor robot", E(180, 126, 150, 104, "#ffd23f", 2.8) + E(40, 126, 12, 26, "#4a555e", 2) + E(320, 126, 12, 26, "#4a555e", 2), [
 ("fwd", "forward", "moves the robot one square ahead", btn(180, 62, "#ff9f3a", P("M180,74V50M170,60L180,50L190,60", "none", 3.4)), 180, 34),
 ("back", "backward", "moves the robot one square back", btn(180, 190, "#ff9f3a", P("M180,178V202M170,192L180,202L190,192", "none", 3.4)), 230, 200),
 ("left", "turn left", "turns the robot on the spot", btn(112, 126, "#ff9f3a", P("M122,136V126A9,9 0 0 0 104,126V130M97,124L104,132L111,124", "none", 3.2)), 74, 126),
 ("right", "turn right", "turns the robot on the spot", btn(248, 126, "#ff9f3a", P("M238,136V126A9,9 0 0 1 256,126V130M249,124L256,132L263,124", "none", 3.2)), 290, 126),
 ("go", "GO", "starts the program", E(180, 126, 26, 26, "#4fae6d", 2.4) + T(180, 127, "GO", 19, "#fff"), 180, 164),
 ("clr", "clear", "makes the robot forget the old program", btn(112, 72, "#5b9bd5", P("M102,62L122,82M122,62L102,82", "none", 3.6, "#fff")), 72, 62)])
ar = lambda y: P("M180,%dV%dM174,%dL180,%dL186,%d" % (y, y + 14, y + 8, y + 14, y + 8), "none", 2.2)
PIC["flow"] = ("The symbols of a flowchart", ar(42) + ar(92) + ar(142) + P("M126,184H60V52M54,60L60,52L66,60", "none", 2.2) + T(104, 174, "No", 13), [
 ("ter", "terminator", "shows where the algorithm starts and stops", R(134, 10, 92, 32, "#bfe6cb", 2.4, 16) + T(180, 27, "Start", 16), 262, 26),
 ("io", "input or output", "takes data in or shows a result", P("M128,58H246L232,92H114Z", "#ffd89a") + T(180, 76, "INPUT age", 16), 300, 76),
 ("pro", "process", "does something, such as a calculation", R(116, 108, 128, 34, "#d9e8f7") + T(180, 126, "years = 18 − age", 14), 300, 126),
 ("dec", "decision", "asks a question with two ways out", P("M180,158L234,184L180,210L126,184Z", "#f7b5a6") + T(180, 185, "years &gt; 0?", 14), 262, 198),
 ("sub", "flow line", "shows which step comes next", P("M234,184H282", "none", 2.6) + P("M274,178L282,184L274,190", "none", 2.6) + T(256, 174, "Yes", 13) + HIT(260, 184, 26, 12), 316, 184)])
def dev(x, y): return R(x - 15, y - 12, 30, 21, "#3b4650", 1.8, 3) + R(x - 11, y - 8, 22, 13, SC, 0) + R(x - 9, y + 11, 18, 4, "#3b4650", 0, 1)
import math
star = [(92 + 66 * math.cos(a), 112 + 66 * math.sin(a)) for a in [math.pi * 2 * i / 6 - math.pi / 2 for i in range(6)]]
mesh = [(268 + 62 * math.cos(a), 112 + 62 * math.sin(a)) for a in [math.pi * 2 * i / 5 - math.pi / 2 for i in range(5)]]
PIC["topo"] = ("Two network topologies", P("M180,20V214", "none", 1.6, "#c4ccd0"), [
 ("star", "star topology", "joins every device to one central switch", "".join(P("M92,112L%.0f,%.0f" % q, "none", 2.6, "#6b7a84") for q in star) + "".join(dev(*q) for q in star), 92, 218),
 ("sw", "switch", "sends each frame only to the right device; if it fails, the star fails", R(68, 100, 48, 24, "#4f9a6d", 2.4, 4) + "".join(R(73 + i * 10, 108, 7, 7, "#fff", 0.8, 1) for i in range(4)), 92, 90),
 ("mesh", "mesh topology", "links the devices to each other, so there are many routes", "".join(P("M%.0f,%.0fL%.0f,%.0f" % (mesh[i] + mesh[j]), "none", 2.6, "#5b9bd5") for i in range(5) for j in range(i)) + "".join(dev(*q) for q in mesh), 268, 218)])
PIC["schoolnet"] = ("A school network", P("M84,64H132M196,64H236M164,82V124M164,150V176M164,138H92M190,138H262", "none", 4, "#6b7a84"), [
 ("wan", "internet connection (WAN)", "leads out of the school site", P("M20,80C6,80 6,56 22,54C26,36 54,34 60,50C80,44 88,78 68,82Z", "#e9f3fb", 2.4, BLU), 46, 100),
 ("rou", "router", "joins the school LAN to the internet and forwards packets", R(130, 50, 68, 30, "#4a555e", 2.4, 5) + "".join(E(144 + i * 13, 65, 3, 3, "#8cd49a", 0) for i in range(4)) + P("M142,50V34M186,50V34", "none", 3), 164, 24),
 ("srv", "server", "stores everyone’s files and checks log-ins", "".join(R(236, 24 + i * 24, 62, 22, "#8b98a0", 2, 3) + E(286, 35 + i * 24, 3.5, 3.5, "#8cd49a", 1) for i in range(3)), 326, 58),
 ("sw", "switch", "connects the devices of the LAN by cable", R(136, 124, 56, 26, "#4f9a6d", 2.4, 4) + "".join(R(142 + i * 12, 133, 8, 8, "#fff", 0.8, 1) for i in range(4)), 220, 122),
 ("wap", "wireless access point", "lets laptops and tablets join by Wi-Fi", E(72, 138, 22, 14, "#eef2f4", 2.4) + "".join(P("M%s,%sA%s,%s 0 0 1 %s,%s" % (72 - q, 118 - q / 3, q * 1.2, q * 1.2, 72 + q, 118 - q / 3), "none", 2.6, BLU) for q in (9, 17)) + HIT(72, 116, 24, 12), 72, 164),
 ("nic", "network card (NIC)", "gives a computer its MAC address and its socket", R(144, 176, 40, 30, "#6d9f5a", 2.2, 3) + R(156, 184, 16, 12, "#d9dde0", 1.4, 1), 164, 218),
 ("pc", "client computer", "asks the server for files and services", monitor(262, 112, 78, 58), 302, 206)])
PIC["oop"] = ("A class in OCR pseudocode", R(4, 4, 352, 232, "#f6f8fb", 2, 8) + M(12, 218, "endclass", 14), [
 ("cls", "class", "is the template for every Pet object", R(8, 12, 344, 24, "#ffd89a", 1.6, 4) + M(12, 25, "class Dog inherits Pet", 14), 300, 25),
 ("att", "attribute", "is a variable of the object; private hides it (encapsulation)", R(24, 44, 328, 24, "#bfe6cb", 1.6, 4) + M(30, 57, "private name", 14), 236, 57),
 ("con", "constructor", "runs when an object is made with new", R(24, 76, 328, 62, "#d9e8f7", 1.6, 4) + M(30, 90, "public procedure new(n)", 14) + M(44, 108, "name = n", 14) + M(30, 126, "endprocedure", 14), 290, 108),
 ("met", "method", "is a subprogram of the class; this one gets the name", R(24, 146, 328, 62, "#e9def4", 1.6, 4) + M(30, 160, "public function getName()", 14) + M(44, 178, "return name", 14) + M(30, 196, "endfunction", 14), 290, 178)])
