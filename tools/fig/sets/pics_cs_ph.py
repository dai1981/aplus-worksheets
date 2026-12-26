"""Pictures for Computer Programming (Java) and Computer Systems Servicing in the Philippines (DepEd Strengthened SHS, TechPro electives): the tools of a CSS learner, a motherboard,
an RJ45 plug (T568A), the back of a system unit, a computer laboratory, how a client gets its address, a job order form, a Java class for a tindahan, references, an array and an ArrayList, an array of rows, a call stack, a text file."""
from pics_sci import P, E, R, T, HIT, K
from pics_cs import M, SC, BLU, PIC as BASE
import pics_cs_gb
GB, PIC = pics_cs_gb.PIC, {}
def again(src, name, words, sub=(), title=None):
    t, b, p = src[name]; assert {x[0] for x in p} == set(words), (name, {x[0] for x in p} ^ set(words))
    def f(s):
        for a, c in sub: s = s.replace(a, c)
        return s
    PIC[name + "_ph"] = (title or t, f(b), [(x[0],) + words[x[0]] + (f(x[3]),) + tuple(x[4:]) for x in p])
again(BASE, "storage", {"ssd": ("SSD", "makes an old laptop start much faster and survives a drop"), "hdd": ("hard disk drive", "stores data on spinning platters; clicking sounds are a warning"), "usb": ("flash drive", "can be made bootable with an ISO image"), "dvd": ("DVD", "is read by a laser and scratches easily"), "clo": ("cloud storage", "is safe from a flood in the shop, but useless without a signal")})
again(BASE, "cpureg", {"ram": ("RAM", "holds the instructions and data of the running programs"), "pc": ("program counter (PC)", "holds the address of the next instruction"), "mar": ("memory address register (MAR)", "tells RAM which address is meant"), "mdr": ("memory data register (MDR)", "receives what RAM sends"), "cu": ("control unit (CU)", "decodes the instruction and gives the signals"), "alu": ("arithmetic logic unit (ALU)", "adds, subtracts and compares"), "acc": ("accumulator (ACC)", "keeps the latest result ready for the next step")})
again(BASE, "layers", {"app": ("application layer", "is where HTTP, FTP and SMTP live"), "tra": ("transport layer", "cuts the data into numbered packets and checks them: TCP"), "int": ("internet layer", "adds the IP addresses of sender and receiver"), "lnk": ("link layer", "puts the bits on the cable or into the air: Ethernet, Wi-Fi")})
again(BASE, "phish", {"sen": ("sender’s address", "only looks like the address of the company"), "hey": ("“Dear customer”", "shows that they do not know your name"), "urg": ("threat with a deadline", "wants you to act before you think"), "lin": ("link", "opens a copy of the real page"), "ask": ("request for a password", "is something no bank or e-wallet does; the same is true for an OTP"), "att": ("attachment", "may install malware")})
again(GB, "topo", {"star": ("star", "needs one cable for each computer; one broken cable stops only that computer"), "sw": ("switch", "is the single point where a star can fail completely"), "mesh": ("mesh", "gives the data several ways, but needs many links")})
again(GB, "flow", {"ter": ("oval", "is the start or the end"), "io": ("parallelogram", "means input or output, in Java a Scanner or println"), "pro": ("rectangle", "is a statement such as an assignment"), "dec": ("diamond", "becomes an if or a loop condition"), "sub": ("arrow", "shows what comes next")},
      [("INPUT age", "INPUT age"), ("years = 18 − age", "left = 60 − age"), ("years &gt; 0?", "left &gt; 0?")], "A flowchart: how long until the senior discount?")
