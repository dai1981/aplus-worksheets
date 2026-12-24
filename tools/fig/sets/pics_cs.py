"""Pictures with parts and curves for the computing sets (spot, cv). 360 x 240, the same form as pics_sci.py. {code: text} may be shown inside the picture."""
import math
from pics_sci import P, E, R, T, HIT, K
PIC, CV, IC = {}, {}, {}
def M(x, y, t, z=14, c=K, a="start", w=700):
    t = t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return "<text x='%s' y='%s' font-size='%s' font-weight='%s' font-family='ui-monospace,Consolas,Menlo,monospace' fill='%s' text-anchor='%s' dominant-baseline='central' xml:space='preserve'>%s</text>" % (x, y, z, w, c, a, t)
G2, G3, BLU, SC = "#dfe4e2", "#aeb7b3", "#5b9bd5", "#cfe6f8"
HR = lambda x, y, w, h: "<rect x='%s' y='%s' width='%s' height='%s' fill='transparent'/>" % (x, y, w, h)
def keys(x, y, n, m, w=9, h=7): return "".join(R(x + i * (w + 2) + (j % 2) * 3, y + j * (h + 2), w, h, "#fff", 0.8, 1.5) for j in range(m) for i in range(n))
desk = R(0, 196, 360, 44, "#e2c79a", 0)
def monitor(x, y, w, h, scr=""): return R(x, y, w, h, "#3b4650", 2.4, 8) + R(x + 7, y + 7, w - 14, h - 14, SC, 1.4, 3) + scr + R(x + w / 2 - 9, y + h, 18, 14, "#3b4650", 0) + R(x + w / 2 - 34, y + h + 13, 68, 7, "#3b4650", 0, 3)
# ---- a desktop computer
PIC["pc"] = ("A desktop computer", desk, [
 ("mon", "monitor", "shows pictures and words", monitor(104, 26, 154, 108, P("M150,104l20,-26l16,18l12,-12l20,20z", "#8cc36f", 1.4) + E(224, 58, 9, 9, "#ffd23f", 1.2)), 181, 16),
 ("tow", "computer case", "holds the parts that do the work", R(18, 38, 62, 152, "#59656e", 2.4, 6) + R(28, 50, 42, 10, G2, 1.2, 2) + R(28, 66, 42, 10, G2, 1.2, 2) + E(49, 100, 8, 8, "#8cd49a", 1.6) + "".join(P("M30,%dH68" % y, "none", 1.6, "#2b3a33") for y in (140, 150, 160, 170)), 50, 28),
 ("key", "keyboard", "is used to type letters and numbers", P("M112,176H250L262,206H100Z", "#c4ccd0") + keys(118, 181, 11, 2, 9, 7), 181, 220),
 ("mou", "mouse", "moves the pointer on the screen", P("M292,176C292,160 284,150 270,152", "none", 2) + E(293, 192, 13, 18, "#eef2f4") + P("M293,175V190M281,190H305", "none", 1.6), 316, 216),
 ("spk", "speakers", "play sound", "".join(R(x, 92, 34, 62, "#4a555e", 2.4, 5) + E(x + 17, 108, 7, 7, G3, 1.6) + E(x + 17, 134, 12, 12, G3, 1.6) for x in (270, 312)), 308, 80)])
