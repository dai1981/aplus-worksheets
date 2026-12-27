# -*- coding: utf-8 -*-
"""Pictures for maths in Italy (units without a number figure): threads on a table, a child's room, a castle of blocks, a Carnival mask, a stone with a Roman date,
kites, lines and segments, polygons, circle, triangles, Ruffini's scheme, ellipse, hyperbola, cone, plane in space."""
from math import sqrt
from pics_sci import P, E, R, T, K
from pics_mth_sg import L
BLU, GR, OR, RD, YE, PU, WO = "#2f7fc4", "#2f8f57", "#d98a1f", "#c8452f", "#f4c95d", "#7c5cc4", "#8a5a32"
PIC = {}
W0 = R(0, 0, 360, 240, "#fff", 0)
PIC["it_fili"] = ("Fili di lana sul banco", R(0, 0, 360, 240, "#f3e3c6", 0) + R(8, 8, 344, 224, "#faf2e2", 2, 8), [
    ("retta", "la linea retta", "va sempre dritta e i due capi sono liberi: è aperta", L(26, 36, 150, 36, BLU, 7), 88, 20),
    ("spezzata", "la linea spezzata aperta", "è fatta di pezzi dritti e non torna alla partenza", P("M190 66L226 24L262 66L298 24L334 66", "none", 7, OR), 262, 84),
    ("curva", "la linea curva aperta", "non ha punte e ha due capi liberi", P("M26 112Q60 66 94 112T162 112", "none", 7, PU), 94, 134),
    ("chiusa", "la linea curva chiusa", "torna alla partenza: ha un dentro e un fuori", P("M44 184Q44 152 86 152T136 184T88 218T44 184Z", "#efe0ff", 7, RD), 90, 185),
    ("spchiusa", "la linea spezzata chiusa", "è fatta di pezzi dritti e si chiude", P("M212 208L200 144L262 118L322 150L306 212Z", "#e2f3e4", 7, GR), 260, 172)])
PIC["it_camera"] = ("La cameretta di Aurora", R(0, 0, 360, 170, "#eaf2fb", 0) + R(0, 170, 360, 70, "#dcc19a", 0) + R(20, 46, 74, 130, "#b98250", 2.4, 3) + L(57, 48, 57, 174, K, 2) + E(52, 112, 2.6, 2.6, K, 0) + E(62, 112, 2.6, 2.6, K, 0) + R(170, 136, 172, 22, "#f3b6a4", 2.4, 5) + R(170, 156, 172, 12, WO, 2.2) + R(176, 168, 10, 34, WO, 2.2) + R(326, 168, 10, 34, WO, 2.2) + R(330, 96, 12, 62, WO, 2.2, 3) + R(108, 182, 46, 34, "#9cc9e8", 2.4, 3), [
    ("sopra", "l’orsetto sopra l’armadio", "è il giocattolo più in alto", E(57, 26, 12, 11, "#a9744a", 2) + E(47, 14, 5, 5, "#a9744a", 1.8) + E(67, 14, 5, 5, "#a9744a", 1.8) + E(57, 40, 13, 7, "#a9744a", 2), 92, 26),
    ("sotto", "la palla sotto il letto", "il letto è più in alto della palla", E(252, 190, 14, 14, RD, 2.4) + P("M239 188Q252 178 265 188", "none", 2, "#fff"), 252, 218),
    ("dentro", "la matita dentro la scatola", "le pareti della scatola le stanno intorno", P("M128 184V156L133 146L138 156V184Z", YE, 2.2) + P("M108 188H154V216H108Z", "#9cc9e8", 2.2), 131, 206),
    ("cuscino", "il cuscino sul letto, a destra", "tocca il letto e sta vicino alla testiera", R(284, 118, 44, 20, "#fff", 2.4, 7), 304, 104),
    ("tra", "il quadro tra l’armadio e la finestra", "da una parte ha l’armadio e dall’altra la finestra", R(122, 44, 52, 40, "#fff", 2.6) + P("M126 80l14-20l10 12l8-8l12 16Z", GR, 1.6), 148, 100),
    ("finestra", "la finestra, a destra del quadro", "si vede il cielo", R(214, 26, 74, 70, "#bfe0f7", 2.8) + L(251, 26, 251, 96, K, 2.2) + L(214, 61, 288, 61, K, 2.2), 251, 110)])