def lab(x, y, w, h, t, c="#fff", z=13): return R(x, y, w, h, c, 1.8, 4) + "".join(T(x + w / 2, y + h / 2 + 1 + (i - (len(t.split("|")) - 1) / 2) * 15, l, z) for i, l in enumerate(t.split("|")))
def ml(x, y, w, h, ls, c): return R(x, y, w, h, c, 1.6, 4) + "".join(M(x + 6, y + 13 + i * 17, t, 13) for i, t in enumerate(ls))
# ---- the tools
PIC["tools_ph"] = ("The tool board of the CSS lab", R(6, 6, 348, 228, "#efe6d6", 2.4, 8), [
 ("scr", "Phillips screwdriver", "opens the case and fastens the motherboard", R(30, 24, 18, 52, "#d0593a", 2.2, 6) + R(36, 76, 6, 44, "#b9c4ca", 1.8) + P("M34,120H44L39,128Z", "#b9c4ca", 1.6), 39, 144),
 ("mul", "multimeter", "measures voltage, for example 12 V of a power supply", R(78, 24, 62, 92, "#ffd23f", 2.4, 7) + R(86, 32, 46, 22, "#cfe5cf", 1.8, 2) + M(109, 44, "12.1", 13, K, "middle") + E(109, 76, 14, 14, "#33424f", 1.8) + P("M109,76L117,66", "none", 2.4, "#fff") + E(96, 104, 4, 4, "#d0593a", 1.4) + E(122, 104, 4, 4, "#33424f", 1.4), 109, 130),
 ("esd", "anti-static wrist strap", "leads the charge of your body to the ground", E(196, 58, 27, 19, "none", 7, "#4f7ea8") + P("M222,64C246,70 236,96 254,102", "none", 3, "#4f7ea8") + R(248, 98, 18, 12, "#b9c4ca", 2, 2), 200, 96),
 ("cri", "crimping tool", "presses the RJ45 plug onto the cable", P("M290,26L304,68L298,122M334,26L318,68L326,122", "none", 8, "#33424f") + P("M294,60H328V80H294Z", "#b9c4ca", 2.2) + P("M298,96V124M326,96V124", "none", 10, "#2f8f5b"), 312, 144),
 ("tes", "LAN cable tester", "lights up one lamp for each of the 8 wires", R(30, 164, 84, 48, "#fff", 2.4, 5) + "".join(E(40 + i * 9, 178, 3.2, 3.2, "#5cb85c" if i != 5 else "#c9c2b4", 1.2) for i in range(8)) + R(58, 194, 28, 14, "#33424f", 1.6, 2), 140, 190),
 ("air", "blower", "drives the dust out of fans and vents", R(178, 172, 66, 34, "#bfe6cb", 2.4, 12) + P("M244,180L266,184V194L244,198Z", "#b9c4ca", 2) + P("M274,184h16M274,190h22M274,196h16", "none", 2.4, BLU), 210, 220),
 ("pas", "thermal paste", "carries the heat from the CPU to the heat sink", P("M318,170H338V198H318Z", "#d9e8f7", 2.2) + P("M322,198H334V212H322Z", "#b9c4ca", 2) + R(325, 156, 6, 14, "#33424f", 1.6), 322, 224)])
# ---- a motherboard
PIC["board_ph"] = ("The places on a motherboard", R(34, 8, 292, 226, "#cfe3b4", 2.6, 6), [
 ("cpu", "CPU socket", "takes the processor, which fits in one position only", R(96, 34, 66, 62, "#fff", 2.4, 4) + R(108, 46, 42, 38, "#b9c4ca", 1.6) + P("M108,84L118,84L108,74Z", "#d0593a", 1, "#d0593a"), 129, 110),
 ("ram", "RAM slots (DIMM)", "take the memory modules; push until both clips close", "".join(R(182 + i * 16, 28, 10, 92, c, 1.8, 2) for i, c in enumerate(("#4f7ea8", "#33424f", "#4f7ea8", "#33424f"))), 210, 134),
 ("atx", "24-pin ATX connector", "brings the power from the PSU to the board", R(268, 30, 18, 78, "#fff", 2, 2) + "".join(R(271 + j * 7, 34 + i * 12, 4, 7, "#33424f", 0) for i in range(6) for j in range(2)), 278, 122),
 ("pci", "PCI Express slot", "takes a graphics card or another expansion card", R(52, 152, 130, 11, "#33424f", 1.8, 2) + R(52, 178, 52, 11, "#33424f", 1.8, 2), 116, 206),
 ("bat", "CMOS battery (CR2032)", "keeps the clock and the BIOS settings when the plug is out", E(216, 184, 17, 17, "#e6e3dc", 2.4) + T(216, 185, "+", 16), 216, 214),
 ("sat", "SATA ports", "connect the hard disk and the SSD by thin cables", "".join(R(258, 150 + i * 17, 34, 12, "#d0593a", 1.8, 2) for i in range(3)), 276, 212),
 ("ioo", "rear I/O ports", "look out of the back of the case: USB, audio, network, video", "".join(R(38, 28 + i * 22, 24, 17, c, 1.8, 2) for i, c in enumerate(("#4f7ea8", "#d9e8f7", "#ffe7bd", "#bfe6cb"))), 74, 126)])
