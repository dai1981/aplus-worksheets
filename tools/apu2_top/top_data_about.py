# Top and About: what you can learn, and who runs aplus (no 英語漬け.com outside Japanese). Applied at the end of top_data.py
# per language: learn, who, desc_tail, stat, h_exp, exp
N = {
"en": ("Quizzes and worksheets for your school curriculum in maths, science, English, computing, social studies and world languages, plus exam practice such as SAT, AP, GCSE, A level, NAPLAN and state tests. They cover {nk} school curricula in {nc} countries and regions. You can also learn Japanese for JLPT N5–N1 and English for IELTS and TOEFL, look words up in our dictionaries ({jw} Japanese words in 13 languages, {ew} English words in 12 languages), and use free learning games and study tools.",
 "Aplus Inc. in Japan. Over 3 million learners use our learning sites every year.",
 "Over 3 million learners use our sites every year.",
 "learners a year", "Built on years of experience",
 "For many years our team has helped learners with vocabulary quizzes, grammar, reading, AI writing and speaking practice, and tools for schools. Over 3 million learners use our sites every year, and our learning design is based on more than 100 million answered questions. aplus brings the same method to you."),
"de": ("Mathe, Naturwissenschaften, Deutsch, Englisch und Informatik nach dem Lehrplan deines Landes, dazu Übungen fürs Abitur. Außerdem Japanisch für JLPT N5–N1, Englisch für IELTS und TOEFL, Wörterbücher (Japanisch: {jw} Wörter in 13 Sprachen, Englisch: {ew} Wörter in 12 Sprachen) sowie kostenlose Lernspiele und Lernwerkzeuge.",
 "Aplus Inc. aus Japan. Jedes Jahr lernen über 3 Millionen Menschen mit unseren Lernseiten.",
 "Jedes Jahr lernen über 3 Millionen Menschen mit unseren Seiten.",
 "Lernende pro Jahr", "Aus vielen Jahren Erfahrung",
 "Unser Team hilft Lernenden seit vielen Jahren: mit Vokabelquiz, Grammatik, Lesen, KI-Übungen zum Schreiben und Sprechen und Werkzeugen für Schulen. Jedes Jahr lernen über 3 Millionen Menschen mit unseren Seiten, und der Aufbau beruht auf mehr als 100 Millionen beantworteten Fragen. aplus bringt dieselbe Methode zu dir."),
"fr": ("Les maths, les sciences, le français, l’anglais et l’informatique selon le programme de ton pays, avec des entraînements au brevet et au bac. Aussi le japonais pour le JLPT N5–N1, l’anglais pour l’IELTS et le TOEFL, des dictionnaires (japonais : {jw} mots en 13 langues, anglais : {ew} mots en 12 langues), et des jeux et outils d’apprentissage gratuits.",
 "Aplus Inc., au Japon. Plus de 3 millions d’apprenants utilisent nos sites chaque année.",
 "Plus de 3 millions d’apprenants utilisent nos sites chaque année.",
 "apprenants par an", "Fort de longues années d’expérience",
 "Depuis de nombreuses années, notre équipe aide les apprenants avec des quiz de vocabulaire, de la grammaire, de la lecture, des exercices d’écriture et d’oral avec l’IA et des outils pour les écoles. Plus de 3 millions d’apprenants utilisent nos sites chaque année, et notre méthode s’appuie sur plus de 100 millions de réponses. aplus t’apporte la même méthode."),
"it": ("Matematica, scienze, italiano, inglese e informatica secondo il programma del tuo paese, con esercitazioni per INVALSI e Maturità. Poi il giapponese per il JLPT N5–N1, l’inglese per IELTS e TOEFL, i dizionari (giapponese: {jw} parole in 13 lingue, inglese: {ew} parole in 12 lingue) e giochi e strumenti di studio gratuiti.",
 "Aplus Inc., in Giappone. Ogni anno oltre 3 milioni di studenti usano i nostri siti.",
 "Ogni anno oltre 3 milioni di studenti usano i nostri siti.",
 "studenti all’anno", "Con tanti anni di esperienza",
 "Da molti anni il nostro team aiuta chi studia con quiz di vocabolario, grammatica, lettura, esercizi di scrittura e conversazione con l’IA e strumenti per le scuole. Ogni anno oltre 3 milioni di studenti usano i nostri siti, e il nostro metodo si basa su oltre 100 milioni di risposte. aplus porta lo stesso metodo a te."),
"es": ("Matemáticas, ciencias, lengua, inglés y tecnología digital según el currículo de tu país, con práctica para exámenes como la PAU o el EXANI-II. También japonés para el JLPT N5–N1, inglés para IELTS y TOEFL, diccionarios (japonés: {jw} palabras en 13 idiomas, inglés: {ew} palabras en 12 idiomas) y juegos y herramientas de estudio gratis.",
 "Aplus Inc., en Japón. Más de 3 millones de estudiantes usan nuestros sitios cada año.",
 "Más de 3 millones de estudiantes usan nuestros sitios cada año.",
 "estudiantes al año", "Con muchos años de experiencia",
 "Desde hace muchos años, nuestro equipo ayuda a estudiantes con quizzes de vocabulario, gramática, lectura, práctica de escritura y conversación con IA y herramientas para escuelas. Más de 3 millones de estudiantes usan nuestros sitios cada año, y nuestro método se basa en más de 100 millones de respuestas. aplus te trae el mismo método."),
"pt": ("Matemática, ciências, português, inglês e computação de acordo com o currículo do seu país, com treino para o ENEM. Também japonês para o JLPT N5–N1, inglês para IELTS e TOEFL, dicionários (japonês: {jw} palavras em 13 idiomas, inglês: {ew} palavras em 12 idiomas) e jogos e ferramentas de estudo grátis.",
 "A Aplus Inc., no Japão. Mais de 3 milhões de estudantes usam nossos sites todo ano.",
 "Mais de 3 milhões de estudantes usam nossos sites todo ano.",
 "estudantes por ano", "Com muitos anos de experiência",
 "Há muitos anos nossa equipe ajuda estudantes com quizzes de vocabulário, gramática, leitura, prática de escrita e conversação com IA e ferramentas para escolas. Mais de 3 milhões de estudantes usam nossos sites todo ano, e o método se baseia em mais de 100 milhões de respostas. O aplus leva o mesmo método até você."),
"tr": ("Ülkenin öğretim programına göre matematik, fen bilimleri, Türkçe, İngilizce ve bilişim; LGS ve YKS için deneme soruları. Ayrıca JLPT N5–N1 için Japonca, IELTS ve TOEFL için İngilizce, sözlükler (Japonca: 13 dilde {jw} kelime, İngilizce: 12 dilde {ew} kelime) ve ücretsiz öğrenme oyunları ile araçlar.",
 "Japonya’daki Aplus Inc. Sitelerimizi her yıl 3 milyondan fazla kişi kullanıyor.",
 "Sitelerimizi her yıl 3 milyondan fazla kişi kullanıyor.",
 "yıllık kullanıcı", "Uzun yılların deneyimiyle",
 "Ekibimiz yıllardır öğrencilere kelime testleri, dil bilgisi, okuma, yapay zekâ ile yazma ve konuşma alıştırmaları ve okullar için araçlarla yardım ediyor. Sitelerimizi her yıl 3 milyondan fazla kişi kullanıyor ve yöntemimiz 100 milyondan fazla cevaplanmış soruya dayanıyor. aplus aynı yöntemi sana getiriyor."),
"vi": ("Toán, khoa học, tiếng Việt, tiếng Anh và tin học theo Chương trình GDPT 2018 từ lớp 1 đến lớp 12, cùng đề luyện thi vào lớp 10 và thi tốt nghiệp THPT. Ngoài ra còn tiếng Nhật cho JLPT N5–N1, tiếng Anh cho IELTS, TOEFL, từ điển (tiếng Nhật {jw} từ, tiếng Anh {ew} từ) và trò chơi, công cụ học tập miễn phí.",
 "Aplus Inc. ở Nhật Bản. Mỗi năm có hơn 3 triệu người học trên các trang của chúng tôi.",
 "Mỗi năm có hơn 3 triệu người học trên các trang của chúng tôi.",
 "người học mỗi năm", "Ra đời từ nhiều năm kinh nghiệm",
 "Nhiều năm qua, đội ngũ của chúng tôi đã giúp người học với quiz từ vựng, ngữ pháp, đọc hiểu, luyện viết và nói với AI, và công cụ cho trường học. Mỗi năm có hơn 3 triệu người học trên các trang của chúng tôi, và cách học được thiết kế dựa trên hơn 100 triệu câu trả lời. aplus mang phương pháp đó đến với bạn."),
"id": ("Matematika, IPA, bahasa Indonesia, bahasa Inggris dan informatika sesuai kurikulum negaramu, dengan latihan UTBK-SNBT dan TKA. Juga bahasa Jepang untuk JLPT N5–N1, bahasa Inggris untuk IELTS dan TOEFL, kamus (bahasa Jepang: {jw} kata dalam 13 bahasa, bahasa Inggris: {ew} kata dalam 12 bahasa), serta permainan dan alat belajar gratis.",
 "Aplus Inc. di Jepang. Situs belajar kami dipakai lebih dari 3 juta orang setiap tahun.",
 "Situs kami dipakai lebih dari 3 juta orang setiap tahun.",
 "pelajar per tahun", "Dibangun dari pengalaman bertahun-tahun",
 "Selama bertahun-tahun, tim kami membantu pelajar dengan kuis kosakata, tata bahasa, membaca, latihan menulis dan berbicara dengan AI, serta alat untuk sekolah. Situs kami dipakai lebih dari 3 juta orang setiap tahun, dan desain belajarnya berdasarkan lebih dari 100 juta jawaban. aplus membawa metode yang sama untukmu."),
"zh": ("符合课程标准的数学、科学、语文、英语和信息科技，以及用中文学习的日语（JLPT N5–N1）和英语（IELTS、TOEFL）。还有词典（日语 13 种语言、{jw}词；英语 12 种语言、{ew}词）和免费的学习游戏、学习工具。",
 "日本的 Aplus Inc.。我们的学习网站每年有 300 多万人使用。",
 "我们的网站每年有 300 多万人使用。",
 "年度学习者", "源自多年的经验",
 "多年来，我们的团队通过词汇测验、语法、阅读、AI 写作与口语练习以及学校管理工具，帮助学习者学习。我们的网站每年有 300 多万人使用，学习设计基于超过1亿次作答数据。aplus 把同样的方法带给你。"),
"tw": ("符合課綱的數學、自然科學、國語文、英語和資訊科技，以及用中文學習的英語（IELTS、TOEFL）和日語。還有詞典（日語 13 種語言、{jw} 個詞；英語 12 種語言、{ew} 個詞）和免費的學習遊戲、學習工具。",
 "日本的 Aplus Inc.。我們的學習網站每年有 300 多萬人使用。",
 "我們的網站每年有 300 多萬人使用。",
 "年度學習者", "源自多年的經驗",
 "多年來，我們的團隊透過詞彙測驗、語法、閱讀、AI 寫作與口語練習以及學校管理工具，幫助學習者學習。我們的網站每年有 300 多萬人使用，學習設計基於超過1億次作答資料。aplus 把同樣的方法帶給你。"),
"ko": ("교육과정에 맞춘 수학·과학·국어·영어·정보와 수능 대비 문제, 한국어로 배우는 일본어(JLPT N5–N1)와 영어(IELTS, TOEFL)입니다. 사전(일본어 13개 언어 {jw}개, 영어 12개 언어 {ew}개 단어)과 무료 학습 게임·학습 도구도 있습니다.",
 "일본의 Aplus Inc.입니다. 해마다 300만 명 넘는 학습자가 저희 학습 사이트를 이용합니다.",
 "해마다 300만 명 넘는 학습자가 저희 사이트를 이용합니다.",
 "연간 학습자", "오랜 경험에서 탄생",
 "저희 팀은 오랫동안 단어 퀴즈, 문법, 독해, AI 쓰기·말하기 연습, 학교용 학습 관리로 학습자를 도왔습니다. 해마다 300만 명 넘는 학습자가 저희 사이트를 이용하며, 학습 설계는 1억 건이 넘는 답안 데이터를 바탕으로 합니다. aplus는 같은 방법을 여러분에게 전합니다."),
"sv": ("Matematik, NO, svenska, engelska och programmering enligt läroplanen i ditt land. Dessutom japanska för JLPT N5–N1, engelska för IELTS och TOEFL, ordböcker (japanska: {jw} ord på 13 språk, engelska: {ew} ord på 12 språk) och gratis lärspel och studieverktyg.",
 "Aplus Inc. i Japan. Över 3 miljoner elever använder våra webbplatser varje år.",
 "Över 3 miljoner elever använder våra webbplatser varje år.",
 "elever per år", "Byggt på många års erfarenhet",
 "Vårt team har i många år hjälpt elever med ordförrådstester, grammatik, läsning, skriv- och talövningar med AI och verktyg för skolor. Över 3 miljoner elever använder våra webbplatser varje år, och metoden bygger på över 100 miljoner besvarade frågor. aplus ger dig samma metod."),
"nb": ("Matematikk, naturfag, norsk, engelsk og programmering etter læreplanen i landet ditt. I tillegg japansk for JLPT N5–N1, engelsk for IELTS og TOEFL, ordbøker (japansk: {jw} ord på 13 språk, engelsk: {ew} ord på 12 språk) og gratis læringsspill og studieverktøy.",
 "Aplus Inc. i Japan. Over 3 millioner elever bruker nettstedene våre hvert år.",
 "Over 3 millioner elever bruker nettstedene våre hvert år.",
 "elever i året", "Bygget på mange års erfaring",
 "Teamet vårt har i mange år hjulpet elever med ordforrådsprøver, grammatikk, lesing, skrive- og taleøvelser med KI og verktøy for skoler. Over 3 millioner elever bruker nettstedene våre hvert år, og metoden bygger på over 100 millioner besvarte spørsmål. aplus gir deg den samme metoden."),
"da": ("Matematik, naturfag, dansk, engelsk og programmering efter læreplanen i dit land. Desuden japansk til JLPT N5–N1, engelsk til IELTS og TOEFL, ordbøger (japansk: {jw} ord på 13 sprog, engelsk: {ew} ord på 12 sprog) og gratis læringsspil og studieværktøjer.",
 "Aplus Inc. i Japan. Over 3 millioner elever bruger vores sites hvert år.",
 "Over 3 millioner elever bruger vores sites hvert år.",
 "elever om året", "Bygget på mange års erfaring",
 "Vores hold har i mange år hjulpet elever med ordforrådsprøver, grammatik, læsning, skrive- og taleøvelser med AI og værktøjer til skoler. Over 3 millioner elever bruger vores sites hvert år, og metoden bygger på over 100 millioner besvarede spørgsmål. aplus giver dig den samme metode."),
"nl": ("Rekenen en wiskunde, natuur en techniek, Nederlands, Engels en informatica volgens het leerplan van jouw land, met oefening voor het eindexamen. Ook Japans voor JLPT N5–N1, Engels voor IELTS en TOEFL, woordenboeken (Japans: {jw} woorden in 13 talen, Engels: {ew} woorden in 12 talen) en gratis leerspellen en leertools.",
 "Aplus Inc. in Japan. Elk jaar gebruiken meer dan 3 miljoen leerlingen onze leersites.",
 "Elk jaar gebruiken meer dan 3 miljoen leerlingen onze sites.",
 "leerlingen per jaar", "Gebouwd op jarenlange ervaring",
 "Ons team helpt leerlingen al vele jaren met woordenschatquizzen, grammatica, lezen, schrijf- en spreekoefeningen met AI en hulpmiddelen voor scholen. Elk jaar gebruiken meer dan 3 miljoen leerlingen onze sites, en de aanpak is gebaseerd op meer dan 100 miljoen beantwoorde vragen. aplus brengt dezelfde aanpak naar jou."),
"pl": ("Matematyki, przyrody, polskiego, angielskiego i informatyki zgodnie z programem nauczania twojego kraju, z zadaniami do egzaminu ósmoklasisty i matury. Do tego japońskiego do JLPT N5–N1, angielskiego do IELTS i TOEFL, słowników (japoński: {jw} słów w 13 językach, angielski: {ew} słów w 12 językach) oraz darmowych gier i narzędzi do nauki.",
 "Aplus Inc. z Japonii. Z naszych stron korzysta co roku ponad 3 miliony uczniów.",
 "Z naszych stron korzysta co roku ponad 3 miliony uczniów.",
 "uczniów rocznie", "Na wieloletnim doświadczeniu",
 "Nasz zespół od wielu lat pomaga uczniom: quizy ze słownictwa, gramatyka, czytanie, ćwiczenia z pisania i mówienia z AI oraz narzędzia dla szkół. Z naszych stron korzysta co roku ponad 3 miliony uczniów, a metoda opiera się na ponad 100 milionach rozwiązanych zadań. aplus daje ci tę samą metodę."),
"th": ("คณิตศาสตร์ วิทยาศาสตร์ ภาษาไทย ภาษาอังกฤษ และวิทยาการคำนวณตามหลักสูตรแกนกลางฯ ตั้งแต่ ป.1 ถึง ม.6 ภาษาญี่ปุ่นสำหรับ JLPT N5–N1 ภาษาอังกฤษสำหรับ IELTS และ TOEFL พจนานุกรมภาษาญี่ปุ่น {jw} คำ อธิบายเป็นภาษาไทย รวมถึงเกมและเครื่องมือการเรียนฟรี",
 "Aplus Inc. จากประเทศญี่ปุ่น เว็บไซต์การเรียนของเรามีผู้ใช้มากกว่า 3 ล้านคนต่อปี",
 "เว็บไซต์ของเรามีผู้ใช้มากกว่า 3 ล้านคนต่อปี",
 "ผู้เรียนต่อปี", "สร้างจากประสบการณ์หลายปี",
 "ทีมของเราช่วยผู้เรียนมาหลายปี ทั้งแบบทดสอบคำศัพท์ ไวยากรณ์ การอ่าน การฝึกเขียนและพูดด้วย AI และเครื่องมือสำหรับโรงเรียน เว็บไซต์ของเรามีผู้ใช้มากกว่า 3 ล้านคนต่อปี และวิธีเรียนมาจากข้อมูลการตอบคำถามมากกว่า 100 ล้านข้อ aplus นำวิธีเดียวกันนี้มาให้คุณ"),
}
N["es-es"] = (N["es"][0].replace(" o el EXANI-II", ""),) + N["es"][1:]
N["es-mx"] = (N["es"][0].replace("la PAU o el EXANI-II", "el EXANI-II"),) + N["es"][1:]
N["es-ar"] = (N["es"][0].replace(", con práctica para exámenes como la PAU o el EXANI-II", ""),) + N["es"][1:]
N["es"] = (N["es"][0].replace("la PAU o el EXANI-II", "la PAU, el EXANI-II o el ENEM").replace("la PAU, el EXANI-II o el ENEM", "la PAU o el EXANI-II"),) + N["es"][1:]


def apply(T, A):
    import re
    for L, (learn, who, tail, stat, hexp, exp) in N.items():
        if L in T and "faq" in T[L]:
            f = list(T[L]["faq"])
            f[1] = (f[1][0], learn)
            f = [(q, who) if "英語漬け" in a else (q, a) for q, a in f]
            T[L]["faq"] = f
        if L in A and L == L.split("-")[0]:
            a = A[L]
            if "desc" in a:
                d = a["desc"].replace(" เป็นฉบับนานาชาติของ 英語漬け.com", "")
                d = re.sub(r"[ ]?(?:[^.。]|\.com)*英語漬け\.com(?:[^.。]|\.com)*[.。]", "", d).strip()
                a["desc"] = d + ("" if L in ("zh", "tw") else " ") + tail
            if "stats" in a:
                a["stats"] = [(n, stat) if "英語漬け" in l else (n, l) for n, l in a["stats"]]
            a["h_exp"], a["exp"] = hexp, exp
            if "op" in a:
                a["op"] = [r for r in a["op"] if "英語漬け" not in r[1]]