PIC["tablet"] = ("A tablet", "", [
 ("scr", "touch screen", "feels your finger and shows pictures", R(70, 24, 220, 190, "#3b4650", 2.6, 16) + R(84, 40, 192, 158, SC, 1.6, 4) + "".join(R(x, y, 34, 34, c, 1.6, 8) for x, y, c in ((100, 60, "#f7b5a6"), (163, 60, "#bfe6cb"), (226, 60, "#ffd89a"))), 180, 186),
 ("app", "app icons", "open an app when you tap them", "".join(R(x, 120, 34, 34, c, 1.8, 8) for x, c in ((100, "#d9b8ec"), (163, "#8fc3e8"), (226, "#ffe07a"))) + HR(98, 58, 164, 38), 180, 108),
 ("cam", "camera", "takes photos", E(180, 32, 5.5, 5.5, "#111", 1.6, "#9ab") + HIT(180, 32, 16, 9), 212, 14),
 ("spk", "speaker", "plays music and voices", "".join(E(160 + i * 10, 206, 2.4, 2.4, "#cdd6da", 0) for i in range(5)) + HIT(180, 206, 32, 8), 180, 226),
 ("pow", "power button", "turns the tablet on and off", R(289, 58, 9, 34, "#e58a6f", 1.8, 3) + HIT(296, 75, 14, 24), 326, 76),
 ("plu", "charging cable", "fills the battery", P("M70,170H40C24,170 26,206 8,210", "none", 5, "#8b98a0") + R(50, 162, 21, 16, "#fff", 2, 3), 34, 150)])
# ---- inside the case
PIC["inside"] = ("Inside a computer", "", [
 ("mbo", "motherboard", "connects all the parts with each other", R(12, 14, 226, 212, "#4f9a6d", 2.6, 6) + "".join(P(d, "none", 1.4, "#9fd6b2") for d in ("M30,190H150V214", "M40,30V70H60", "M150,150H220V196", "M130,60H196")), 60, 212),
 ("cpu", "CPU", "carries out the instructions", R(64, 60, 66, 66, "#d9dde0", 2.4, 4) + R(76, 72, 42, 42, "#b9c2c7", 1.8, 3) + "".join(P("M%s,56v4M%s,126v4M60,%sh4M130,%sh4" % (x, x, y, y), "none", 2) for x, y in zip(range(72, 128, 9), range(68, 124, 9))), 97, 93),
 ("ram", "RAM", "holds the programs and data in use, until the power is off", "".join(R(x, 34, 13, 116, "#8a6fb8", 2, 2) + "".join(R(x + 3, y, 7, 18, "#2b2b33", 0) for y in (42, 68, 94, 120)) for x in (156, 176, 196)), 183, 22),
 ("gpu", "graphics card", "works out the pictures for the screen", R(28, 164, 150, 34, "#3f4a57", 2.4, 4) + E(66, 181, 12, 12, G3, 1.6) + E(108, 181, 12, 12, G3, 1.6) + R(134, 172, 34, 18, "#e2a23b", 1.4, 2), 104, 153),
 ("ssd", "SSD", "keeps your files when the power is off", R(258, 132, 88, 56, "#6d7f8c", 2.4, 5) + R(268, 142, 68, 20, "#fff", 1.4, 2) + T(302, 152, "1 TB", 13), 302, 202),
 ("psu", "power supply", "turns wall power into the low voltage the parts need", R(258, 24, 88, 72, "#c4ccd0", 2.4, 4) + E(302, 60, 25, 25, "#59656e", 2) + "".join(P("M302,60L%.0f,%.0f" % (302 + 24 * math.cos(a), 60 + 24 * math.sin(a)), "none", 2, G3) for a in (0, 1.05, 2.1, 3.14, 4.19, 5.24)) + P("M258,80C246,80 250,44 239,44", "none", 5, "#c94b2f"), 302, 110)])