# ---- an RJ45 plug, T568A
W = [("#3f9b58", 1), ("#3f9b58", 0), ("#f08a24", 1), ("#2f6db5", 0), ("#2f6db5", 1), ("#f08a24", 0), ("#8a5a34", 1), ("#8a5a34", 0)]
def wire(i): c, w = W[i]; x = 62 + i * 30; return R(x, 74, 20, 118, "#fff" if w else c, 1.8, 3) + ("".join(R(x + 1, 84 + k * 24, 18, 10, c, 0) for k in range(5)) if w else "") + HIT(x + 10, 130, 14, 62)
PIC["rj45_ph"] = ("T568A in an RJ45 plug", R(48, 30, 262, 90, "#e9f1f6", 2.6, 6) + "".join(R(66 + i * 30, 36, 12, 24, "#e2b23a", 1.4) + T(72 + i * 30, 18, str(i + 1), 14) for i in range(8)), [
 (k, n, d, wire(i), 72 + i * 30, 208 + (i % 2) * 18) for i, (k, n, d) in enumerate([("wg", "white-green", "goes into pin 1 and starts the row"), ("g", "green", "goes into pin 2, beside its striped partner"), ("wo", "white-orange", "goes into pin 3"), ("b", "blue", "goes into pin 4, in the middle of the orange pair"), ("wb", "white-blue", "goes into pin 5"), ("o", "orange", "goes into pin 6, far from its partner in pin 3"), ("wbr", "white-brown", "goes into pin 7"), ("br", "brown", "goes into pin 8 and ends the row")])])
# ---- the computer lab
def pc(x, y): return R(x, y, 40, 28, "#2b3038", 2, 3) + R(x + 4, y + 4, 32, 20, SC, 1, 1) + P("M%d,%dV%dM%d,%dH%d" % (x + 20, y + 28, y + 35, x + 8, y + 36, x + 32), "none", 3)
PIC["lab_ph"] = ("The network of a school computer laboratory", P("M62,60H94M150,58H172M232,60H262M200,78V128M200,150V172M170,140H60V170M230,140H318V170M200,78C240,96 270,96 290,112", "none", 3, "#6b7a84"), [
 ("isp", "modem of the provider", "changes the signal of the fiber line into Ethernet", R(14, 42, 50, 34, "#e9def4", 2.2, 4) + "".join(E(24 + i * 10, 66, 2.6, 2.6, "#5cb85c", 1) for i in range(4)) + T(39, 54, "fiber", 12), 40, 92),
 ("rou", "router", "joins the LAN to the internet and hands out addresses if no server does", R(94, 42, 56, 32, "#ffe7bd", 2.2, 4) + P("M102,42V26M142,42V26", "none", 3) + T(122, 59, "router", 12), 122, 90),
 ("swi", "switch", "sends each frame only to the port where the receiver is", R(170, 42, 62, 34, "#d9e8f7", 2.2, 4) + "".join(R(176 + i * 13, 62, 9, 8, "#33424f", 1, 1) for i in range(4)) + T(201, 52, "switch", 12), 201, 28),
 ("srv", "server", "keeps the accounts, the shared folders and the print queue", R(262, 26, 42, 66, "#33424f", 2.4, 4) + "".join(R(268, 34 + i * 18, 30, 11, "#5b6b78", 1, 2) + E(292, 40 + i * 18, 2.4, 2.4, "#5cb85c", .8) for i in range(3)), 328, 60),
 ("pat", "patch panel", "is where the cables from the wall end, each with a label", R(166, 126, 68, 24, "#e6e3dc", 2.2, 3) + "".join(R(172 + i * 10, 133, 7, 9, "#33424f", 1, 1) for i in range(6)), 126, 126),
 ("wap", "access point", "brings the network to phones and laptops without a cable", E(292, 122, 22, 9, "#fff", 2.4) + P("M278,108A20,14 0 0 1 306,108M284,100A14,10 0 0 1 300,100", "none", 2.6, BLU), 336, 122),
 ("cli", "workstations", "are the clients at which the learners work", pc(40, 172) + pc(180, 172) + pc(298, 172), 124, 224)])
