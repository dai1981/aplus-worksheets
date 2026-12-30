"""Which unit gets which figures. LANG = country -> word file (tools/fig/t).
P = preset -> (question types in order, free-play unit, "lab", "lab:first mode" or "lab=only,these,modes").
RULES: "PRESET slug slug@cc slug@cc:grade" (grade = the last part of the grade slug, e.g. grade-4 -> 4, form-1 -> form-1). The first rule that fits is used;
"-" as the preset = no figure. A slug without @ is used in every country that has it."""
import json, glob, os, re
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
LANG = {"us": "en", "us-tx": "en", "ph": "en", "uk": "en-gb", "ie": "en-ie", "in": "en-gb", "ng": "en-gb", "my": "en-sg", "sg": "en-sg", "au": "en-au", "nz": "en-au", "za": "en-za", "ca-on": "en-ca", "ca-bc": "en-ca", "ca-ab": "en-ca",
        "de": "de", "at": "de", "ch": "de-ch", "fr": "fr", "be-fr": "fr", "it": "it", "es": "es", "mx": "es-mx", "ar": "es-ar", "br": "pt", "nl": "nl", "be-vl": "nl", "pl": "pl", "se": "sv", "no": "nb", "dk": "da",
        "tr": "tr", "id": "id", "vn": "vi", "th": "th", "kr": "ko", "cn": "zh-cn", "tw": "zh-tw"}