# ---- the network at home
def wave(x, y, r=1): return "".join(P("M%s,%sA%s,%s 0 0 1 %s,%s" % (x - q, y, q * 1.2, q * 1.2, x + q, y), "none", 2.6, BLU) for q in (7, 13))
PIC["homenet"] = ("A home network", P("M70,66C120,60 130,110 160,118", "none", 4, "#6b7a84") + P("M196,132H276", "none", 4, "#6b7a84"), [
 ("cloud", "the internet", "joins networks all over the world", P("M26,76C6,76 6,50 26,48C28,26 62,22 70,42C94,34 104,76 80,78Z", "#e9f3fb", 2.6, BLU), 56, 94),
 ("rou", "router", "sends data between your network and the internet", R(148, 116, 70, 28, "#4a555e", 2.4, 6) + P("M160,116V92M206,116V92", "none", 4) + "".join(E(164 + i * 12, 130, 3, 3, "#8cd49a", 0) for i in range(4)), 183, 158),
 ("wifi", "Wi-Fi signal", "carries data through the air", wave(183, 84) + wave(120, 160) + HIT(183, 78, 22, 14), 183, 52),
 ("pho", "phone", "joins the network without a cable", R(62, 156, 38, 66, "#3b4650", 2.4, 7) + R(67, 163, 28, 48, SC, 1.2, 2), 34, 190),
 ("cab", "network cable", "carries data at high speed without radio waves", P("M218,132H276", "none", 7, "#f0a020") + HIT(246, 132, 28, 12), 246, 112),
 ("pc", "desktop computer", "is connected with a cable here", monitor(272, 92, 76, 54), 310, 82),
 ("pri", "printer", "can be shared by every device in the network", R(228, 184, 74, 36, "#c4ccd0", 2.4, 5) + R(242, 168, 46, 18, "#fff", 1.8) + R(240, 204, 50, 18, "#fff", 1.8) + P("M218,184C208,176 210,160 212,146", "none", 3, "#6b7a84"), 326, 206)])
# ---- a window of a browser
PIC["browser"] = ("A web browser", R(8, 10, 344, 222, "#fff", 2.6, 8) + P("M8,40V18Q8,10 16,10H344Q352,10 352,18V40Z", "#d5dce0", 2.4), [
 ("tab", "tab", "keeps one open web page", P("M54,40V24Q54,17 61,17H146Q153,17 153,24V40Z", "#fff", 2) + T(104, 29, "Zoo", 14), 190, 28),
 ("back", "back button", "goes to the page you saw before", E(28, 58, 13, 13, "#eef2f4", 2) + P("M34,58H22M27,52L21,58L27,64", "none", 2.6), 28, 82),
 ("url", "address bar", "shows the address of the page", R(50, 46, 250, 25, "#f3f6f8", 2, 12) + M(76, 59, "https://www.zoo.org", 14), 190, 84),
 ("lock", "padlock", "shows that the connection is encrypted", R(57, 57, 11, 9, "#4f9a6d", 1.4, 2) + P("M59,57V53A3.500,3.500 0 0 1 66,53V57", "none", 1.8) + HIT(62, 58, 10, 12), 94, 98),
 ("link", "link", "takes you to another page when you click it", T(82, 128, "Our tigers", 17, "#1a5ca3") + P("M44,138H121", "none", 2, "#1a5ca3") + HR(38, 114, 90, 28), 82, 156),
 ("img", "image", "is a picture file placed on the page", R(206, 100, 126, 84, "#cfe8bf", 2, 3) + E(269, 146, 30, 24, "#f0a34b", 2) + E(250, 126, 7, 7, "#f0a34b", 2) + E(288, 126, 7, 7, "#f0a34b", 2) + P("M256,152Q269,164 282,152M258,142v2M280,142v2M269,122v10M258,124l4,8M280,124l-4,8", "none", 2.4), 269, 196),
 ("scr", "scroll bar", "moves a long page up and down", R(336, 78, 11, 148, "#e6eaec", 1, 5) + R(336, 84, 11, 46, "#8b98a0", 1, 5), 306, 220)])
def seg(x, y, t, c, w): return R(x, y, w, 44, c, 2.2, 6) + M(x + w / 2, y + 23, t, 17, K, "middle")
PIC["url"] = ("The parts of a web address", M(180, 50, "https://www.nasa.gov/mission/apollo.html", 14, "#1a3f63", "middle"), [
 ("pro", "protocol", "tells how the data is sent (here: encrypted)", seg(8, 96, "https://", "#ffd89a", 88), 52, 154),
 ("dom", "domain name", "names the website", seg(100, 96, "nasa.gov", "#bfe6cb", 92), 146, 154),
 ("pat", "path", "leads to one file on the server", seg(196, 96, "/mission/apollo.html", "#d9e8f7", 0) .replace("width='0'", "width='156'").replace("x='196.0' y='119'", "x='274' y='119'").replace("font-size='17'", "font-size='12'"), 274, 154)])