PIC["it_castello"] = ("Il castello di costruzioni", R(0, 210, 360, 30, "#dcc19a", 0) + L(0, 210, 360, 210, K, 2), [
    ("cubo", "il cubo", "ha 6 facce tutte quadrate", P("M30 152L44 138H102V196L88 210H30Z", YE, 2.4) + P("M30 152H88V210M88 152L102 138", "none", 2.2), 60, 182),
    ("cil", "il cilindro", "ha 2 basi rotonde e una parte curva", P("M124 128V204Q152 218 180 204V128Z", "#9bcf9f", 2.4) + E(152, 128, 28, 9, "#cfeccf", 2.4), 152, 172),
    ("cono", "il cono", "ha 1 base rotonda e finisce a punta", P("M122 114L152 50L182 114Q152 130 122 114Z", RD, 2.4), 152, 98),
    ("para", "il parallelepipedo", "ha 6 facce, come una scatola di pasta", P("M200 176L214 162H344V196L330 210H200Z", "#9cc9e8", 2.4) + P("M200 176H330V210M330 176L344 162", "none", 2.2), 262, 194),
    ("pir", "la piramide", "ha 1 base e tante facce a triangolo", P("M214 160L250 96L282 148L262 164Z", "#c9b1ea", 2.4) + L(250, 96, 262, 164, K, 2.2), 240, 146),
    ("sfera", "la sfera", "non ha facce piane e rotola da tutte le parti", E(316, 138, 22, 22, OR, 2.4) + P("M304 128Q312 120 322 122", "none", 2.4, "#fff"), 316, 138)])
def _m(d, f): return P(d, f, 2.4) + "<g transform='translate(360 0) scale(-1 1)'>%s</g>" % P(d, f, 2.4)
PIC["it_maschera"] = ("Una maschera di Carnevale", R(0, 0, 360, 240, "#fdf6e6", 0) + _m("M180 78Q120 40 60 70Q48 130 96 156Q150 168 180 124Z", "#e7c1ea"), [
    ("asse", "l’asse di simmetria", "se pieghi qui, le due metà combaciano", L(180, 14, 180, 226, RD, 4, "10 8"), 196, 206),
    ("occhi", "i due occhi", "stanno alla stessa distanza dall’asse", _m("M88 112Q116 92 144 112Q116 128 88 112Z", "#fff"), 116, 110),
    ("rombo", "il rombo sull’asse", "ha una metà di qua e una di là dall’asse", P("M180 84L190 98L180 112L170 98Z", YE, 2.2), 180, 98),
    ("nastro", "il fiocco solo a sinistra", "a destra manca: è lui che rompe la simmetria", P("M58 86L22 66V108ZM58 86L30 134L56 128Z", GR, 2.4), 36, 88),
    ("piume", "le piume", "ogni piuma ha la sua gemella dall’altra parte", _m("M92 62Q74 28 88 10Q108 30 108 56Z", BLU) + _m("M124 52Q116 18 134 4Q148 26 142 54Z", OR), 236, 34)])
PIC["it_lapide"] = ("Una data scolpita nella pietra", R(20, 40, 320, 150, "#ddd8cc", 3, 6) + R(32, 52, 296, 126, "none", 2, 4, "#a9a292") + T(180, 214, "anno MCMXLVIII", 15, "#5c564a"), [
    ("m", "M: mille", "sta da sola all’inizio e vale 1000", R(42, 78, 46, 72, YE, 2, 4) + T(65, 116, "M", 38), 65, 66),
    ("cm", "CM: novecento", "la C prima della M si toglie: 1000 − 100", R(94, 78, 82, 72, "#a9d6a0", 2, 4) + T(135, 116, "CM", 38), 135, 66),
    ("xl", "XL: quaranta", "la X prima della L si toglie: 50 − 10", R(182, 78, 62, 72, "#a9cdec", 2, 4) + T(213, 116, "XL", 38), 213, 66),
    ("viii", "VIII: otto", "le tre I dopo la V si aggiungono: 5 + 3", R(250, 78, 70, 72, "#f3b6a4", 2, 4) + T(285, 116, "VIII", 34), 285, 66)])