P = {
 "A3": (["rect:area", "rect:side", "rect:square"], "rect3"),
 "AP": (["rect:side", "rect:peri", "rect:both", "rect:most"], "rect4"),
 "PE": (["rect:peri", "rect:both", "rect:most"], "rect4:peri"),
 "AT": (["angle:type", "angle:type", "angle:est"], "angle"),
 "AM": (["angle:type", "angle:make", "angle:est", "angle:make"], "angle"),
 "SY": (["line", "mirror", "line"], "sym"),
 "SM": (["mirror", "line", "mirror"], "sym:draw"),
 "TP": (["tri:tri", "tri:par", "tri:trap", "tri:right"], "poly"),
 "TT": (["tri:tri", "tri:right", "tri:tri"], "poly"),
 "TQ": (["tri:tri", "tri:par", "tri:right", "tri:par"], "poly:par"),
 "AQ": (["rect:side", "tri:tri", "tri:par", "rect:both"], "poly"),
 "NC": (["net:yn", "net:opp", "net:yn"], "net"),
 "NB": (["net:yn", "net:opp", "net:box"], "net"),
 "PR": (["pairs:supp", "pairs:vert", "pairs:comp"], "pairs"),
 "PA": (["para:corr", "para:alt", "para:same"], "para"),
 "TS": (["tsum:two", "tsum:iso", "tsum:right"], "para:tri"),
 "TI": (["tsum:iso", "tsum:two", "tsum:iso"], "para:tri"),
 "PT": (["para:corr", "tsum:two", "para:alt", "tsum:iso"], "para"),
 "CI": (["circle:diam", "roll", "circle:area", "circle:circ", "circle:times"], "circle"),
 "CC": (["circle:diam", "roll", "circle:circ"], "circle"),
 "CA": (["circle:diam", "circle:area", "circle:times"], "circle:cut"),
 "MV": (["move:trans", "move:refl", "move:rot"], "move"),
 "MR": (["move:refl", "move:trans", "move:refl"], "move:refl"),
 "MT": (["move:trans", "move:refl", "move:trans"], "move"),
 "VB": (["vol:box", "vol:side", "vol:cube"], "vol=box"),
 "VP": (["vol:pri", "vol:cyl", "vol:side"], "vol=pri,cyl,box"),
 "VT": (["vol:pri", "vol:side", "vol:pri"], "vol=pri,box"),
 "VC": (["vol:cone", "vol:cyl", "vol:cone"], "vol=cone,cyl,pri"),
 "PY": (["pyth:sq", "pyth:leg", "pyth:sq"], "pyth"),
 "PD": (["pyth:dist", "pyth:leg", "pyth:dist"], "pyth"),
 "SC": (["sim:scale", "sim:area", "sim:scale"], "sim=scale"),
 "SI": (["sim:scale", "sim:par", "sim:area"], "sim"),
 "TH": (["sim:par", "sim:mid", "sim:par"], "sim:par"),
 "IN": (["insc:insc", "insc:dia", "insc:quad", "insc:cen"], "insc"),
 "CO": (["coord:pt", "coord:sym", "coord:pt"], "coord=pt"),
 "LI": (["coord:slope", "coord:pt", "coord:slope"], "coord:line"),
 "MO": (["move:rot", "move:refl", "move:rot"], "move:rot"),
}
# words for the angle pairs differ: these languages do not teach a name for the third pair
PARA2 = {"de", "de-ch", "fr", "nl", "sv", "ko"}
PARA1 = {"nb", "da"}
RULES = """
# France
CO reperage-dans-le-plan@fr:5e
MT translations@fr:4e
CC mediatrice-et-cercle@fr:6e
TQ parallelogrammes@fr:5e
SY symetrie-axiale@fr:ce1
- coordinates-and-transformations@ca-on:5 angles@sg:3,my:3,tw:3 rotation@cn:5
# India: the chapter names of Maths Mela, Ganita Prakash and Ganita Manjari
SI triangles@in:10
AP grandmothers-quilt@in:5
CI area-and-perimeter@in:9
TS a-tale-of-three-intersecting-lines@in:7
TH quadrilaterals@in:9
PD coordinate-geometry@in:10
NB toy-joy@in:3 exploring-some-geometric-themes@in:8
# area and perimeter
A3 area@us:3,us-tx:3,ca-on:3,cn:3,br:3,br:4 area-with-square-units area-square-centimeters area-of-rectangles@ca-on:4 dikdortgenin-alani 
AP area-perimeter-formulas area-and-perimeter-formulas area-and-perimeter@uk:4,ie:third-class,my:3,my:4,sg:3,sg:4,tw:4,ca-bc:5,ca-ab:5 perimeter-and-area@au:4,au:5,nz:5,nz:6,ng:3,ng:4,ng:5,za:3,th:4 area-of-rectangles area-units-and-rectangles perimetro-y-area@es:4,ar:4-grado,mx:4 perimetro-e-area@br:5 area@it:classe-quarta umfang-und-flaecheninhalt flaecheninhalt-und-umfang aires@fr:cm1,be-fr:p4 obwod-i-pole-prostokata chu-vi-va-dien-tich cevre-ve-alan cevre-ve-alan-iliskisi omtrek-en-oppervlakte@nl:groep-5,nl:groep-6,be-vl:leerjaar-3,be-vl:leerjaar-4 omkrets-och-area@se:4,se:5 omkrets-og-areal@no:5,no:6,dk:4,dk:5 rectangles@th:4 perimeter-area-and-volume@za:4,za:5,za:6 area-and-perimeter@uk:5,ie:fourth-class
PE perimeter length-and-perimeter perimeter-of-polygons perimeter-of-complex-shapes rectangles-and-squares perimetro longueurs-et-perimetres@fr:ce2,fr:cm1,fr:cm2,be-fr:p3,be-fr:p4,be-fr:p5 figury-i-obwod dikdortgenin-cevresi cevre-uzunlugu figure-piane-e-perimetro
# polygons
TT area-of-triangles hinh-tam-giac-dien-tich-hinh-tam-giac triangles@th:6 ucgenin-alani
TQ area-of-parallelograms-and-triangles area-of-triangles-and-parallelograms flaecheninhalt-von-parallelogramm-und-dreieck paralelkenar-ve-ucgenin-alani aires@fr:cm2,be-fr:p5,fr:5e,be-fr:s1
AQ area-perimeter-and-volume perimeter-and-area@ie:sixth-class,uk:7,in:6,ng:6,ng:jss-1,my:form-1,sg area-and-perimeter@za:7,za:8,za:9 omtrek-en-oppervlakte@nl:klas-1,be-vl:secundair-1 oppervlakte-en-inhoud omkrets-och-area@se:6,se:7 omkrets-og-areal@no:7,no:8,dk:6,dk:7 perimetro-y-area@mx:5,mx:6 perimetro-e-area@br:6 perimetres-et-aires luas-bangun-datar-dan-gabungan
TP area-of-polygons area-of-triangles-parallelograms-and-trapezoids area-of-composite-figures area-and-perimeter-of-composite-shapes area-of-plane-shapes lengths-and-areas-of-plane-shapes area@in:8 area-of-triangles-and-quadrilaterals perimeter-and-area-of-quadrilaterals area-surface-area-volume flaecheninhalt-von-vierecken area-de-figuras-planas poligonos-y-areas perimetro-y-area-de-poligonos perimetro-y-area-de-figuras-compuestas area-dei-poligoni perimetro-e-area-dei-poligoni pole-wielokatow pola-figur-plaskich eskenar-dortgen-ve-yamugun-alani hinh-thang-dien-tich-hinh-thang keliling-dan-luas-bangun-datar segitiga-dan-segi-empat area-de-figuras-planas-e-do-circulo areas@mx medidas-de-superficie
# angles
AT angles@cn:2,za:5,za:6 comparing-angles angles@fr:cm1,be-fr:p4 angles-as-turns@in:5 angles-and-rectangles@ca-on:4 lines-angles-shapes angles-and-shapes lines-angles-and-triangles rectas-y-angulos@es:3,ar:3-grado linee-e-angoli
AM measuring-angles angles@my:4,sg:4,ph:4,ca-ab:6,ca-bc:6,tw:4,th:4,fr:cm2,be-fr:p5,fr:6e,be-fr:p6,ng:5 winkel hoeken hoeken-en-figuren angoli@it:classe-quarta angulos vinklar@se:4,se:5,se:6 vinkler@no:5,no:6,no:7,dk:4,dk:5,dk:6 katy-i-figury acilar aci-olcme mengukur-sudut goc goc-nhon-goc-tu-goc-bet-do-goc rotation@tw:4
PR angles@uk:6,uk:7,ie:fifth-class,ie:sixth-class,my:5,sg:5,ng:6,ng:jss-1 angle-relationships angle-pairs angles-on-a-line-and-at-a-point lines-and-angles angoli@it:prima-media rectas-y-angulos vinklar@se:7 vinkler@no:8,dk:7 katy dogrularin-olusturdugu-acilar geometry-of-straight-lines@za:7 angles-in-composite-figures geometric-figures@cn:7 equations-with-angles-and-triangles
PA angle-relationships-parallel-lines angle-relationships-and-parallel-lines angles-and-parallel-lines parallel-lines-and-transversals parallel-and-intersecting-lines intersecting-and-parallel-lines parallel-lines@tw,th points-lines-planes-and-angles winkel-an-geradenkreuzungen angulos-e-retas-paralelas angulos-entre-rectas angles-et-parallelisme rette-parallele-e-perpendicolari rette-perpendicolari-e-parallele paralel-dogrular-ve-kesen garis-dan-sudut goc-va-duong-thang-song-song geometry-of-straight-lines
PT parallel-lines-and-polygons angles-in-parallel-lines-and-polygons angle-properties
TS triangle-angle-theorems triangle-properties angle-sum-of-triangles-and-polygons angles-in-triangles-and-polygons angles-triangles-and-quadrilaterals triangles-and-congruence triangles-and-polygons interior-and-exterior-angles-of-polygons angle-sums-of-triangles-and-quadrilaterals triangle-and-quadrilateral-properties polygon-angle-sums polygons@kr:7 winkelsummen-in-dreiecken-und-vielecken dreiecke-und-vierecke triangles-et-quadrilateres triangulos@br triangulos-y-cuadrilateros@es:4,ar:4-grado,mx poligonos-e-angulos-internos triangoli trojkaty-i-czworokaty ucgen-ve-dortgende-acilar vinklar-och-polygoner vinkler-og-polygoner sudut-dan-segitiga quan-he-giua-cac-yeu-to-trong-tam-giac tam-giac-bang-nhau triangles-and-quadrilaterals
TI isosceles-triangles triangles tam-giac-can-duong-trung-truc
# symmetry
SY 2d-shapes-and-symmetry@ca-on:2 line-symmetry@us:4,ca-ab,ca-bc,my,ph,sg,tw:5 lines-of-symmetry symmetry axial-symmetry@cn:4 shapes-and-symmetry@th:3,ng:3 symmetrical-designs fun-with-symmetry the-surajkund-fair achsensymmetrie achsen-und-punktsymmetrie symetrie-axiale@fr:ce2,fr:cm1,fr:cm2,be-fr:p3,be-fr:p4,be-fr:p5 simetria-y-coordenadas orientacion-y-simetria simmetria-e-percorsi@it:classe-terza simetria-de-reflexao symmetri@se:2,se:3,se:4,se:5,no:3,no:4,no:5,no:6,dk:3,dk:4,dk:5 symetrie simetri@tr:2,tr:3,tr:4 hinh-co-truc-doi-xung-tam-doi-xung line-and-point-symmetry reflectional-and-rotational-symmetry line-symmetry axial-symmetry
SM coordenadas-y-movimientos@es:5,ar:5-grado trasformazioni-e-piano-cartesiano transformations@za:5 reflection-and-translation reflection-and-glide-reflection single-transformations combinations-of-transformations@ca-ab:6,ca-bc:6 isometrie yansima-donusumu
# moving figures
MV transformations transformation-geometry transformations-on-the-cartesian-plane congruence-and-similarity@us:8 rigid-transformations combinations-of-transformations@ca-ab:7,ca-bc:7 coordinates-and-transformations@uk:6,ie:fifth-class cartesian-plane-and-transformations transformations-and-dilations transformations-and-tessellations tessellations-and-transformations geometric-transformations transformacoes-no-plano-cartesiano transformacoes-geometricas transformacoes-isometricas-e-homotetias movimientos-en-el-plano coordenadas-y-movimientos trasformazioni-isometriche trasformazioni-geometriche geometrik-donusumler transformasi-geometri transformasi-geometri-dan-komposisinya
MT oteleme-donusumu koordinat-duzleminde-oteleme-ve-yansima translations-and-reflections
MO rotation@cn:9 symetrie-centrale
# circles
CC circumference-and-pi circumference@tw circunferencia-y-pi circunferencia-e-comprimento cember-uzunlugu-ve-pi
CA area-of-circles dairenin-ve-daire-diliminin-alani
CI circles-area-and-circumference circles@ca-on:7,ie:first-year,ng:6,uk:8,cn:6,th:6 area-and-circumference-of-circles circumference-and-area-of-circles circles-and-sectors kreisumfang-und-kreisflaeche circunferencia-y-circulo longitud-y-area-del-circulo perimetro-y-area-del-circulo lunghezza-della-circonferenza-e-area-del-cerchio cerchio-e-circonferenza cirkels cirkeln sirkelen kolo-i-okrag lingkaran duong-tron-chu-vi-dien-tich-hinh-tron areas-related-to-circles
# solids and nets
NC nets prisms-and-pyramids@ca-ab:5,ca-bc:5 cuboids-and-cubes solidi@it:classe-terza solides@fr:ce2,be-fr:p3 solides-et-patrons cuerpos-geometricos@es:4,ar:4-grado figuras-espaciais-e-planificacoes geometrik-cisimlerin-acinimlari wuerfel-und-quader kubus-dan-balok solids@tw:5 circles-and-nets prismas-y-piramides 3d-objects@za:6,za:7 2d-and-3d-shapes@th:matthayom-1,th
NB surface-area-nets surface-area-and-volume surface-area-and-volume-of-cuboids volume-and-surface-area views-and-nets 3d-objects-views-and-nets surface-area lateral-and-total-surface-area surface-area-of-prisms-and-cylinders surface-area-and-volume-of-prisms-and-cylinders volume-and-surface-area-of-prisms volume-and-surface-area-of-prisms-and-cylinders surface-areas-and-volumes surface-area-and-volume-of-solids volume-of-prisms-and-cylinders@tw volumen-und-oberflaeche-von-quadern prismen dien-tich-the-tich-hinh-hop-chu-nhat-hinh-lap-phuong luas-permukaan-dan-volume-kubus-dan-balok dikdortgenler-prizmasinin-yuzey-alani cisimlerin-yuzey-acinimlari areas-de-superficies begransningsarea overflateareal overfladeareal poliedri-prismi-e-piramidi solidi-e-volume areas-y-volumenes-de-cuerpos cuerpos-y-volumen prostopadloscian-i-szescian graniastoslupy graniastoslupy-objetosc-i-pole prisma-dan-limas prisms-and-cylinders 3d-objects@za:8 hinh-hop-chu-nhat-lang-tru-dung
# volume
VB volume@us:5,ng:6,br:5-ano,tw:4 volume-fractional-edges volume-of-cubes-and-cuboids volume-of-rectangular-prisms volume-de-blocos-retangulares volume-and-capacity@ng:5,th:5,ca-bc:6,ca-ab:6 capacity-and-volume@za:6 dikdortgenler-prizmasinin-hacmi perimeter-area-and-volume-problems inhoud-en-ruimtefiguren the-tich-don-vi-do-the-tich volumes@fr:6e,be-fr:p6 volumen@mx:5-primaria,mx:6-primaria bangun-ruang-dan-volume
VT volume-of-prisms
VP prizma-ve-silindir volume-of-prisms-and-cylinders volume-of-cylinders volume-of-prisms-and-pyramids volume-and-capacity@au:8,nz:9 inhoud-van-prisma-en-cilinder volume-de-prismas-e-cilindros volume-e-capacidade silindirin-yuzey-alani-ve-hacmi zylinder prisma-och-cylinder prisme-og-cylinder prisme-og-sylinder volumes-et-conversions solids-and-volume composite-area-and-volume prismas-e-piramides@br:2-serie
VC stereometria volume-of-cones-and-spheres volume-of-cylinders-cones-and-spheres volume-of-cylinders-cones-spheres volume-of-prisms-cylinders-cones-and-spheres volume-of-pyramids volume-of-solids volume@us-tx cylinders-and-cones pyramide-und-kegel pyramides-et-cones pyramids-cones-and-spheres pyramid-kon-och-klot pyramide-kegle-og-kugle pyramide-kjegle-og-kule piramit-koni-ve-kure cilindros-cones-e-esferas volumen-de-prismas-piramides-y-cilindros esfera-cono-y-cilindro solidi-di-rotazione volumes@fr:3e,be-fr:s3 volumes-e-principio-de-cavalieri area-and-volume-of-solids volume-and-surface-area-of-composite-objects
# Pythagorean theorem
PY trojkaty-szczegolne pythagoras-theorem pythagorean-theorem pythagoras-in-figuren-und-koerpern pythagoras-saetning pythagoras-sats satz-des-pythagoras stelling-van-pythagoras theoreme-de-pythagore reciproque-et-contraposee-de-pythagore teorema-de-pitagoras teorema-di-pitagora applicazioni-del-teorema-di-pitagora teorema-pythagoras theorem-of-pythagoras the-baudhayana-pythagoras-theorem twierdzenie-pitagorasa pisagor-bagintisi dinh-li-pythagore pythagorean-theorem-and-special-right-triangles pitagoras-congruencia-y-semejanza equivalenza-e-teoremi-di-euclide-e-pitagora
PD odcinki-w-ukladzie-wspolrzednych geometria-analityczna iki-nokta-arasi-uzaklik distance-on-coordinate-plane distance-on-the-coordinate-plane distance-formula distance-and-midpoint-formulas distance-slope-and-midpoint-formulas midpoint-and-length-of-a-line-segment distance-and-internal-division gradient-midpoint-and-distance
# similarity
SC enlargement-and-reduction dilations dilations-and-similar-figures dilations-and-similarity dilatasi dimensional-change area-and-volume-of-similar-figures area-and-volume-of-similar-shapes agrandissements-reductions-et-echelles ampliacao-e-reducao transformations-enlargements-and-reductions scale-models-and-similarity similar-shapes-and-scale-diagrams
SI similar-figures similar-shapes similarity similarity-and-congruence similarity-and-enlargement similar-and-congruent-triangles congruence-and-similarity congruence-and-similarity-proofs congruent-and-similar-triangles triangles-congruence-and-similarity aehnlichkeit-und-zentrische-streckung semejanza semejanza-y-teorema-de-tales semelhanca-de-triangulos similitudine-e-talete similitudine-e-teorema-di-talete gelijkvormigheid likformighet formlikhet benzerlik benzer-ucgenler-olusturma eslik-ve-benzerlik-kosullari eslik-ve-benzerlik-problemleri kesebangunan tam-giac-dong-dang congruencia-y-semejanza-de-triangulos podobienstwo-i-twierdzenie-talesa euclidean-geometry-proportionality-and-similarity
TH similar-triangles similar-triangles-and-proportionality strahlensaetze theoreme-de-thales dinh-li-thales-duong-trung-binh proportional-segments parallel-lines-and-segment-ratios droite-des-milieux midsegments-and-triangle-centers midsegments-bisectors-and-medians
# circle angles
IN inscribed-angles circle-theorems circle-angles-and-arcs circle-angles-chords-tangents-and-secants angle-properties-of-circles symmetry-properties-of-circles circle-geometry circles@th:matthayom-3,in:9 euclidean-geometry-circle-theorems satz-des-thales katy-w-okregu-i-wielokaty goc-noi-tiep-tu-giac-noi-tiep cemberde-acilar angulos-en-la-circunferencia angulos-na-circunferencia circonferenza-e-poligoni-inscritti sudut-pusat-dan-sudut-keliling
# coordinates and lines through the origin
CO uklad-wspolrzednych coordinate-plane@us-tx:6,cn:7,tw:7 coordinate-plane-four-quadrants cartesian-coordinates-and-graphing cartesian-plane-four-quadrants coordinates-and-graphs dik-koordinat-sistemi assenstelsel coordinate-geometry@in:9 coordenadas-y-graficas plano-cartesiano@mx coordinates-and-transformations@ca-on:5
LI slope proportional-relationships constant-of-proportionality linear-functions@us:8,kr:8,cn:8,tw:8 linear-graphs@ie:first-year,uk:8 linear-graphs-and-gradient coordinates-and-straight-line-graphs graphing-linear-functions graphing-linear-relations slope-and-rate-of-change slope-and-linear-functions graphs-of-linear-functions graphs-of-linear-equations lineare-funktionen fonctions-lineaires-et-affines funciones-lineales piano-cartesiano-e-retta persamaan-garis-lurus ham-so-bac-nhat-va-do-thi dogrusal-fonksiyonlarin-grafikleri egim linear-relations-and-graphs linjara-funktioner lineaire-verbanden funkcja-liniowa lineaere-funktioner lineaere-funksjoner linear-relationships linear-relations@ca-on:9,ca-bc:8,ca-ab:8 graphs-and-linear-relations writing-linear-equations@us-tx:8 forms-of-linear-equations proportional-and-non-proportional-relationships
"""
SUBJ = {"math", "maths", "mathe", "mathematik", "matematica", "matematicas", "matematika", "matematik", "matematikk", "matematyka", "rekenen", "wiskunde", "toan"}
TRIAL = json.load(open(os.path.join(ROOT, "site/worksheets/inc/solved-trial.json")))
TRIAL = set(TRIAL["on"]) | set(TRIAL["off"])
def rules():
    R = {}
    for ln in RULES.splitlines():
        if not ln.strip() or ln[0] == "#": continue
        p, *w = ln.split()
        for x in w:
            s, _, c = x.partition("@"); R.setdefault(s, []).append((p, c.split(",") if c else None))
    return R