PIC["webpage"] = ("A web page and its tags", R(8, 8, 344, 224, "#fff", 2.6, 6), [
 ("h1", "&lt;h1&gt;", "marks the main heading", T(26, 34, "Penguins", 26, K, "start") + HR(18, 16, 150, 36), 200, 34),
 ("p", "&lt;p&gt;", "marks a paragraph of text", "".join(P("M26,%dH%d" % (y, w), "none", 5, "#a5aeb3") for y, w in ((66, 178), (80, 168), (94, 150))) + HR(18, 56, 170, 48), 206, 90),
 ("img", "&lt;img&gt;", "places a picture", R(232, 58, 104, 92, "#cfe6f8", 2, 3) + E(284, 108, 23, 34, "#2f3b44", 2) + E(284, 116, 14, 24, "#fff", 0) + P("M279,86h10l-5,8z", "#f0a020", 1.2) + E(277, 80, 2, 2, "#fff", 0) + E(291, 80, 2, 2, "#fff", 0), 284, 162),
 ("ul", "&lt;ul&gt;", "marks a list with bullet points", "".join(E(34, y, 4, 4, K, 0) + P("M46,%dH128" % y, "none", 5, "#a5aeb3") for y in (126, 144, 162)) + HR(18, 114, 120, 58), 160, 146),
 ("a", "&lt;a&gt;", "makes a link to another page", T(26, 204, "More about seabirds", 17, "#1a5ca3", "start") + P("M26,214H182", "none", 2, "#1a5ca3") + HR(18, 190, 172, 30), 212, 206)])
# ---- a phishing message
PIC["phish"] = ("A message that wants to trick you", R(10, 8, 340, 224, "#fff", 2.6, 8), [
 ("sen", "strange sender", "does not match the company it claims to be", R(18, 16, 324, 28, "#eef2f4", 1.6, 5) + M(26, 31, "From: MyBank <help@mybnk-333.biz>", 14), 310, 54),
 ("hey", "vague greeting", "shows that the sender does not know your name", T(28, 70, "Dear customer,", 17, K, "start") + HR(20, 58, 140, 24), 200, 72),
 ("urg", "false hurry", "tries to stop you from thinking", R(20, 88, 320, 32, "#fbe0da", 2, 5, "#c94b2f") + T(180, 105, "Act NOW or lose your account!", 17, "#a3341c"), 304, 82),
 ("lin", "link to a false site", "leads to a page that steals your password", T(28, 142, "Click here to log in", 17, "#1a5ca3", "start") + P("M28,152H176", "none", 2, "#1a5ca3") + HR(20, 128, 164, 28), 256, 144),
 ("ask", "request for secrets", "asks for something a real company never wants in a message", R(20, 162, 206, 26, "#fff1d9", 1.8, 5, "#d1800f") + T(28, 176, "Send us your password", 16, K, "start"), 276, 176),
 ("att", "attachment", "may install malware when you open it", R(20, 196, 150, 28, "#d9e8f7", 2, 5) + M(30, 211, "bill.pdf.exe", 14), 216, 212)])
# ---- a spreadsheet
def cell(x, y, w, h, f, t="", c=K, k=1.4): return R(x, y, w, h, f, k, 0, "#a9b4ba") + (T(x + w / 2, y + h / 2 + 1, t, 15, c) if t else "")
PIC["sheet"] = ("A spreadsheet", "".join(cell(50 + i * 74, 78 + j * 31, 74, 31, "#fff", t) for j, r in enumerate((("Item", "Price", "", ""), ("pens", "3", "", ""), ("glue", "2", "", ""), ("total", "", "", ""), ("", "", "", ""))) for i, t in enumerate(r)), [
 ("bar", "formula bar", "shows the formula in the cell you chose", R(50, 10, 296, 28, "#fff", 2, 4) + M(60, 25, "=B2+B3", 15, "#1d6b40"), 280, 25),
 ("col", "column letter", "names a group of cells that go down", "".join(cell(50 + i * 74, 50, 74, 28, "#cfe0ec", t) for i, t in enumerate("ABCD")), 235, 64),
 ("row", "row number", "names a group of cells that go across", "".join(cell(14, 78 + j * 31, 36, 31, "#dfe6ea", str(j + 1)) for j in range(5)), 32, 224),
 ("act", "active cell", "is the cell you are working in", R(124, 171, 74, 31, "#fff1d9", 3.4, 0, "#d1800f") + T(161, 187, "5", 15), 236, 187),
 ("lab", "label", "is text that explains the numbers", HR(50, 78, 74, 31) + R(52, 80, 70, 27, "none", 2, 3, "#8a5fae"), 87, 94)])