# ---- DHCP: discover, offer, request, acknowledge
def step(i, t, c, right): y = 62 + i * 42; return R(78, y - 15, 204, 26, c, 1.8, 13) + T(180, y - 1, t, 13) + (P("M286,%dL300,%dL286,%dZ" % (y - 9, y - 2, y + 5), "#8a4500", 1, "#8a4500") if right else P("M74,%dL60,%dL74,%dZ" % (y - 9, y - 2, y + 5), "#8a4500", 1, "#8a4500"))
PIC["dhcp_ph"] = ("How PC-12 gets its address", pc(6, 14) + T(28, 66, "PC-12", 13) + R(312, 10, 38, 52, "#33424f", 2.4, 4) + "".join(R(317, 17 + i * 14, 28, 9, "#5b6b78", 1, 2) for i in range(3)) + T(326, 76, "server", 13), [
 ("dis", "Discover", "asks into the whole network: is there a DHCP server?", step(0, "Is a DHCP server here?", "#ffd89a", 1), 326, 100),
 ("off", "Offer", "proposes a free address from the scope", step(1, "You may have 192.168.10.52", "#bfe6cb", 0), 26, 102),
 ("req", "Request", "says: yes, I would like this address", step(2, "I take 192.168.10.52", "#d9e8f7", 1), 326, 144),
 ("ack", "Acknowledge", "confirms it, with mask, gateway, DNS and the lease time", step(3, "Yours for 8 days", "#e9def4", 0), 26, 186)])
# ---- a job order form
PIC["job_ph"] = ("A service job order (an invented shop)", R(40, 4, 280, 232, "#fffdf5", 2.4, 4) + T(180, 18, "JOB ORDER  No. 0147", 14), [
 ("cus", "customer’s report", "is written in the words of the owner, before you touch anything", lab(50, 32, 260, 34, "“It turns off by itself|when my son plays.”", "#ffe7bd"), 338, 50),
 ("unt", "unit and accessories", "protects you later: what was handed over, and in which condition", lab(50, 70, 260, 34, "Laptop, no charger,|crack at the left corner", "#d9e8f7"), 338, 88),
 ("dia", "diagnosis", "names the cause that your tests have shown", lab(50, 108, 260, 34, "97 °C under load.|Fan full of dust.", "#f7b5a6"), 338, 126),
 ("act", "work done", "tells the next technician exactly what was changed", lab(50, 146, 260, 34, "Cleaned, new paste, stress test|30 min: 71 °C", "#bfe6cb"), 338, 164),
 ("cos", "costs", "separates labor from parts", lab(50, 184, 126, 44, "Labor ₱450|Parts ₱120", "#fff"), 26, 206),
 ("sig", "signature", "says that the owner has seen it working", R(184, 184, 126, 44, "#fff", 1.8, 4) + P("M198,214C206,192 212,222 222,204C228,196 232,218 242,206C252,196 262,214 290,202", "none", 2.4, BLU), 338, 206)])
# ---- a class for the tindahan
PIC["class_ph"] = ("A class for the tindahan", R(4, 4, 352, 232, "#f6f8fb", 2, 8) + M(12, 226, "}", 13), [
 ("hed", "class header", "gives the blueprint its name", ml(8, 8, 188, 22, ("public class Paninda {",), "#d9e8f7"), 236, 18),
 ("ins", "instance variables", "are different in every object and hidden by private", ml(26, 32, 186, 38, ("private String name;", "private int stock;"), "#bfe6cb"), 290, 50),
 ("con", "constructor", "runs once when new makes the object", ml(26, 74, 256, 38, ("public Paninda(String n, int s)", "{ name = n; stock = s; }"), "#ffd89a"), 320, 92),
 ("acc", "accessor (getter)", "answers a question and changes nothing", ml(26, 116, 230, 38, ("public int getStock()", "{ return stock; }"), "#f7b5a6"), 306, 134),
 ("mut", "mutator", "changes the object, but only if the rule allows it", ml(26, 158, 268, 54, ("public void sell(int n) {", "  if (n <= stock) stock -= n;", "}"), "#d9b8ec"), 326, 186)])