PIC["it_quadri"] = ("La famiglia dei quadrilateri", W0, [
    ("trap", "il trapezio", "ha una sola coppia di lati paralleli", P("M22 104H130L104 36H56Z", YE, 3), 78, 74),
    ("par", "il parallelogramma", "ha due coppie di lati paralleli, ma gli angoli non sono retti", P("M146 104H222L250 36H174Z", "#9bcf9f", 3), 198, 74),
    ("rombo", "il rombo", "ha i lati tutti uguali, ma gli angoli non sono retti", P("M304 22L334 72L304 122L274 72Z", "#c9b1ea", 3), 304, 72),
    ("rett", "il rettangolo", "ha 4 angoli retti, ma i lati non sono tutti uguali", R(22, 148, 130, 66, "#9cc9e8", 3), 87, 182),
    ("quad", "il quadrato", "ha 4 lati uguali e 4 angoli retti", R(182, 144, 74, 74, "#f3b6a4", 3), 219, 182),
    ("scal", "il quadrilatero senza lati paralleli", "ha 4 lati, ma nessuna coppia di lati paralleli", P("M284 214L276 160L326 138L346 200Z", "#e6e0d2", 3), 310, 180)])
PIC["it_enti"] = ("Rette, semirette e segmenti", W0 + T(30, 212, "A", 16) + T(170, 212, "B", 16) + T(310, 212, "C", 16), [
    ("retta", "una retta", "non ha estremi: continua da tutte e due le parti", L(8, 34, 352, 34, BLU, 4) + P("M20 26L8 34L20 42M340 26L352 34L340 42", "none", 3.4, BLU), 180, 18),
    ("semi", "una semiretta", "ha un’origine e poi non finisce più", L(60, 84, 352, 84, GR, 4) + E(60, 84, 6, 6, GR, 0) + P("M340 76L352 84L340 92", "none", 3.4, GR), 180, 68),
    ("consec", "due segmenti consecutivi, non adiacenti", "hanno in comune un estremo, ma non stanno sulla stessa retta", P("M80 152L170 118L272 150", "none", 4, OR) + "".join(E(x, y, 5, 5, OR, 0) for x, y in ((80, 152), (170, 118), (272, 150))), 170, 140),
    ("segm", "due segmenti adiacenti", "hanno in comune l’estremo B e stanno sulla stessa retta", L(30, 192, 310, 192, PU, 5) + E(30, 192, 5, 5, PU, 0) + E(310, 192, 5, 5, PU, 0), 90, 178),
    ("medio", "il punto medio di AC", "divide AC in due parti congruenti", E(170, 192, 8, 8, RD, 0), 170, 174)])
PIC["it_esagono"] = ("Dentro un esagono regolare", W0 + P("M180 22L265 71V169L180 218L95 169V71Z", "#eef5fb", 3), [
    ("lato", "un lato", "è uno dei segmenti del contorno", L(180, 22, 265, 71, BLU, 7), 236, 30),
    ("diag", "una diagonale", "unisce due vertici non consecutivi", L(95, 71, 265, 169, OR, 5), 160, 124),
    ("int", "un angolo interno", "qui misura 120°, perché l’esagono è regolare", P("M95 169V135A34 34 0 0 1 124.400 186Z", YE, 2.4), 126, 158),
    ("est", "un angolo esterno", "è supplementare dell’angolo interno: 60°", L(265, 169, 265, 222, K, 2.4, "7 5") + P("M265 169V207A38 38 0 0 1 232 188Z", "#9bcf9f", 2.4), 284, 206),
    ("vert", "un vertice", "è il punto dove si incontrano due lati", E(95, 71, 9, 9, RD, 0), 74, 64)])