R = rules(); USED = set()
def pick(cc, g, slug):
    gs = {g, re.sub(r"^(grade|year|primary|class|klasse|schulstufe|klasa|kelas|lop|prathom|arskurs)-", "", g), re.sub(r"-(primaria|ano|sinif|klasse|trinn)$", "", g)}
    for p, c in R.get(slug, []):
        for x in c or [cc]:
            a, _, b = x.partition(":")
            if a == cc and (not b or b in gs): USED.add((slug, x)); return p
def for_country(cc):
    U, L, lang = {}, {}, LANG[cc]
    for f in sorted(glob.glob(os.path.join(ROOT, "content", cc, "*", "*", "*.json"))):
        s, g, u = f.split(os.sep)[-3:]; u = u[:-5]
        if s not in SUBJ or "/".join((cc, s, g, u)) in TRIAL: continue
        p = pick(cc, g, u)
        if not p or p == "-": continue
        q, l = P[p]
        if lang in PARA2: q = [x for x in q if x != "para:same"]; q = q + ["para:corr"] if len(q) == 2 else q
        if lang in PARA1: q = [{"para:alt": "pairs:vert", "para:same": "pairs:supp"}.get(x, x) for x in q]
        k = "/".join((s, g, u)); U[k] = q; L[k] = l
    return U, L
if __name__ == "__main__":
    n = 0
    for cc in LANG:
        u, l = for_country(cc); n += len(u); print("\n##", cc, len(u)); print("  ".join("%s=%s" % (k.split("/", 1)[1], l[k]) for k in u))
    print(n)
    for ln in RULES.splitlines():
        if ln and ln[0] not in "#-":
            for x in ln.split()[1:]:
                s, _, c = x.partition("@")
                if not any(a == s for a, b in USED): print("unused:", x)