# ---- a programming environment
PIC["ide"] = ("A place to write programs", R(6, 6, 348, 228, "#fff", 2.6, 8), [
 ("run", "run button", "starts the program", R(14, 12, 60, 26, "#bfe6cb", 2, 6) + P("M28,18L40,25L28,32Z", "#2f8f5b", 1.4), 104, 25),
 ("num", "line numbers", "help you find a line quickly", R(14, 46, 30, 108, "#e6eaec", 1.4) + "".join(M(29, 60 + i * 20, str(i + 1), 14, "#59656e", "middle") for i in range(5)), 29, 166),
 ("ed", "editor", "is where you type the code", R(46, 46, 300, 108, "#f6f8fb", 1.4) + "".join(M(54, 60 + i * 20, t, 14, c) for i, (t, c) in enumerate((("name = input()", "#1f3b57"), ("if name == \"Ada\":", "#a5480b"), ("    print(\"Hello!\")", "#1f3b57"), ("else:", "#a5480b")))), 270, 60),
 ("err", "error mark", "shows where the computer cannot understand the code", M(54, 140, "    prnt(\"Bye\")", 14, "#1f3b57") + P("M88,150q4,-5 8,0t8,0t8,0t8,0", "none", 2, "#c94b2f") + HR(80, 131, 110, 22), 226, 142),
 ("out", "output window", "shows what the program prints", R(14, 178, 332, 48, "#263238", 1.6, 4) + M(24, 192, "Ada", 14, "#fff") + M(24, 212, "Hello!", 14, "#b9f6ca"), 280, 202)])
# ---- parts of a function (Python) and of a class (Java)
def codeb(x, y, t, c, w, z=15): return R(x, y - 12, w, 24, c, 1.6, 4) + M(x + 5, y + 1, t, z)
PIC["func"] = ("A function in Python", R(6, 8, 348, 224, "#f6f8fb", 2, 8) + M(20, 55, "def", 17, "#1a5ca3") + M(20, 175, "print(", 17, "#1f3b57") + M(226, 175, ")", 17, "#1f3b57"), [
 ("nam", "function name", "is what you write to use the function", codeb(60, 54, "area", "#ffd89a", 50, 17), 85, 28),
 ("par", "parameters", "receive the values from the call", codeb(114, 54, "(width, height):", "#bfe6cb", 170, 17), 200, 28),
 ("bod", "body", "does the work and is indented", codeb(56, 88, "result = width * height", "#d9e8f7", 244, 17), 330, 88),
 ("ret", "return statement", "sends the result back", codeb(56, 122, "return result", "#f7b5a6", 146, 17), 276, 122),
 ("cal", "function call", "makes the function run", codeb(84, 174, "area(", "#d9b8ec", 60, 17) + R(202, 162, 22, 24, "#d9b8ec", 1.6, 4) + M(207, 175, ")", 17), 116, 206),
 ("arg", "arguments", "are the values given in the call", codeb(146, 174, "6, 4", "#ffe07a", 54, 17), 186, 206)])