# ---- references
vb = lambda y, n, c: R(16, y, 74, 36, c, 2.2, 5) + M(53, y + 19, n, 16, K, "middle")
PIC["refs_ph"] = ("Three variables, two objects", "", [
 ("obj", "first object", "was made by the first new", R(214, 22, 124, 70, "#ffe7bd", 2.4, 10) + M(276, 44, "Jeep", 14, K, "middle") + M(276, 68, "route \"Antipolo\"", 11.5, K, "middle"), 276, 108),
 ("ob2", "second object", "has the same content, but it is another object", R(214, 140, 124, 70, "#ffe7bd", 2.4, 10) + M(276, 162, "Jeep", 14, K, "middle") + M(276, 186, "route \"Antipolo\"", 11.5, K, "middle"), 276, 226),
 ("a", "variable a", "refers to the first object", vb(22, "a", "#bfe6cb") + P("M92,40H206M196,33L207,40L196,47", "none", 3.2, "#2f8f5b"), 30, 14),
 ("b", "variable b", "was set with b = a, so a == b is true", vb(86, "b", "#d9e8f7") + P("M92,104L206,66M193,62L207,65L198,76", "none", 3.2, BLU), 30, 134),
 ("c", "variable c", "refers to its own object: a == c is false, a.equals(c) may be true", vb(158, "c", "#e9def4") + P("M92,176H206M196,169L207,176L196,183", "none", 3.2, "#8a5aa8"), 30, 206)])
# ---- an array in memory
PIC["array_ph"] = ("int[] fare = {13, 15, 13, 20, 25};", M(180, 44, "int[] fare = {13, 15, 13, 20, 25};", 14, "#1a3f63", "middle"), [
 ("idx", "indexes", "run from 0 to length − 1", R(56, 66, 250, 24, "#e6e3dc", 1.6, 3) + "".join(M(81 + i * 50, 79, str(i), 14, "#59656e", "middle") for i in range(5)), 328, 78),
 ("fir", "fare[0]", "is the first element", R(56, 92, 50, 50, "#ffd89a", 2.2) + M(81, 118, "13", 18, K, "middle"), 28, 118),
 ("mid", "fare[3]", "is the fourth element", R(106, 92, 100, 50, "#fff", 1.4) + M(131, 118, "15", 18, K, "middle") + M(181, 118, "13", 18, K, "middle") + R(206, 92, 50, 50, "#bfe6cb", 2.2) + M(231, 118, "20", 18, K, "middle"), 231, 160),
 ("las", "fare[fare.length - 1]", "is always the last element", R(256, 92, 50, 50, "#d9e8f7", 2.2) + M(281, 118, "25", 18, K, "middle"), 292, 178),
 ("out", "fare[5]", "does not exist: ArrayIndexOutOfBoundsException", R(310, 92, 44, 50, "#fff", 2, 0, "#b03a1e") + T(332, 118, "?", 20, "#b03a1e"), 332, 200)])
# ---- a two-dimensional array: seats
def seat(r, c, v, f="#fff"): return R(96 + c * 46, 56 + r * 40, 42, 36, f, 1.8, 5) + M(117 + c * 46, 75 + r * 40, str(v), 16, K, "middle")
G = [[1, 1, 0, 1], [0, 1, 1, 1], [1, 0, 0, 1], [1, 1, 1, 0]]
PIC["seats_ph"] = ("int[][] seat: 1 = taken, 0 = free", "".join(seat(r, c, G[r][c]) for r in range(4) for c in range(4) if r != 1 and c != 3 and (r, c) != (2, 1)), [
 ("row", "row seat[1]", "is itself an array with four values", "".join(seat(1, c, G[1][c], "#ffd89a") for c in range(3)) + M(62, 114, "[1]", 14), 30, 114),
 ("col", "column 3", "is visited when only the row index changes", "".join(seat(r, 3, G[r][3], "#d9e8f7") for r in (0, 2, 3)) + seat(1, 3, G[1][3], "#e6d9c0") + M(255, 40, "[3]", 14, K, "middle"), 306, 60),
 ("one", "seat[2][1]", "is in the third row and the second column", seat(2, 1, 0, "#bfe6cb"), 62, 156),
 ("rws", "seat.length", "is 4, the number of rows", R(288, 116, 62, 26, "#e9def4", 1.8, 5) + T(319, 130, "4 rows", 13), 319, 158),
 ("cls", "seat[0].length", "is the number of columns", R(152, 218, 90, 20, "#f7b5a6", 1.8, 5) + T(197, 229, "4 columns", 13), 284, 228)])
