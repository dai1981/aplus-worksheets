# -*- coding: utf-8 -*-
"""
Language pack: español (Argentina) for the English generators (en_core, en_vocab, en_read).
en_es（España）の文を ar_common.node で voseo・アルゼンチンの語に直し、語の訳は AR で上書きする。
"""
import re
import en_es
import ar_common as A

# T：España → Argentina（node のあとに足す置き換え）
T_POST = [("¿Qué dices?", "¿Qué decís?"), ("Dices que", "Decís que"), ("dices", "decís"), ("Cuentas que", "Contás que"), ("Le preguntas", "Le preguntás"),
          ("Preguntas", "Preguntás"), ("Conoces", "Conocés"), ("Das muchas", "Das muchas"), ("Buscas", "Buscás"), ("Compras un", "Comprás un"),
          ("Llegas", "Llegás"), ("No entendiste y pides", "No entendiste y pedís"), ("la pides", "la pedís"), ("Escribes", "Escribís"), ("prefieres", "preferís"),
          ("vives", "vivís"), ("No entiendes", "No entendés"), ("no te sientes", "no te sentís"), ("estás de acuerdo", "estás de acuerdo"), ("Le pides", "Le pedís"),
          ("ofreces o pides", "ofrecés o pedís"), ("cuando ofreces", "cuando ofrecés"), ("lo que haces", "lo que hacés"), ("hablas de ti", "hablás de vos"),
          ("Repórtalo", "Reportalo"), ("Pásalo", "Pasalo"), ("quieres", "querés"), ("Quieres", "Querés"), ("Necesitas", "Necesitás"), ("tienes", "tenés"),
          ("tomas en", "tomás en"), ("lograste", "lograste"), ("que no conoces", "que no conocés"), ("conoces", "conocés"), ("sabes", "sabés"),
          ("pasaje sencillo", "pasaje de ida"), ("billete de ida", "pasaje de ida"), ("los deberes", "la tarea"), ("(los deberes)", "(la tarea)"),
          ("tú y vosotros", "vos y ustedes"), ("vosotros", "ustedes"), ("y contesta la", "y contestá la"),
          ("la saludas", "la saludás"), ("¿Cómo te llamas?", "¿Cómo te llamás?"), ("cuando hablas de vos", "cuando hablás de vos")]

T = {}
for k, v in en_es.T.items():
    v = A.node(v)
    for a, b in T_POST:
        v = v.replace(a, b)
    T[k] = v

# 語の訳（Argentina）
AR = dict(en_es.ES)
AR.update({
    "pen": "la birome", "board": "el pizarrón", "felt tip": "el marcador", "pencil case": "la cartuchera", "teacher": "el maestro / la maestra",
    "guinea pig": "el cobayo", "stomach": "la panza", "juice": "el jugo", "orange juice": "el jugo de naranja", "potato": "la papa", "cake": "la torta",
    "biscuit": "la galletita", "butter": "la manteca", "strawberry": "la frutilla", "banana": "la banana", "sweets": "las golosinas",
    "T-shirt": "la remera", "jumper": "el pulóver", "jacket": "la campera", "shorts": "el short", "pyjamas": "el piyama", "trainers": "las zapatillas",
    "swimsuit": "la malla", "jeans": "los jeans", "skirt": "la pollera", "hall": "el hall de entrada", "floor": "el piso", "cupboard": "la alacena",
    "wardrobe": "el placard", "fridge": "la heladera", "cooker": "la cocina (artefacto)", "bath": "la bañadera", "living room": "el living",
    "basketball": "el básquet", "bus stop": "la parada del colectivo", "swimming pool": "la pileta", "town hall": "la municipalidad",
    "sports centre": "el club deportivo", "car": "el auto", "bus": "el colectivo", "underground": "el subte", "boat": "el bote", "scooter": "el monopatín",
    "bus driver": "el colectivero / la colectivera", "waiter": "el mozo / la moza", "angry": "enojado", "tidy your room": "ordenar tu cuarto",
    "make your bed": "tender la cama", "have a shower": "bañarse", "do homework": "hacer la tarea", "ticket": "el boleto, el pasaje", "sunglasses": "los anteojos de sol",
    "smartphone": "el celular", "laptop": "la notebook", "selfie": "la selfie", "plaster": "la curita", "receipt": "el ticket", "queue": "la fila",
    "unemployed": "desempleado", "interest rate": "la tasa de interés", "profit": "la ganancia", "work experience": "las pasantías",
    "full-time job": "el trabajo de tiempo completo", "part-time job": "el trabajo de medio tiempo", "screen time": "el tiempo frente a la pantalla",
    "change": "el vuelto", "sale": "las ofertas", "headphones": "los auriculares", "rubbish": "la basura", "chemist’s": "la farmacia",
    "football": "el fútbol", "brown": "marrón", "drums": "la batería (instrumento)", "felt tip pen": "el marcador",
})
AR = {k: v for k, v in AR.items() if k in en_es.ES}

THEME = {k: A.node(v) for k, v in en_es.THEME.items()}
FALSE_FRIENDS = [(A.node(a), b, c, A.node(d).replace("avergonzado, cortado", "avergonzado, con vergüenza")) for a, b, c, d in en_es.FALSE_FRIENDS]
PHRASAL_L1 = {k: A.node(v) for k, v in en_es.PHRASAL_L1.items()}
PHRASAL_L1.update({"turn on": "prender", "check in": "hacer el check-in"})
ERR = en_es.ERR
SIT = en_es.SIT
DIA_FIX = {"I’m from Germany.": "I’m from Argentina."}


class Pack(en_es.Pack):
    FALSE_FRIENDS = FALSE_FRIENDS
    PHRASAL_L1 = PHRASAL_L1
    ERR = ERR
    SIT = SIT
    DIA_FIX = DIA_FIX
    lang = "es"
    T = T

    def t(self, k, **kw):
        s = T[k]
        return s.format(**kw) if kw else s

    def word(self, w):
        return AR.get(w)

    def theme(self, th):
        return THEME[th]


P = Pack()