PIC["jclass"] = ("A class in Java", R(4, 4, 352, 232, "#f6f8fb", 2, 8) + M(10, 226, "}", 14), [
 ("hed", "class header", "names the class", codeb(8, 20, "public class Dog {", "#d9e8f7", 170, 14), 262, 20),
 ("ins", "instance variable", "stores data for each object", codeb(28, 48, "private int age;", "#bfe6cb", 156, 14), 262, 48),
 ("con", "constructor", "sets up a new object", R(28, 66, 230, 50, "#ffd89a", 1.6, 4) + "".join(M(33, 78 + i * 17, t, 14) for i, t in enumerate(("public Dog(int a) {", "  age = a; }"))), 304, 92),
 ("acc", "accessor method", "gives back a value and changes nothing", R(28, 122, 230, 44, "#f7b5a6", 1.6, 4) + "".join(M(33, 134 + i * 18, t, 14) for i, t in enumerate(("public int getAge() {", "  return age; }"))), 306, 144),
 ("mut", "mutator method", "changes the data of the object", R(28, 172, 230, 44, "#d9b8ec", 1.6, 4) + "".join(M(33, 184 + i * 18, t, 14) for i, t in enumerate(("public void birthday() {", "  age++; }"))), 306, 194)])
# ---- registers
def reg(x, y, n, f, w=84, h=36): return R(x, y, w, h, f, 2.2, 6) + T(x + w / 2, y + h / 2 + 1, n, 16)
PIC["cpureg"] = ("Inside the CPU", R(8, 8, 236, 224, "#eef2f6", 2.6, 10) + P("M244,70H282M244,120H282", "none", 4, "#6b7a84"), [
 ("ram", "main memory (RAM)", "holds the instructions and data that the CPU fetches", R(282, 30, 68, 176, "#d9ccec", 2.4, 6) + "".join(P("M282,%dH350" % y, "none", 1.4) for y in range(52, 200, 22)) + "".join(T(316, y, t, 13) for y, t in ((41, "0101"), (63, "1100"), (85, "0011"), (107, "1010"), (129, "0110"))), 316, 218),
 ("pc", "program counter (PC)", "holds the address of the next instruction", reg(20, 22, "PC", "#ffd89a", 64), 52, 70),
 ("mar", "memory address register (MAR)", "holds the address that is being read or written", reg(168, 52, "MAR", "#bfe6cb", 68), 202, 40),
 ("mdr", "memory data register (MDR)", "holds what has just come from memory", reg(168, 102, "MDR", "#d9e8f7", 68), 202, 150),
 ("cu", "control unit (CU)", "decodes the instruction and tells the other parts what to do", reg(20, 92, "CU", "#f7b5a6", 96, 42), 68, 146),
 ("alu", "arithmetic logic unit (ALU)", "calculates and compares", P("M22,168H60L70,180L80,168H118L100,216H40Z", "#ffe07a", 2.4) + T(70, 198, "ALU", 16), 70, 226),
 ("acc", "accumulator (ACC)", "keeps the result of the last calculation", reg(150, 176, "ACC", "#d9b8ec", 86, 38), 193, 222)])
# ---- the internet protocol stack
def lay(y, t, f): return R(70, y, 220, 44, f, 2.2, 6) + T(180, y + 23, t, 18)
PIC["layers"] = ("The four layers", P("M44,20V214M36,204L44,216L52,204", "none", 4, "#6b7a84") + T(24, 118, "send", 13) + P("M316,218V24M308,34L316,22L324,34", "none", 4, "#6b7a84") + T(340, 118, "get", 13), [
 ("app", "application layer", "works with the programs you use, such as a browser (HTTP) or mail (SMTP)", lay(14, "Application", "#ffd89a"), 180, 66),
 ("tra", "transport layer", "splits the message into packets and numbers them (TCP)", lay(68, "Transport", "#bfe6cb"), 180, 120),
 ("int", "internet layer", "adds the IP addresses and finds the route (IP)", lay(122, "Internet", "#d9e8f7"), 180, 174),
 ("lnk", "link layer", "moves the bits over the cable or by radio (Ethernet, Wi-Fi)", lay(176, "Link", "#d9b8ec"), 180, 230)])