# ---- the call stack
def fr(i, a, b, c): y = 184 - i * 40; return R(100, y, 168, 36, c, 2.2, 4) + M(110, y + 19, a, 14) + M(258, y + 19, b, 13, "#59656e", "end")
PIC["calls_ph"] = ("sum(3) = 3 + sum(2) …", P("M92,40V226H276V40", "none", 3.4), [
 ("mai", "sum(3)", "was called first and must wait the longest", fr(0, "sum(3)", "3 + ?", "#ffd89a"), 52, 204),
 ("two", "sum(2)", "waits for sum(1)", fr(1, "sum(2)", "2 + ?", "#d9e8f7"), 52, 164),
 ("one", "sum(1)", "waits for the base case", fr(2, "sum(1)", "1 + ?", "#e9def4"), 52, 124),
 ("bas", "sum(0)", "is the base case: it returns 0 and calls nobody", fr(3, "sum(0)", "0", "#bfe6cb"), 318, 84),
 ("res", "result", "comes back to the bottom at last: 6", R(292, 184, 56, 36, "#fff", 2.4, 18) + M(320, 203, "6", 18, "#1d6b40", "middle"), 320, 232)])
# ---- a list that grows
def bx(i, v, f="#fff"): return R(30 + i * 54, 92, 50, 46, f, 2, 5) + M(55 + i * 54, 116, v, 17, K, "middle")
PIC["list_ph"] = ("ArrayList<String> pila".replace("<", "&lt;").replace(">", "&gt;"), M(20, 30, "pila.add(1, \"Ben\");", 15, "#1a3f63") + bx(0, "Ana") + P("M112,60V84M106,76L112,86L118,76", "none", 3, "#8a4500"), [
 ("new", "index 1 after the call", "belongs to the newcomer", bx(1, "Ben", "#ffd89a"), 112, 50),
 ("mov", "elements that moved", "have an index that is one higher than before", bx(2, "Cil", "#d9e8f7") + bx(3, "Dan", "#d9e8f7") + P("M140,150C150,162 164,162 172,150M194,150C204,162 218,162 226,150", "none", 2.6, BLU), 190, 176),
 ("siz", "pila.size()", "is a method, not .length: now 4", R(262, 92, 80, 46, "#bfe6cb", 2, 5) + M(302, 116, "size 4", 14, K, "middle"), 302, 152),
 ("typ", "&lt;String&gt;", "tells which kind of object may be inside", R(90, 196, 180, 30, "#e9def4", 1.8, 5) + M(180, 212, "ArrayList<String>", 13, K, "middle"), 306, 212)])
# ---- a text file and a Scanner
PIC["file_ph"] = ("Reading stock.txt", R(14, 14, 128, 118, "#fffdf2", 2.4, 4) + M(24, 66, "suka 12", 14) + M(24, 88, "toyo 7", 14) + T(78, 122, "stock.txt", 13, "#59656e") + P("M146,66H168M160,58L170,66L160,74", "none", 3.2, "#8a4500"), [
 ("lin", "first line", "is read by the first nextLine()", R(20, 32, 114, 22, "#ffd89a", 1.6, 3) + M(24, 44, "bigas 30", 14), 78, 24),
 ("ope", "new Scanner(new File(…))", "opens the file", ml(172, 14, 184, 40, ("Scanner in = new", " Scanner(new File(f));"), "#bfe6cb"), 266, 68),
 ("has", "in.hasNextLine()", "asks if there is still something to read", ml(150, 146, 202, 24, ("while (in.hasNextLine())",), "#d9e8f7"), 100, 158),
 ("nex", "in.nextLine()", "hands over the next line as a String", ml(146, 174, 208, 24, ("String s = in.nextLine();",), "#e9def4"), 92, 186),
 ("clo", "in.close()", "gives the file back to the system", ml(150, 202, 100, 24, ("in.close();",), "#f7b5a6"), 100, 214),
 ("exc", "throws IOException", "admits that the file may be missing", ml(180, 82, 172, 24, ("throws IOException",), "#fff"), 266, 122)])