_c = E(170, 120, 92, 92, "#eef5fb", 3)
PIC["it_circ"] = ("La circonferenza e le sue rette", W0 + _c + E(170, 120, 5, 5, K, 0) + T(160, 106, "O", 15), [
    ("tan", "la tangente", "tocca la circonferenza in un solo punto ed è perpendicolare al raggio", L(262, 6, 262, 234, RD, 5), 280, 40),
    ("raggio", "il raggio nel punto di contatto", "forma un angolo retto con la tangente", L(170, 120, 262, 120, GR, 5) + P("M248 120V106H262", "none", 2.2), 222, 134),
    ("sec", "la secante", "taglia la circonferenza in due punti", L(20, 64, 330, 26, BLU, 5), 40, 48),
    ("corda", "una corda", "unisce due punti della circonferenza senza uscirne", L(92, 169, 210, 203, PU, 5), 150, 172),
    ("est", "una retta esterna", "sta a una distanza dal centro maggiore del raggio", L(20, 170, 90, 232, OR, 5), 36, 206)])
PIC["it_trirett"] = ("Il triangolo rettangolo visto da α", W0 + P("M50 200H300V56Z", "#eef5fb", 3) + P("M284 200V184H300", "none", 2.4) + T(36, 212, "A", 17) + T(316, 212, "C", 17) + T(312, 44, "B", 17), [
    ("alfa", "l’angolo α", "è l’angolo da cui guardi il triangolo", P("M50 200H104A54 54 0 0 0 96.800 173Z", YE, 2.4), 124, 184),
    ("ipo", "l’ipotenusa", "sta di fronte all’angolo retto", L(50, 200, 300, 56, RD, 6), 160, 112),
    ("opp", "il cateto opposto ad α", "ipotenusa per sen α", L(300, 200, 300, 56, BLU, 6), 326, 128),
    ("adi", "il cateto adiacente ad α", "ipotenusa per cos α", L(50, 200, 300, 200, GR, 6), 180, 220)])
PIC["it_isoscele"] = ("Il triangolo isoscele", W0 + P("M70 204H290L180 34Z", "#eef5fb", 3), [
    ("base", "la base", "è il lato che può essere diverso dagli altri due", L(70, 204, 290, 204, GR, 6), 234, 222),
    ("lati", "i due lati congruenti", "si incontrano nel vertice in alto", L(70, 204, 180, 34, BLU, 6) + L(290, 204, 180, 34, BLU, 6), 108, 112),
    ("alt", "l’altezza sulla base", "è anche mediana e bisettrice", L(180, 34, 180, 204, OR, 5, "9 7"), 198, 140),
    ("ang", "gli angoli alla base", "sono congruenti tra loro", P("M70 204H104A34 34 0 0 0 88.500 175.500Z", YE, 2.4) + P("M290 204H256A34 34 0 0 1 271.500 175.500Z", YE, 2.4), 116, 190)])
PIC["it_paral"] = ("Un parallelogramma con le sue diagonali", W0 + P("M40 196H250L320 54H110Z", "#eef5fb", 3) + T(26, 206, "A", 16) + T(262, 208, "B", 16) + T(336, 48, "C", 16) + T(96, 46, "D", 16), [
    ("ac", "la diagonale AC", "parte da A e passa per il punto medio di BD", L(40, 196, 320, 54, BLU, 5), 242, 78),
    ("bd", "la diagonale BD", "parte da B e passa per il punto medio di AC", L(250, 196, 110, 54, OR, 5), 134, 94),
    ("o", "il punto d’incontro delle diagonali", "divide a metà tutte e due le diagonali", E(180, 125, 8, 8, RD, 0), 180, 148),
    ("lati", "due lati opposti", "sono paralleli e congruenti", L(40, 196, 250, 196, GR, 6) + L(110, 54, 320, 54, GR, 6), 150, 214)])