# ---- a packet
PIC["packet"] = ("Inside a packet", P("M20,44H340", "none", 3, "#a5aeb3"), [
 ("src", "source address", "says who sent the packet", R(16, 70, 74, 84, "#ffd89a", 2.2, 6) + T(53, 102, "from", 14) + T(53, 122, "192.0.2.7", 13), 53, 168),
 ("dst", "destination address", "says where the packet must go", R(90, 70, 78, 84, "#bfe6cb", 2.2, 6) + T(129, 102, "to", 14) + T(129, 122, "203.0.113.5", 12), 129, 56),
 ("num", "packet number", "helps to put the message back in order", R(168, 70, 50, 84, "#d9e8f7", 2.2, 6) + T(193, 112, "2/5", 17), 193, 168),
 ("dat", "payload", "is the piece of the message itself", R(218, 70, 88, 84, "#fff", 2.2, 6) + M(262, 112, "see you", 15, K, "middle"), 262, 56),
 ("chk", "checksum", "shows whether the packet was damaged on the way", R(306, 70, 40, 84, "#f7b5a6", 2.2, 6) + T(326, 112, "9F", 16), 318, 168)])
# ---- a robot with sensors
PIC["sensors"] = ("A robot with sensors", R(0, 200, 360, 40, "#d9d4c6", 0), [
 ("cam", "camera", "is an input: it sees shapes and colors", R(140, 34, 80, 44, "#59656e", 2.4, 8) + E(180, 56, 15, 15, SC, 2.4) + E(180, 56, 6, 6, "#111", 0), 250, 50),
 ("lamp", "light", "is an output: it glows", P("M180,34V20", "none", 4) + E(180, 14, 9, 9, "#ffd23f", 2.2), 212, 12),
 ("proc", "processor", "decides what to do with the sensor data", R(122, 84, 116, 76, "#5b9bd5", 2.6, 10) + R(156, 100, 48, 42, "#2b3a33", 2, 4) + T(180, 121, "101", 14, "#8cd49a"), 100, 108),
 ("whe", "wheels with motors", "are outputs: they move the robot", "".join(E(x, 186, 24, 24, "#3b4650", 2.6) + E(x, 186, 9, 9, G3, 2) for x in (136, 224)), 64, 206),
 ("bum", "touch sensor", "is an input: it notices a bump", R(240, 116, 20, 44, "#f0a020", 2.4, 5) + P("M260,126q12,12 0,24", "none", 4), 304, 126),
 ("spk", "speaker", "is an output: it makes sounds", R(134, 134, 18, 18, "#e6eaec", 1.8, 3) + P("M138,143h10M143,138v10", "none", 1.8) + HIT(143, 143, 12, 12), 100, 148)])
PIC["devices"] = ("Computers all around", R(0, 190, 360, 50, "#e2c79a", 0), [
 ("lap", "laptop", "is a computer you can fold and carry", R(22, 116, 88, 58, "#3b4650", 2.4, 5) + R(29, 122, 74, 45, SC, 1.2) + P("M12,186L22,174H110L120,186Z", "#c4ccd0"), 66, 204),
 ("pho", "smartphone", "is a small computer for calls, photos and apps", R(142, 122, 36, 66, "#3b4650", 2.4, 7) + R(147, 129, 26, 49, "#bfe6cb", 1.2, 2), 160, 204),
 ("wat", "smart watch", "counts steps and tells the time", P("M212,150H236V188H212ZM212,130H236V112H212Z", "#8a6fb8", 2) + R(206, 128, 36, 34, "#2b3a33", 2.4, 8) + T(224, 146, "9:41", 13, "#8cd49a"), 224, 204),
 ("tra", "traffic light", "is switched by a computer you do not see", R(276, 24, 34, 88, "#3b4650", 2.4, 8) + E(293, 40, 10, 10, "#e5523a", 1.4) + E(293, 68, 10, 10, "#6b5a20", 1.4) + E(293, 96, 10, 10, "#2c5a3a", 1.4) + R(289, 112, 8, 78, "#6b7a84", 1.6), 332, 70),
 ("con", "game controller", "sends your button presses to a game", P("M120,60C104,56 88,66 84,88C84,102 96,100 102,88H140C146,100 158,102 158,88C154,66 138,56 120,60Z", "#e6eaec") + P("M100,72v10M95,77h10", "none", 2.6) + E(138, 74, 3, 3, "#e5523a", 1) + E(146, 80, 3, 3, BLU, 1), 120, 46)])