_r = "#8d97a1"
PIC["it_ruffini"] = ("Lo schema di Ruffini: (x³ − 2x² + 4) : (x − 3)", W0 + L(74, 34, 74, 206, K, 3) + L(20, 150, 340, 150, K, 3) + L(276, 34, 276, 206, K, 3) + "".join(T(x, 112, t, 22, _r) for x, t in ((172, "3"), (236, "3"), (308, "9"))), [
    ("coeff", "i coefficienti, zeri compresi", "manca il termine con x, quindi c’è uno 0", R(84, 42, 184, 40, "#a9cdec", 2, 6) + "".join(T(x, 63, t, 22) for x, t in ((108, "1"), (172, "−2"), (236, "0"))), 176, 26),
    ("noto", "il termine noto", "sta da solo, dopo la seconda riga verticale", R(286, 42, 46, 40, YE, 2, 6) + T(308, 63, "4", 22), 308, 26),
    ("rad", "il numero a di (x − a)", "qui il divisore è x − 3, quindi si scrive 3", R(26, 92, 38, 40, "#f3b6a4", 2, 6) + T(45, 113, "3", 22), 45, 76),
    ("quo", "i coefficienti del quoziente", "danno x² + x + 3: il grado è sceso di uno", R(84, 160, 184, 40, "#a9d6a0", 2, 6) + "".join(T(x, 181, t, 22) for x, t in ((108, "1"), (172, "1"), (236, "3"))), 176, 216),
    ("resto", "il resto", "è uguale a P(3) = 27 − 18 + 4", R(286, 160, 46, 40, "#c9b1ea", 2, 6) + T(308, 181, "13", 22), 308, 216)])
_ax = L(10, 120, 350, 120, "#b9b2a6", 2) + L(180, 6, 180, 234, "#b9b2a6", 2)
PIC["it_ellisse"] = ("I punti dell’ellisse", W0 + _ax + E(180, 120, 130, 83, "#eef5fb", 3), [
    ("fuochi", "i fuochi", "la somma delle distanze da questi due punti è sempre 2a", E(80, 120, 8, 8, RD, 0) + E(280, 120, 8, 8, RD, 0), 80, 142),
    ("a", "il semiasse maggiore a", "va dal centro al vertice più lontano", L(180, 120, 310, 120, BLU, 6), 246, 106),
    ("b", "il semiasse minore b", "va dal centro al vertice più vicino", L(180, 120, 180, 37, GR, 6), 196, 74),
    ("somma", "le due distanze di P dai fuochi", "insieme sono lunghe 2a", P("M80 120L245 48.400L280 120", "none", 4, OR) + E(245, 48.4, 6, 6, OR, 0), 240, 32),
    ("vert", "il vertice (−a; 0)", "sta sull’asse maggiore, all’estremità", E(50, 120, 8, 8, PU, 0), 28, 136)])
def _hy(s): return "M" + "L".join("%.1f %.1f" % (180 + s * 60 * sqrt(1 + (y / 80) ** 2), 120 + y) for y in range(-114, 115, 6))
PIC["it_iperbole"] = ("I punti dell’iperbole", W0 + _ax + P(_hy(1) + _hy(-1), "none", 4, K), [
    ("asi", "gli asintoti", "i rami si avvicinano a queste rette senza toccarle", L(96, 8, 264, 232, BLU, 3.4, "9 7") + L(96, 232, 264, 8, BLU, 3.4, "9 7"), 130, 24),
    ("fuochi", "i fuochi", "stanno dentro i rami, più lontani dal centro dei vertici", E(80, 120, 8, 8, RD, 0) + E(280, 120, 8, 8, RD, 0), 296, 138),
    ("vert", "i vertici", "sono i punti dei due rami più vicini tra loro", E(120, 120, 8, 8, GR, 0) + E(240, 120, 8, 8, GR, 0), 120, 142),
    ("centro", "il centro", "è il punto d’incontro degli asintoti", E(180, 120, 8, 8, OR, 0), 196, 138)])
PIC["it_cono"] = ("Un cono circolare retto", W0 + P("M70 186L180 26L290 186Q180 236 70 186Z", "#eef5fb", 0) + E(180, 186, 110, 30, "#dcebf7", 2.6) + P("M70 186L180 26L290 186", "none", 3), [
    ("h", "l’altezza", "va dal vertice al centro della base, ad angolo retto", L(180, 26, 180, 186, GR, 5, "9 7"), 164, 120),
    ("r", "il raggio di base", "va dal centro della base alla circonferenza", L(180, 186, 290, 186, BLU, 6), 234, 200),
    ("a", "l’apotema", "va dal vertice alla circonferenza: è l’ipotenusa del triangolo con r e h", L(180, 26, 290, 186, RD, 6), 254, 96),
    ("v", "il vertice", "è il punto dove finiscono tutti gli apotemi", E(180, 26, 9, 9, OR, 0), 204, 22)])
PIC["it_piano"] = ("Un piano, il suo vettore normale e un punto", W0 + P("M20 200L110 118H344L254 200Z", "#dcebf7", 3) + T(48, 190, "π", 18) + T(292, 28, "P", 17), [
    ("n", "il vettore normale", "è perpendicolare al piano: dà i numeri a, b, c dell’equazione", L(130, 160, 130, 62, RD, 5) + P("M130 48l-9 18h18Z", RD, 0), 112, 84),
    ("d", "la distanza di P dal piano", "è il percorso più corto: scende ad angolo retto", L(270, 40, 270, 150, OR, 5, "8 6") + P("M258 150v-10h12", "none", 2), 252, 92),
    ("h", "la proiezione di P sul piano", "è il piede della perpendicolare", E(270, 150, 7, 7, GR, 0), 288, 162),
    ("r", "una retta contenuta nel piano", "è perpendicolare al vettore normale", L(80, 172, 236, 134, BLU, 5), 200, 128),
    ("p", "il punto P", "non soddisfa l’equazione del piano", E(270, 38, 8, 8, PU, 0), 252, 28)])
# short names for the labelled picture in the guides (guide_ie.pic)
SHORT = {"it_lapide": {'m': '1000', 'cm': '900', 'xl': '40', 'viii': '8'},
    "it_fili": {"retta": "retta", "spezzata": "spezzata aperta", "curva": "curva aperta", "chiusa": "curva chiusa", "spchiusa": "spezzata chiusa"},
    "it_camera": {"sopra": "sopra", "sotto": "sotto", "dentro": "dentro", "cuscino": "sul letto", "tra": "tra", "finestra": "a destra"},
    "it_maschera": {"asse": "asse", "occhi": "occhi", "rombo": "", "nastro": "fiocco", "piume": "piume"},
    "it_quadri": {"trap": "trapezio", "par": "parallelogramma", "rett": "rettangolo", "quad": "quadrato", "rombo": "rombo", "scal": "altro"},
    "it_enti": {"retta": "retta", "semi": "semiretta", "consec": "consecutivi", "segm": "adiacenti", "medio": "punto medio"},
    "it_esagono": {"lato": "lato", "diag": "diagonale", "int": "interno", "est": "esterno", "vert": "vertice"},
    "it_circ": {"tan": "tangente", "raggio": "raggio", "sec": "secante", "corda": "corda", "est": "esterna"},
    "it_trirett": {"alfa": "α", "ipo": "ipotenusa", "opp": "opposto", "adi": "cateto adiacente"},
    "it_isoscele": {"base": "base", "lati": "lati", "alt": "altezza", "ang": "angoli"},
    "it_paral": {"ac": "AC", "bd": "BD", "o": "O", "lati": "lati opposti"},
    "it_ruffini": {"coeff": "coefficienti", "noto": "noto", "rad": "a", "quo": "quoziente", "resto": "resto"},
    "it_ellisse": {"fuochi": "fuoco", "a": "a", "b": "b", "somma": "P", "vert": "vertice"},
    "it_iperbole": {"asi": "asintoto", "fuochi": "fuoco", "vert": "vertice", "centro": "centro"},
    "it_cono": {"h": "h", "r": "r", "a": "apotema", "v": "vertice"},
    "it_piano": {"n": "n", "d": "distanza", "h": "H", "r": "retta", "p": ""}}