PIC["storage"] = ("Where data is kept", "", [
 ("ssd", "solid-state drive", "is fast and has no moving parts", R(20, 28, 96, 62, "#6d7f8c", 2.4, 5) + "".join(R(30 + i * 28, 40, 20, 38, "#2b2b33", 1.2, 2) for i in range(3)), 68, 104),
 ("hdd", "hard disk drive", "stores a lot on spinning magnetic disks", R(136, 18, 92, 84, "#c4ccd0", 2.4, 6) + E(178, 60, 32, 32, "#eef2f4", 2) + E(178, 60, 7, 7, G3, 2) + P("M218,92L186,64", "none", 5, "#59656e"), 182, 116),
 ("usb", "USB flash drive", "is small and easy to carry", R(250, 44, 64, 30, "#e58a6f", 2.4, 6) + R(314, 50, 24, 18, "#dfe4e2", 2) + R(320, 54, 5, 4, K, 0) + R(320, 61, 5, 4, K, 0), 294, 92),
 ("dvd", "DVD", "is read with a laser", E(68, 176, 40, 40, "#d9e8f7", 2.4) + E(68, 176, 11, 11, "#fff", 2) + P("M92,152A34,34 0 0 1 102,176", "none", 5, "#f7b5a6"), 68, 228),
 ("clo", "cloud storage", "keeps files on servers that you reach through the internet", P("M176,200C146,200 146,166 174,164C178,132 226,126 238,154C272,144 288,200 252,202Z", "#e9f3fb", 2.6, BLU) + P("M214,190V166M204,175L214,164L224,175", "none", 4, BLU), 216, 218)])
# ---- how the work grows
def cv(x, y, p, c, **o): return dict(x=x, y=y, p=p, c=c, **o)
CV["amdahl"] = cv("number of processors", "speedup", [[0, 6], [12, 44], [28, 70], [50, 82], [75, 87], [100, 89]], [["Move the ball to where <b>one more processor helps a lot</b>.", 0, 20, "The curve is steep here: the work that can be shared is split into fewer and fewer seconds."], ["Move the ball to where <b>more processors hardly help</b>.", 62, 100, "The curve is almost flat: the part that must be done one step after the other now takes nearly all the time."]], sm=1, h="Where is the curve steep? Where is it flat?")
CV["searchgrow"] = cv("items in the list", "checks (worst case)", [[0, 2], [100, 96]], [["Blue: linear search. Red: binary search. Move the ball to where linear search needs <b>about as few checks</b> as binary search.", 0, 14, "In very short lists the difference is tiny. The gap opens as the list gets longer."], ["Blue: linear search. Red: binary search. Move the ball to where binary search <b>saves the most checks</b>.", 80, 100, "The longer the list, the wider the gap: linear search grows with the list, binary search adds one check each time the list doubles."]], p2=[[0, 2], [6, 10], [20, 15], [50, 19], [100, 22]], h="Compare the height of the two lines above each other.")
CV["sortgrow"] = cv("items in the list", "steps", [[0, 2], [20, 5], [40, 16], [60, 36], [80, 63], [100, 97]], [["Blue: selection sort. Red: merge sort. Move the ball to where <b>merge sort is much faster</b>.", 78, 100, "Selection sort compares nearly every pair, so its steps grow with the square of the length."], ["Blue: selection sort. Red: merge sort. Move the ball to where <b>both take about the same time</b>.", 0, 24, "For short lists even a simple sort is quick."]], sm=1, p2=[[0, 2], [20, 6], [40, 11], [60, 17], [80, 23], [100, 30]], h="Compare the height of the two lines above each other.")
