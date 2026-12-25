# -*- coding: utf-8 -*-
"""catalog.json: computing subjects (UK Computing, US Computer Science) and the grades that exist in content/. Same result every run.
  python3 cs_catalog.py"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "..", "content", "catalog.json")

SUBJ = {
    ("uk", "computing"): {"name": "Computing", "sort": 3,
                          "intro": "Short lessons, 100 practice questions per topic and printable A4 worksheets with answers, following the National Curriculum in England computing programmes of study from Year 1, GCSE Computer Science (Year 10–11) and A level Computer Science (Year 12–13). Algorithms, programming, binary, networks, online safety and more."},
    ("us", "computer-science"): {"name": "Computer Science", "sort": 3,
                                 "intro": "Short lessons, 100 practice questions per topic and printable worksheets with answer keys, aligned to the CSTA K–12 Computer Science Standards, with AP Computer Science Principles and AP Computer Science A practice for high school."},
    ("us-tx", "computer-science"): {"name": "Computer Science", "sort": 3,
                                    "intro": "Texas computer science and technology applications worksheets with answers from Kindergarten to high school, aligned to the Technology Applications TEKS (K–8, adopted 2022) and the high school computer science TEKS (Fundamentals of Computer Science, AP Computer Science Principles and AP Computer Science A): a short lesson, 100 practice questions and a printable worksheet for every topic. Computational thinking, block coding and Python, data and binary, computers and networks, digital citizenship and cybersecurity."},
    ("ca-bc", "computer-science"): {"name": "Computer Science", "sort": 3,
                                    "intro": "British Columbia computer science worksheets with answers for Grades 6 to 12: the ADST Computational Thinking, Computers and Communications Devices and Digital Literacy modules, Computer Studies 10, and Computer Science 11 and 12. Each topic has a short lesson, 100 practice questions and a printable worksheet: algorithms and visual programming, Python, binary and data, hardware and networks, data structures, recursion and Big-O, digital citizenship and B.C. privacy law."},
    ("tw", "informatics"): {"name": "資訊科技", "sort": 4,
                            "intro": "國中七年級到高中的資訊科技練習題（附答案）：每個單元有簡短講解、100 題線上練習（立即批改、附詳解）和 A4 可列印的學習單。依十二年國教課綱（108 課綱）科技領域「資訊科技」的學習內容編排：運算思維與演算法、Python 程式設計、資料表示與處理、電腦系統與網路、資訊安全、個資與著作權，以及人工智慧。"},
    ("cn", "informatics"): {"name": "信息科技", "sort": 4,
                            "intro": "小学三年级到高中的信息科技练习题（附答案）：每个单元有简短讲解、100 道在线练习（即时批改、附详解）和可打印的 A4 练习单。依据义务教育信息科技课程标准（2022年版）第二至第四学段和普通高中信息技术课程标准（必修）编排：计算思维与算法、Python 编程、数据与编码、计算机系统与网络、物联网、信息安全、个人信息保护与著作权，以及人工智能。"},
    ("pl", "informatyka"): {"name": "Informatyka", "sort": 4,
                            "intro": "Karty pracy z informatyki z odpowiedziami dla klas 4–8 szkoły podstawowej i klas 1–3 liceum (zakres podstawowy), zgodne z podstawą programową: do każdego tematu krótkie wyjaśnienie, 100 zadań online z natychmiastową odpowiedzią i karta pracy A4 do wydruku. Myślenie komputacyjne i programowanie w Pythonie, reprezentacja danych, sprzęt i sieci, arkusz kalkulacyjny i bazy danych, bezpieczeństwo, prawo autorskie i RODO oraz sztuczna inteligencja."},
    ("be-vl", "informatica"): {"name": "Informatica", "sort": 4,
                               "intro": "Werkbladen informatica met oplossingen voor het 1ste tot en met het 4de jaar secundair (eindtermen digitale competentie en mediawijsheid): bij elk onderwerp een korte uitleg, 100 oefenvragen met directe feedback en een werkblad om af te drukken. Computationeel denken en programmeren in Python, data en binaire getallen, hardware en netwerken, spreadsheets en databases, privacy, cyberveiligheid en artificiële intelligentie."},
    ("be-fr", "informatique"): {"name": "Informatique", "sort": 4,
                                "intro": "Fiches d’informatique avec corrigés de la 6e primaire à la 6e secondaire : pour chaque chapitre, une leçon courte, 100 exercices corrigés en ligne et une fiche à imprimer (A4). Scratch et algorithmique, compétences numériques, Internet et le Web, les données, Python, la représentation des données, les algorithmes, les structures de données, les bases de données, les réseaux et la sécurité."},
    ("sg", "computer-science"): {"name": "Computing", "sort": 4,
                                 "intro": "Singapore G3 Computing (SEC syllabus K349, formerly O-Level 7155) for Secondary 3 and Secondary 4 with answers: a quiz, a clear lesson and a printable A4 worksheet for every topic. Binary, hexadecimal and two’s complement, logic gates and Boolean laws, spreadsheets, Python programming and algorithms, home networks and error detection, security, intellectual property, artificial intelligence and online falsehoods."},
    ("ph", "computer-science"): {"name": "ICT", "sort": 4,
                                 "intro": "Philippine senior high school ICT worksheets with answers, based on the ICT Support and Computer Programming Technologies electives of the DepEd Strengthened SHS curriculum: a short lesson, 100 practice questions and a printable worksheet for every topic. Grade 11 Computer Programming (Java) and Grade 12 Computer Systems Servicing: computer assembly and tools, operating systems, network cabling and IP configuration, servers and services, troubleshooting and maintenance, network security and Philippine ICT laws."},
    ("za", "computer-science"): {"name": "Computer Applications Technology", "sort": 4,
                                 "intro": "South African Computer Applications Technology (CAT) worksheets for Grades 10 to 12 with answers, following CAPS: a short lesson, 100 practice questions and a printable A4 worksheet for every topic. Hardware, software and storage, networks and the internet, e-mail and data costs, spreadsheets and databases, HTML, information management, emerging technologies, e-commerce, cyber security and South African ICT law."},
    ("za", "coding-and-robotics"): {"name": "Coding and Robotics", "sort": 5,
                                    "intro": "South African Coding and Robotics worksheets for the Senior Phase (Grades 7 to 9) with answers: a short lesson, 100 practice questions and a printable A4 worksheet for every topic. Computational thinking, algorithms and flowcharts, coding in Python, binary and data, logic gates, hardware and the CPU, networks and the internet, HTML, spreadsheets, databases, online safety, cyber security and South African ICT law."},
    ("ng", "computer-science"): {"name": "Digital Technologies", "sort": 4,
                                 "intro": "Nigerian Digital Technologies worksheets for JSS 1 to SSS 3 with answers, following the NERDC revised curriculum (Digital Technologies is a core subject in junior and senior secondary school): a short lesson, 100 practice questions and a printable A4 worksheet for every topic. Computational thinking and Python programming, binary and data representation, hardware and networks, the internet, spreadsheets and databases, artificial intelligence and emerging technologies, e-commerce, cyber security and Nigerian ICT law."},
    ("vn", "tin-hoc"): {"name": "Tin học", "sort": 4,
                        "intro": "Phiếu bài tập Tin học có đáp án từ lớp 3 đến lớp 12 theo Chương trình GDPT 2018: mỗi bài có phần hướng dẫn ngắn, 100 câu trắc nghiệm có lời giải ngay và phiếu in khổ A4. Thông tin và dữ liệu, máy tính và mạng, tìm kiếm trên Internet, an toàn và đạo đức trong môi trường số, bảng tính, lập trình khối lệnh và Python, thuật toán tìm kiếm và sắp xếp, hệ nhị phân, thiết kế web, cơ sở dữ liệu và trí tuệ nhân tạo."},
    ("th", "computing"): {"name": "วิทยาการคำนวณ", "sort": 4,
                          "intro": "แบบฝึกหัดวิทยาการคำนวณพร้อมเฉลย ชั้น ป.4 ถึง ม.6 ตามหลักสูตรแกนกลางฯ ฉบับปรับปรุง พ.ศ. 2560 (มาตรฐาน ว 4.2): แต่ละเรื่องมีคำอธิบายสั้น ๆ แบบฝึกหัด 100 ข้อพร้อมเฉลยทันที และใบงานพิมพ์ขนาด A4 แนวคิดเชิงคำนวณ อัลกอริทึม การเขียนโปรแกรมด้วยบล็อกและ Python ข้อมูลและเลขฐานสอง ตารางทำงาน เครือข่ายและ IoT ความปลอดภัย กฎหมาย และปัญญาประดิษฐ์"},
    ("se", "programmering"): {"name": "Programmering", "sort": 4,
                              "intro": "Arbetsblad i programmering med facit för årskurs 7–9 (Lgr22, algoritmer och programmering i matematik och teknik) och för gymnasiets Programmering nivå 1 och 2 (Gy25): till varje område en kort genomgång, 100 övningsfrågor med direkt rättning och ett arbetsblad att skriva ut (A4). Datalogiskt tänkande och programmering i Python, binära tal, datorer och nätverk, kalkylblad, integritet och källkritik, algoritmer och datastrukturer, klasser och objekt och undantagshantering."},
    ("nl", "informatica"): {"name": "Informatica", "sort": 4,
                            "intro": "Werkbladen informatica met antwoorden voor klas 1 tot en met 3 (conceptkerndoelen digitale geletterdheid) en klas 4 havo/vwo (examenprogramma informatica): bij elk onderwerp een korte uitleg, 100 oefenvragen met directe feedback en een werkblad om te printen. Computational thinking en programmeren in Python, data en binaire getallen, hardware en netwerken, spreadsheets en databases, privacy, cyberveiligheid en kunstmatige intelligentie."},
    ("ch", "informatik"): {"name": "Informatik", "sort": 4,
                           "intro": "Informatik-Arbeitsblätter mit Lösungen für Medien und Informatik in der 5. bis 9. Klasse (Lehrplan 21) und für das Gymnasium: zu jedem Thema eine kurze Erklärung, 100 Übungsaufgaben mit sofortiger Rückmeldung und ein Arbeitsblatt zum Ausdrucken (A4). Datenstrukturen, Algorithmen und Programmieren mit Python, Informatiksysteme, Netzwerke, Datenbanken, Verschlüsselung, Datenschutz und das Leben in der Mediengesellschaft."},
    ("de", "informatik"): {"name": "Informatik", "sort": 4,
                           "intro": "Informatik-Arbeitsblätter für Klasse 5 bis 13 mit Lösungen: zu jedem Thema eine kurze Erklärung, 100 Übungsaufgaben mit sofortiger Rückmeldung und ein Arbeitsblatt zum Ausdrucken (A4). Passend zu den Bildungsstandards Informatik der Gesellschaft für Informatik (Sekundarstufe I und II): Algorithmen, Programmieren mit Python, Binärzahlen, Netzwerke, Datenbanken, Verschlüsselung und Informatik und Gesellschaft."},
    ("in", "computer-science"): {"name": "Computer Science", "sort": 3,
                                 "intro": "CBSE worksheets with answers for Computer Applications (165) in Class 9 and Class 10 and Computer Science (083) in Class 11 and Class 12: a short lesson, 100 practice questions and a printable A4 worksheet for every chapter. Computer basics, cyber safety, spreadsheets, networking, HTML, cyber ethics, Python programming, Boolean logic, files, computer networks and SQL."},
    ("fr", "informatique"): {"name": "Informatique", "sort": 4,
                             "intro": "Fiches d’informatique avec corrigés, du collège au lycée : algorithmique et programmation avec Scratch et Python et compétences numériques de la 6e à la 3e, SNT en seconde et spécialité NSI en première et en terminale. Pour chaque chapitre, une leçon courte, 100 exercices corrigés en ligne et une fiche à imprimer (A4). Internet, le Web, les données, Python, la représentation des données, les algorithmes, les structures de données, les bases de données et les réseaux."},
    ("it", "informatica"): {"name": "Informatica", "sort": 4,
                            "intro": "Schede di informatica per il liceo scientifico, opzione scienze applicate, con soluzioni: per ogni argomento una lezione breve, 100 esercizi corretti online e una scheda da stampare (A4). Architettura del computer, codifica dei dati, algoritmi e programmazione in Python, foglio elettronico, Internet e reti, basi di dati e SQL, calcolo numerico, teoria della computazione e sicurezza."},
    ("ca-on", "computer-science"): {"name": "Computer Studies", "sort": 3,
                                    "intro": "Ontario computer studies worksheets with answers for Grades 10 to 12 (ICD2O, ICS3U and ICS4U): a short lesson, 100 practice questions and a printable worksheet for every topic. Computational thinking, Python programming, data representation, computer hardware and software, networks, algorithms and data structures, and the law and ethics of digital technology."},
    ("br", "computacao"): {"name": "Computação", "sort": 4,
                           "intro": "Atividades de computação com gabarito do 1º ano do Ensino Fundamental à 3ª série do Ensino Médio, de acordo com a BNCC Computação: para cada conteúdo, uma aula curta, 100 exercícios corrigidos na hora e uma atividade para imprimir (A4). Pensamento computacional e programação em Python, dados e algoritmos, redes e internet, segurança e criptografia, inteligência artificial e cultura digital."},
    ("kr", "informatics"): {"name": "정보", "sort": 4,
                            "intro": "초등 5·6학년 실과의 소프트웨어·인공지능 교육부터 중학교 정보, 고등학교 정보와 선택 과목(인공지능 기초, 데이터 과학)까지 무료 학습지: 단원마다 개념 정리, 100문제 온라인 연습, 정답이 있는 A4 인쇄용 학습지가 있습니다. 2022 개정 정보과 교육과정에 맞추어 컴퓨팅 시스템, 데이터, 알고리즘과 프로그래밍(블록 코딩과 파이썬), 인공지능, 디지털 문화를 다룹니다."},
    ("au", "digital-technologies"): {"name": "Digital Technologies", "sort": 3,
                                     "intro": "Digital Technologies worksheets with answers from Foundation to Year 10, following the Australian Curriculum v9.0: a short lesson, 100 practice questions and a printable A4 worksheet for every topic. Algorithms and visual programming, Python, binary and data representation, digital systems and networks, spreadsheets and databases, cyber security and privacy."},
    ("es", "tecnologia-y-digitalizacion"): {"name": "Tecnología y Digitalización", "sort": 4,
                                           "intro": "Fichas de Tecnología y Digitalización de 1.º a 3.º de ESO y de Digitalización de 4.º de ESO con soluciones, según la LOMLOE (Real Decreto 217/2022): para cada tema, una explicación breve, 100 ejercicios corregidos al momento y una ficha para imprimir (A4). Pensamiento computacional y programación en Python, datos y algoritmos, redes e internet, robótica, seguridad y criptografía, inteligencia artificial y ciudadanía digital."},
    ("tr", "bilisim"): {"name": "Bilişim Teknolojileri ve Yazılım", "sort": 4,
                         "intro": "Türkiye Yüzyılı Maarif Modeli Bilişim Teknolojileri ve Yazılım Dersi Öğretim Programı’na uygun 5. ve 6. sınıf ile seçmeli 7. ve 8. sınıf çalışma kâğıtları: her konu için kısa konu anlatımı, cevaplı ve açıklamalı 100 çevrim içi soru ve A4 yazdırılabilir çalışma kâğıdı. Bilişim teknolojileri ve dijital vatandaşlık, bilgisayarın birimleri, dosya yönetimi, görsel, ses ve video dosyaları, elektronik tablolar, ağlar ve internet, bilişim etiği ve siber güvenlik, yapay zekâ, blok tabanlı programlama ve Python."},
    ("id", "informatika"): {"name": "Informatika", "sort": 4,
                            "intro": "Latihan soal Informatika Kelas 7 sampai Kelas 12 dengan kunci jawaban, sesuai Capaian Pembelajaran Informatika Kurikulum Merdeka (Fase D, E, dan F): untuk setiap bab ada ringkasan materi, 100 soal online dengan pembahasan, dan lembar kerja A4 siap cetak. Berpikir komputasional, algoritma dan pemrograman Python, sistem komputer, jaringan dan internet, analisis data, pemrograman berorientasi objek, basis data, pengembangan web, pembelajaran mesin, keamanan digital, dan dampak sosial informatika."},
    ("ar", "educacion-digital"): {"name": "Educación Digital", "sort": 4,
                                  "intro": "Fichas de Educación Digital, Programación y Robótica para la secundaria, de 1.er a 4.º año, con respuestas, según los NAP (Res. CFE 343/18): para cada tema, una explicación breve, 100 ejercicios que se corrigen al momento y una ficha para imprimir (A4). Pensamiento computacional y programación en Python, datos y algoritmos, redes e internet, robótica, seguridad y criptografía, inteligencia artificial y ciudadanía digital."},
    ("mx", "cultura-digital"): {"name": "Cultura Digital", "sort": 4,
                               "intro": "Ejercicios de Cultura Digital I, II y III para el bachillerato, con respuestas, según las progresiones de aprendizaje del MCCEMS: para cada tema, una explicación breve, 100 ejercicios corregidos al momento y una hoja para imprimir. Ciudadanía digital, seguridad y datos personales, comunicación y colaboración, pensamiento algorítmico y programación en Python, bases de datos, redes, robótica e inteligencia artificial."},
}
MX = {"cultura-digital-1": ("Cultura Digital I", 10, "Cultura Digital I (1.er semestre): ciudadanía digital, noticias falsas y ciberacoso, datos personales y seguridad, derechos digitales, bienestar digital, autoría, trabajo colaborativo, almacenamiento de datos e internet."),
      "cultura-digital-2": ("Cultura Digital II", 11, "Cultura Digital II (2.º semestre): pensamiento algorítmico y programación en Python con tipos de datos, selección, repetición, funciones, listas y diccionarios, depuración, recursividad, búsqueda y ordenación, grafos y árboles."),
      "cultura-digital-3": ("Cultura Digital III", 12, "Cultura Digital III (3.er semestre): bases de datos y hojas de cálculo, simulación, robótica, inteligencia artificial, redes y protocolos, criptografía, seguridad, experiencia de usuario, creación digital y tecnología en la sociedad y el trabajo.")}
ES = {"1-eso": ("1.º de ESO", 7, "Tecnología y Digitalización de 1.º de ESO: tipos de datos, algoritmos con secuencia, selección y repetición, descomposición y funciones, almacenamiento y compresión, paquetes de datos y sostenibilidad digital."),
      "2-eso": ("2.º de ESO", 8, "Tecnología y Digitalización de 2.º de ESO: listas y diccionarios en Python, depuración, grafos, funciones, protocolos de red, ciudadanía en las redes sociales y creación digital."),
      "3-eso": ("3.º de ESO", 9, "Tecnología y Digitalización de 3.º de ESO: recursividad, búsqueda y ordenación, estructuras de datos, árboles y grafos, simulación, robótica, internet, datos personales y uso crítico de los medios."),
      "4-eso": ("4.º de ESO", 10, "Digitalización de 4.º de ESO: redes, experiencia de usuario, bases de datos y hojas de cálculo, ciberseguridad, criptografía, bienestar digital, inteligencia artificial y derechos digitales.")}
TR = {"5-sinif": ("5. Sınıf", 5, "5. sınıf Bilişim Teknolojileri ve Yazılım: bilişim teknolojileri ve günlük yaşam, dijital vatandaşlık, bilgisayarın birimleri, dosya ve klasör yönetimi, görsel tasarım, kelime işlemci ve sunum, ağlar ve internet, bilişim etiği, yapay zekâ uygulamaları, algoritmalar ve blok tabanlı programlama."),
      "6-sinif": ("6. Sınıf", 6, "6. sınıf Bilişim Teknolojileri ve Yazılım: yenilikçi teknolojiler, elektronik tablolar, ses ve video dosyaları, internette arama ve e-posta, siber güvenlik ve siber suçlar, telif hakkı ve lisanslar, yapay zekâ modelleri, blok tabanlı yazılım geliştirme ve yapay zekâ destekli ürünler."),
      "7-sinif": ("7. Sınıf", 7, "7. sınıf Bilişim Teknolojileri ve Yazılım (seçmeli): Python ile metin tabanlı programlamaya giriş, koşul ve döngü yapıları, algoritma tasarımı ve hata ayıklama, robotik kodlama, elektronik tablolarla veri analizi ve siber güvenlik."),
      "8-sinif": ("8. Sınıf", 8, "8. sınıf Bilişim Teknolojileri ve Yazılım (seçmeli): Python’da listeler ve fonksiyonlar, arama ve sıralama algoritmaları, yapay zekâ ve makine öğrenmesi, nesnelerin interneti, internet ve ağların çalışması, bilişim meslekleri ve proje geliştirme.")}
ID = {"kelas-7": ("Kelas 7", 7, "Informatika Kelas 7 SMP: berpikir komputasional, TIK, sistem komputer, jaringan dan internet, analisis data dengan lembar kerja, algoritma dan pemrograman, tipe data, representasi data digital, dan dampak sosial informatika."),
      "kelas-8": ("Kelas 8", 8, "Informatika Kelas 8 SMP: graf, kompresi dan media digital, gerbang logika, protokol dan alamat IP, pengolahan data dan statistik, list dan dictionary, fungsi, debugging, dan pelindungan data pribadi."),
      "kelas-9": ("Kelas 9", 9, "Informatika Kelas 9 SMP: pencarian dan pengurutan, stack dan queue, pohon dan graf, rekursi, pemodelan dan simulasi, robotika dan sensor, komputasi paralel, cara kerja internet, dan literasi digital."),
      "kelas-10": ("Kelas 10", 10, "Informatika Kelas 10 SMA: basis data dan SQL, keamanan siber, kriptografi, kompleksitas algoritma, bilangan biner dan komplemen dua, automata, kecerdasan artifisial, hukum dan etika digital, serta proyek dan karier informatika."),
      "kelas-11": ("Kelas 11", 11, "Informatika Kelas 11 SMA (pilihan): pemrograman berorientasi objek, strategi algoritmik, BFS, DFS, dan Dijkstra, arsitektur komputer, sistem operasi dan penjadwalan, protokol jaringan dan subnetting, pembersihan dan visualisasi data, serta rekayasa perangkat lunak."),
      "kelas-12": ("Kelas 12", 12, "Informatika Kelas 12 SMA (pilihan): basis data relasional dan SQL lanjut, pengembangan web, pembelajaran mesin, keamanan informasi, komputasi awan dan IoT, serta lisensi dan hak kekayaan intelektual.")}
AR = {"1-ano": ("1.er año", 7, "Educación Digital de 1.er año: tipos de datos, entradas y salidas, algoritmos con secuencia, selección y repetición, descomposición y funciones, almacenamiento y compresión, paquetes de datos y sustentabilidad digital."),
      "2-ano": ("2.º año", 8, "Educación Digital de 2.º año: listas y diccionarios en Python, depuración, grafos, funciones, protocolos de red, ciudadanía en las redes sociales y creación digital."),
      "3-ano": ("3.er año", 9, "Educación Digital de 3.er año: recursividad, búsqueda y ordenación, estructuras de datos, árboles y grafos, simulación, robótica, internet, datos personales y uso crítico de los medios."),
      "4-ano": ("4.º año", 10, "Educación Digital de 4.º año: redes de computadoras, experiencia de usuario, bases de datos y hojas de cálculo, ciberseguridad, criptografía, bienestar digital, inteligencia artificial y derechos digitales.")}
AU = {
    "foundation": ("Foundation", 0, "Foundation Digital Technologies: the parts of a computer, technology around us, sorting data into groups and keeping personal information safe."),
    "year-1": ("Year 1", 1, "Year 1 Digital Technologies: following instructions in order, moving a floor robot, finding bugs, using a computer and being safe and kind online."),
    "year-2": ("Year 2", 2, "Year 2 Digital Technologies: sequences of robot instructions, repeat loops, debugging, inputs, outputs and storage, yes/no branching data and passwords."),
    "year-3": ("Year 3", 3, "Year 3 Digital Technologies: loops and if … then … else in visual programs, the internet and the web, searching the web, data in tables and being responsible online."),
    "year-4": ("Year 4", 4, "Year 4 Digital Technologies: variables, conditions, flowcharts, spreadsheet formulas, how search engines work, networks and packets, and your digital footprint."),
    "year-5": ("Year 5", 5, "Year 5 Digital Technologies: variables and loops, selection, binary numbers, how the internet works, HTML web pages, databases, inside a computer and passphrases."),
    "year-6": ("Year 6", 6, "Year 6 Digital Technologies: computational thinking and user stories, algorithms and flowcharts, binary, hardware and software, spreadsheet models, networks and digital citizenship."),
    "year-7": ("Year 7", 7, "Year 7 Digital Technologies: Python variables, selection, loops and lists, searching and sorting, binary addition and hexadecimal, images and sound, logic gates, HTML and CSS and cyber security."),
    "year-8": ("Year 8", 8, "Year 8 Digital Technologies: Python functions and strings, text and compression, the CPU and memory, networks and protocols, databases and SQL, and encryption."),
    "year-9": ("Year 9", 9, "Year 9 Digital Technologies: computational thinking, Python programming, data types and strings, trace tables, Boolean logic, systems architecture, memory and storage, compression, networks and network security."),
    "year-10": ("Year 10", 10, "Year 10 Digital Technologies: functions, lists and files, searching and sorting, testing and validation, object-oriented programming, SQL, languages and IDEs, protocols, system software, and privacy, law and ethics."),
}
BR = {
    "1-ano": ("1º ano", 1, "Computação no 1º ano: organizar objetos e encontrar padrões, sequências do dia a dia, informação e códigos, tecnologias ao nosso redor, segurança e cuidados com a tecnologia."),
    "2-ano": ("2º ano", 2, "Computação no 2º ano: modelos e atributos, algoritmos com repetição, instruções de máquina, hardware e software, tecnologia no cotidiano e segurança."),
    "3-ano": ("3º ano", 3, "Computação no 3º ano: verdadeiro ou falso com negação, repetições com condição, decomposição, dados e informação, dispositivos de entrada e saída, navegadores e busca, dados pessoais na internet."),
    "4-ano": ("4º ano", 4, "Computação no 4º ano: matrizes e coordenadas, registros, repetições aninhadas, código binário, pixels e cores RGB, criação de conteúdo digital, ética e informação confiável."),
    "5-ano": ("5º ano", 5, "Computação no 5º ano: listas, grafos, lógica com NÃO, E e OU, algoritmos com seleção, componentes do computador, armazenamento e sistema operacional, direitos autorais, tecnologia, trabalho e sociedade."),
    "6-ano": ("6º ano", 6, "Computação no 6º ano: tipos de dados, entradas e saídas, algoritmos com sequência, seleção e repetição, decomposição e generalização, armazenamento e compressão de dados, transmissão em pacotes, ética e sustentabilidade digital."),
    "7-ano": ("7º ano", 7, "Computação no 7º ano: registros e vetores, depuração de programas, grafos, reúso e funções, protocolos de rede, cidadania nas redes sociais, lixo eletrônico e produção digital."),
    "8-ano": ("8º ano", 8, "Computação no 8º ano: recursão, busca e ordenação, estruturas de dados, paralelismo e sistemas distribuídos, como funciona a internet, dados pessoais e segurança, uso crítico das mídias digitais."),
    "9-ano": ("9º ano", 9, "Computação no 9º ano: árvores e grafos, autômatos, segurança cibernética e malware, criptografia, tecnologia digital e sociedade, autoria e qualidade da informação."),
    "1-serie": ("1ª série", 10, "Computação na 1ª série do Ensino Médio: reúso e abstração, eficiência de algoritmos, metaprogramação e limites da computação, avaliação de software, ciência de dados e bancos de dados."),
    "2-serie": ("2ª série", 11, "Computação na 2ª série do Ensino Médio: redes de computadores, segurança e privacidade, inteligência artificial, modelagem e simulação, robótica, tecnologias digitais e mundo do trabalho."),
    "3-serie": ("3ª série", 12, "Computação na 3ª série do Ensino Médio: programação orientada a objetos, confiabilidade da informação, experiência do usuário, projetos colaborativos e comunicação digital, comunidades on-line e saúde digital, direito digital."),
}
CAON = {
    "grade-10": ("Grade 10", 10, "Grade 10 computer studies (ICD2O): computational thinking, Python basics, data types and strings, trace tables, the CPU, memory and storage, operating systems, binary and hexadecimal, network security, and law, ethics and the environment."),
    "grade-11": ("Grade 11", 11, "Grade 11 computer science (ICS3U): functions, lists and files, searching and sorting, robust programs and testing, languages and IDEs, Boolean logic, binary arithmetic, characters, images and sound, networks, compression and SQL."),
    "grade-12": ("Grade 12", 12, "Grade 12 computer science (ICS4U): software development, object-oriented programming, big O, sorting, recursion, stacks and queues, linked lists and hash tables, trees, graphs, two's complement, Boolean algebra, encryption and computational methods."),
}
IT = {
    "prima-liceo": ("Prima liceo", 9, "Informatica in prima liceo: architettura del computer, sistema operativo e file, sistema binario ed esadecimale, codifica di testo, immagini e suoni, foglio elettronico, algoritmi e diagrammi di flusso, primi programmi in Python."),
    "seconda-liceo": ("Seconda liceo", 10, "Informatica in seconda liceo: cicli for e while, liste e stringhe, funzioni, logica booleana e porte logiche, Internet e il Web, risolvere problemi con Python."),
    "terza-liceo": ("Terza liceo", 11, "Informatica in terza liceo: algoritmi di ordinamento, ricerca e complessità, dizionari, tuple e matrici, ricorsione, reti e protocolli, numeri con segno e in virgola mobile."),
    "quarta-liceo": ("Quarta liceo", 12, "Informatica in quarta liceo: programmazione a oggetti, pile, code e alberi, basi di dati e modello E-R, linguaggio SQL, sicurezza e crittografia, merge sort e divide et impera."),
    "quinta-liceo": ("Quinta liceo", 13, "Informatica in quinta liceo: calcolo numerico, integrazione numerica e simulazione, complessità computazionale, teoria della computazione e macchina di Turing, servizi di rete, sicurezza delle reti."),
}
FR = {
    "6e": ("6e", 6, "Informatique en 6e : algorithmes du quotidien, déplacements sur une grille, premiers pas avec Scratch, boucles et figures, matériel et logiciels, fichiers et dossiers, mots de passe et sécurité."),
    "5e": ("5e", 7, "Informatique en 5e : coordonnées dans Scratch, boucles et polygones, conditions si… alors… sinon, variables, événements et messages, recherche et vérification de l’information, données personnelles."),
    "4e": ("4e", 8, "Informatique en 4e : boucle répéter jusqu’à, opérateurs logiques, listes, binaire et codage de l’information, réseaux et Internet, tableur et formules, cybersécurité."),
    "3e": ("3e", 9, "Informatique en 3e : programmes de calcul du brevet, blocs personnalisés, simulation et hasard, premiers programmes en Python, objets connectés, numérique et environnement."),
    "seconde": ("Seconde", 10, "SNT en seconde : Internet, le Web, les réseaux sociaux, les données structurées, la localisation et la cartographie, les objets connectés, la photographie numérique et la programmation en Python."),
    "premiere": ("Première", 11, "Spécialité NSI en première : bases 2, 10 et 16, entiers relatifs et flottants, booléens et codage du texte, tableaux, p-uplets et dictionnaires, données en tables, Web, architecture, réseaux, fonctions et tests, tris, dichotomie, gloutons et k plus proches voisins."),
    "terminale": ("Terminale", 12, "Spécialité NSI en terminale : programmation objet, piles et files, récursivité, arbres et graphes, bases de données et SQL, processus, routage, chiffrement, diviser pour régner, programmation dynamique et calculabilité."),
}
IN = {
    9: "CBSE Class 9 Computer Applications (165): hardware and software, the CPU and memory, units of memory, networks and internet services, online safety, cyber security, spreadsheets, algorithms and flowcharts, and Python with variables and if statements.",
    10: "CBSE Class 10 Computer Applications (165): networks and protocols, network types and topologies, e-commerce and UPI, HTML and CSS, Indian IT law and cyber ethics, encryption, emerging technologies, and Python loops, lists, functions and strings.",
    11: "CBSE Class 11 Computer Science: computer organisation, Boolean logic, number systems, encoding schemes, software, Python fundamentals, flow of control, strings, lists, tuples and dictionaries, Python modules, cyber safety, intellectual property and the IT Act.",
    12: "CBSE Class 12 Computer Science: Python revision, functions, exception handling, text, binary and CSV files, the stack, computer networks, network devices and protocols, relational databases, SQL queries, aggregate functions and joins, and Python–MySQL connectivity.",
}
DE = {
    5: "Informatik Klasse 5: das EVA-Prinzip, Algorithmen im Alltag, Programmieren mit dem Roboter, Dateien und Ordner, Bits und Codierung, sicher im Internet.",
    6: "Informatik Klasse 6: Schleifen und Verzweigungen, Binärzahlen, Internet und WWW, Tabellenkalkulation, Verschlüsselung, Datenschutz und Urheberrecht.",
    7: "Informatik Klasse 7: Variablen und Datentypen in Python, Verzweigungen, Schleifen, Bilder und Töne digital, Hexadezimalzahlen und binäres Rechnen, Netzwerke und Protokolle.",
    8: "Informatik Klasse 8: Listen und Zeichenketten, Funktionen in Python, Logik und Schaltungen, Suchen und Sortieren, Datenbanken und SQL, Informatik und Gesellschaft.",
    9: "Informatik Klasse 9: Sortierverfahren und Laufzeit, Stapel und Warteschlangen, Rekursion, Zweierkomplement, endliche Automaten und künstliche Intelligenz.",
    10: "Informatik Klasse 10: objektorientierte Modellierung, Datenbankentwurf, Kryptologie, Schichtenmodell und Protokolle, Algorithmen und Komplexität, Recht und Verantwortung.",
    11: "Informatik Klasse 11 (Oberstufe): Klassen und Objekte, Vererbung und Polymorphie, Mergesort und Quicksort, rekursive Algorithmen, Zahlendarstellung sowie boolesche Algebra und Schaltnetze.",
    12: "Informatik Klasse 12 (Oberstufe): abstrakte Datentypen, binäre Suchbäume, Graphen mit Breitensuche, Tiefensuche und Dijkstra, relationale Datenbanken und SQL, Netzwerke sowie Kryptologie und RSA.",
    13: "Informatik Klasse 13 (Oberstufe): formale Sprachen und Grammatiken, Automaten und Turingmaschinen, Berechenbarkeit und Komplexität, Rechnerarchitektur, Softwareentwicklung sowie Informatik und Gesellschaft.",
}
SGC = {
    "secondary-3": ("Secondary 3", 9, "Secondary 3 Computing (SEC G3 K349): binary, hexadecimal and two’s complement, characters in ASCII, computer architecture, logic gates, NAND, NOR, XOR and the Boolean laws, spreadsheet functions and lookups, problem analysis, trace tables, Python programming, data types and strings, and intellectual property and Singapore law."),
    "secondary-4": ("Secondary 4", 10, "Secondary 4 Computing (SEC G3 K349): memory and storage, networks and topologies, home networks and addresses, parity, checksums and check digits, network security, functions, lists and dictionaries, searching, validation and testing, errors and tools, and artificial intelligence and online falsehoods."),
}
PHC = {
    "grade-11": ("Grade 11", 11, "Grade 11 Computer Programming (Java): variables and primitive types, casting, the Math class, objects and strings, if statements and Boolean expressions, loops, writing classes and methods, arrays, ArrayList, 2D arrays, searching and sorting, recursion and text files."),
    "grade-12": ("Grade 12", 12, "Grade 12 Computer Systems Servicing: computer components, assembly and tools, memory and storage, operating systems, binary and hexadecimal, networks, cabling and IP configuration, protocols, servers and services, troubleshooting and maintenance, network security and Philippine ICT laws."),
}
NGC = {
    "jss-1": ("JSS 1", 7, "JSS 1 Digital Technologies: computational thinking, algorithms and flowcharts, Python sequence, variables and selection, binary numbers, hardware and software, spreadsheets, networks and online safety."),
    "jss-2": ("JSS 2", 8, "JSS 2 Digital Technologies: Python loops and lists, searching and sorting, binary addition and hexadecimal, images and sound, logic gates, HTML and CSS, and cyber security."),
    "jss-3": ("JSS 3", 9, "JSS 3 Digital Technologies: Python functions and strings, text and compression, the CPU and memory, networks and protocols, databases and SQL, encryption, and artificial intelligence and emerging technologies."),
    "sss-1": ("SSS 1", 10, "SSS 1 Digital Technologies: computer systems, memory and storage, operating systems, binary, hexadecimal and shifts, text, images and sound, compression, networks, the internet and e-mail, and spreadsheet functions."),
    "sss-2": ("SSS 2", 11, "SSS 2 Digital Technologies: protocols, network security, computational thinking, searching and sorting, trace tables, Python programming, strings, logic gates, spreadsheet lookups and information management."),
    "sss-3": ("SSS 3", 12, "SSS 3 Digital Technologies: arrays and files, functions, robust programs, SQL, programming languages and IDEs, troubleshooting and maintenance, e-commerce and Nigerian ICT law."),
}
ZAC = {
    "grade-10": ("Grade 10", 10, "Grade 10 CAT: computer components, memory and storage, operating systems, binary and units of storage, networks, the internet and e-mail, spreadsheet functions, HTML and online safety."),
    "grade-11": ("Grade 11", 11, "Grade 11 CAT: text, images and sound, compression, protocols, network security, spreadsheet lookups and cell references, databases, information management and South African ICT law."),
    "grade-12": ("Grade 12", 12, "Grade 12 CAT: emerging technologies, troubleshooting and maintenance, e-commerce and online banking, encryption, database queries and cyber security."),
}
ZACR = {
    "grade-7": ("Grade 7", 7, "Grade 7 Coding and Robotics: computational thinking, algorithms and flowcharts, Python sequence, variables and selection, binary numbers, hardware and software, spreadsheets, networks and the internet, and online safety."),
    "grade-8": ("Grade 8", 8, "Grade 8 Coding and Robotics: loops and lists in Python, searching and sorting, binary addition and hexadecimal, images and sound, logic gates, HTML and CSS, and cyber security."),
    "grade-9": ("Grade 9", 9, "Grade 9 Coding and Robotics: functions and strings in Python, text and compression, the CPU and memory, networks and protocols, databases and SQL, encryption and South African ICT law."),
}
VNT = {
    3: "Tin học lớp 3: thông tin và xử lí thông tin, máy tính, sắp xếp và thư mục, an toàn trên Internet, làm việc theo các bước.",
    4: "Tin học lớp 4: phần cứng và phần mềm, tìm kiếm trên Internet, bản quyền, lập trình với Scratch.",
    5: "Tin học lớp 5: đánh giá thông tin, ứng xử trên mạng, soạn thảo và trình chiếu, biến, rẽ nhánh và cấu trúc lặp.",
    6: "Tin học lớp 6: thông tin và dữ liệu, mạng máy tính và Internet, web và thư điện tử, an toàn thông tin, thuật toán.",
    7: "Tin học lớp 7: hệ điều hành và tệp, mạng xã hội, bảng tính điện tử, thuật toán tìm kiếm và sắp xếp.",
    8: "Tin học lớp 8: lịch sử máy tính, đạo đức và pháp luật trong môi trường số, địa chỉ ô và biểu đồ, lập trình trực quan.",
    9: "Tin học lớp 9: thế giới kĩ thuật số và IoT, pháp luật và an toàn thông tin, hàm điều kiện, giải quyết vấn đề và mô phỏng.",
    10: "Tin học lớp 10: lập trình Python, kiểm thử và gỡ lỗi, hệ nhị phân và phép toán lôgic, địa chỉ IP và giao thức, thiết kế web với HTML.",
    11: "Tin học lớp 11: hệ điều hành và phần mềm nguồn mở, bên trong máy tính và mạch lôgic, lưu trữ và tìm kiếm trên mạng, pháp luật trong môi trường số, cơ sở dữ liệu quan hệ và SQL, tìm kiếm, sắp xếp và độ phức tạp thuật toán.",
    12: "Tin học lớp 12: trí tuệ nhân tạo, thiết bị mạng và giao thức, ứng xử an toàn trên mạng, trang web với HTML và CSS, khoa học dữ liệu, mô phỏng và học máy, nghề nghiệp trong lĩnh vực tin học.",
}
THC = {
    "prathom-4": ("ป.4", 4, "วิทยาการคำนวณ ป.4: การแก้ปัญหาอย่างเป็นขั้นตอน การเขียนโปรแกรมด้วยบล็อก การค้นหาข้อมูลบนอินเทอร์เน็ต การนำเสนอข้อมูล และการใช้เทคโนโลยีอย่างปลอดภัย"),
    "prathom-5": ("ป.5", 5, "วิทยาการคำนวณ ป.5: เหตุผลเชิงตรรกะและผังงาน โปรแกรมบล็อกที่มีเงื่อนไข ความน่าเชื่อถือของข้อมูล ซอฟต์แวร์ประมวลผลข้อมูล ลิขสิทธิ์และรอยเท้าดิจิทัล"),
    "prathom-6": ("ป.6", 6, "วิทยาการคำนวณ ป.6: แนวคิดเชิงคำนวณ ตัวแปร เงื่อนไข และการทำซ้ำ อินเทอร์เน็ตและการค้นหา ตารางทำงาน และความปลอดภัยออนไลน์"),
    "matthayom-1": ("ม.1", 7, "วิทยาการคำนวณ ม.1: การคิดเชิงนามธรรม อัลกอริทึมและผังงาน Python ตัวแปรและเงื่อนไข การประมวลผลข้อมูล ลิขสิทธิ์และกฎหมาย"),
    "matthayom-2": ("ม.2", 8, "วิทยาการคำนวณ ม.2: การวนซ้ำและลิสต์ใน Python การค้นหาและการเรียงลำดับ เลขฐานสองและการแทนข้อมูล ระบบคอมพิวเตอร์และเครือข่าย และการรู้เท่าทันสื่อ"),
    "matthayom-3": ("ม.3", 9, "วิทยาการคำนวณ ม.3: ฟังก์ชันใน Python การดีบักและการทดสอบ การวิเคราะห์ข้อมูล IoT และเซนเซอร์ ความปลอดภัยไซเบอร์และการเข้ารหัสลับ"),
    "matthayom-4": ("ม.4", 10, "วิทยาการคำนวณ ม.4: วิทยาการข้อมูล ปัญญาประดิษฐ์ การจำลองด้วยโปรแกรม เครือข่ายและที่อยู่ไอพี และเทคโนโลยีดิจิทัลกับสังคม"),
    "matthayom-5": ("ม.5", 11, "วิทยาการคำนวณ ม.5: การรวบรวมและทำความสะอาดข้อมูล การนำเสนอข้อมูล ฐานข้อมูลและ SQL สถิติเพื่อการวิเคราะห์ การคุ้มครองข้อมูลส่วนบุคคล และคลาวด์"),
    "matthayom-6": ("ม.6", 12, "วิทยาการคำนวณ ม.6: การออกแบบแอปพลิเคชัน การพัฒนาโครงงาน ประสิทธิภาพของอัลกอริทึม เทคโนโลยีเกิดใหม่ ร่องรอยดิจิทัล และภัยคุกคามไซเบอร์"),
}
SEP = {
    "arskurs-7": ("Årskurs 7", 7, "Programmering i årskurs 7: datalogiskt tänkande, filer och program, hårdvara och mjukvara, nätverk och internet, data i kalkylblad, algoritmer och programmering i Python, datatyper och variabler, binära tal och du i den digitala världen."),
    "arskurs-8": ("Årskurs 8", 8, "Programmering i årskurs 8: grafer, komprimering och digitala medier, logiska grindar, protokoll och IP-adresser, data och statistik, listor och ordböcker, funktioner, felsökning och integritet och säkra konton."),
    "arskurs-9": ("Årskurs 9", 9, "Programmering i årskurs 9: sökning och sortering, stackar och köer, träd och grafer, rekursion, modellering och simulering, styrning och sensorer, parallella beräkningar, hur internet fungerar och källkritik."),
    "programmering-1": ("Programmering nivå 1", 10, "Programmering nivå 1 (Gy25): datatyper och operatorer, kontrollstrukturer och aktivitetsdiagram, funktioner och räckvidd, klasser och objekt, listor och strängar, sök- och sorteringsalgoritmer, rekursion, datastrukturer, undantagshantering, från källkod till program och grafiska gränssnitt."),
    "programmering-2": ("Programmering nivå 2", 11, "Programmering nivå 2 (Gy25): arv och polymorfism, rekursion, merge sort och quicksort, länkade listor och hashtabeller, träd och grafer med Dijkstras algoritm, filer och databaser, testning och versionshantering samt händelsestyrda program."),
}
NLI = {
    "klas-1": ("Klas 1", 9, "Informatica klas 1: computational thinking, bestanden en apps, hardware en software, netwerken, data in een spreadsheet, algoritmen en programmeren in Python, datatypen, bits en bytes en jij in de digitale wereld."),
    "klas-2": ("Klas 2", 10, "Informatica klas 2: grafen, compressie en media, logische poorten, protocollen en IP-adressen, data en statistiek, lijsten en dictionaries, functies, debuggen en privacy."),
    "klas-3": ("Klas 3", 11, "Informatica klas 3: zoeken en sorteren, stacks en queues, bomen en grafen, recursie, simulaties, robotica en sensoren, parallel rekenen, hoe internet werkt en nepnieuws."),
    "klas-4": ("Klas 4 (havo/vwo)", 12, "Informatica klas 4 havo/vwo (examenprogramma informatica): databases en SQL, cyberveiligheid, cryptografie, complexiteit, two’s complement, automaten, kunstmatige intelligentie, recht en ethiek en projecten."),
}
BEVLI = {
    "secundair-1": ("1ste jaar secundair", 7, "Informatica 1ste jaar secundair: computationeel denken, bestanden en apps, hardware en software, netwerken en internet, data in een spreadsheet, algoritmen en programmeren, datatypen en variabelen, digitale representatie en jij en de digitale wereld."),
    "secundair-2": ("2de jaar secundair", 8, "Informatica 2de jaar secundair: grafen, compressie en media, logische poorten, protocollen en IP-adressen, data en statistiek, lijsten en dictionaries, functies, debuggen en privacy en accountbeveiliging."),
    "secundair-3": ("3de jaar secundair", 9, "Informatica 3de jaar secundair: zoeken en sorteren, stacks en queues, bomen en grafen, recursie, modelleren en simuleren, robotica en sensoren, parallel rekenen, hoe internet werkt en nepnieuws en mediawijsheid."),
    "secundair-4": ("4de jaar secundair", 10, "Informatica 4de jaar secundair: databases en SQL, cyberveiligheid en malware, cryptografie, complexiteit van algoritmen, two’s complement, automaten en logica, artificiële intelligentie, recht en ethiek en projecten en beroepen."),
}
BEFRI = {
    "p6": ("6e primaire", 6, "Informatique en 6e primaire : algorithmes du quotidien, déplacements sur une grille, premiers pas avec Scratch, boucles et figures, matériel et logiciels, fichiers et dossiers, mots de passe et sécurité."),
    "s1": ("1re secondaire", 7, "Informatique en 1re secondaire : coordonnées dans Scratch, boucles et polygones, conditions, variables, événements et messages, recherche et vérification de l’information, données personnelles."),
    "s2": ("2e secondaire", 8, "Informatique en 2e secondaire : boucle répéter jusqu’à, opérateurs logiques, listes, binaire et codage de l’information, réseaux et Internet, tableur et formules, cybersécurité."),
    "s3": ("3e secondaire", 9, "Informatique en 3e secondaire : programmes de calcul, blocs personnalisés, simulation et hasard, premiers programmes en Python, objets connectés, numérique et environnement."),
    "s4": ("4e secondaire", 10, "Informatique en 4e secondaire : Internet, le Web, les réseaux sociaux, les données structurées, la localisation, les objets connectés, la photographie numérique et la programmation en Python."),
    "s5": ("5e secondaire", 11, "Informatique en 5e secondaire : représentation des données, types construits, tris et algorithmes, Python, réseaux, Web et interactions, architecture et histoire de l’informatique."),
    "s6": ("6e secondaire", 12, "Informatique en 6e secondaire : structures de données, récursivité, arbres et graphes, bases de données et SQL, processus, routage, sécurisation des communications et algorithmique avancée."),
}
TWI = {
    "grade-7": ("國中七年級", 7, "國中七年級資訊科技：運算思維、檔案與應用軟體、電腦硬體與軟體、網路、二進位與資料表示、數位媒體與壓縮、試算表、演算法與流程圖、資訊倫理。"),
    "grade-8": ("國中八年級", 8, "國中八年級資訊科技：Python 的變數與資料型態、條件判斷與迴圈、串列與字典、函式、除錯、邏輯閘、通訊協定與 IP 位址、個資保護、資料分析。"),
    "grade-9": ("國中九年級", 9, "國中九年級資訊科技：搜尋與排序、堆疊與佇列、樹與圖、遞迴、模型與模擬、機器人與感測器、平行運算、網際網路的運作、假訊息與媒體素養。"),
    "grade-10": ("高中", 10, "高中資訊科技：資料庫與 SQL、資訊安全、密碼學、演算法的效率、2 的補數、有限狀態機與邏輯、人工智慧、資訊法律與倫理、專題製作與資訊職涯。"),
}
TXC = {
    "kindergarten": ("Kindergarten", 0, "Kindergarten technology applications: steps in order, moving a robot with arrows, parts of a computer, technology around us and staying safe online."),
    "grade-1": ("Grade 1", 1, "Grade 1 technology applications: algorithms in everyday life, programming a robot, finding bugs, using a computer, technology around us, sorting data and being safe and kind online."),
    "grade-2": ("Grade 2", 2, "Grade 2 technology applications: sequences of instructions, repeat loops, debugging, inputs, outputs and storage, yes/no branching data and strong passwords."),
    "grade-3": ("Grade 3", 3, "Grade 3 technology applications: loops, if … then … else, the internet and the web, search strategies, data in tables and being responsible online."),
    "grade-4": ("Grade 4", 4, "Grade 4 technology applications: variables, conditions, flowcharts, spreadsheet formulas, how search engines work, networks and packets, and your digital footprint."),
    "grade-5": ("Grade 5", 5, "Grade 5 technology applications: variables and loops, selection, binary numbers, how the internet works, HTML web pages, databases, inside a computer and online safety."),
    "grade-6": ("Grade 6", 6, "Grade 6 technology applications: computational thinking, algorithms and flowcharts, Python variables and selection, binary numbers, hardware and software, spreadsheet models, networks and digital citizenship."),
    "grade-7": ("Grade 7", 7, "Grade 7 technology applications: Python loops and lists, searching and sorting algorithms, binary addition and hexadecimal, images and sound, Boolean logic, HTML and CSS, and cybersecurity."),
    "grade-8": ("Grade 8", 8, "Grade 8 technology applications: Python functions and strings, text and compression, the CPU and memory, networks and protocols, databases and SQL, encryption, and computer law and ethics."),
    "fundamentals-of-computer-science": ("Fundamentals of Computer Science", 9, "Fundamentals of Computer Science (TEKS §127.788): algorithms and Python programming, trace tables, data representation, computing systems, networks, cybersecurity and impacts of computing."),
    "ap-computer-science-principles": ("AP Computer Science Principles", 10, "AP Computer Science Principles (TEKS §127.772) practice in the exam's pseudocode: creative development, data, algorithms and programming, computer systems and networks, and the impact of computing."),
    "ap-computer-science-a": ("AP Computer Science A", 11, "AP Computer Science A (TEKS §127.771) practice in Java: primitive types, the Math class, objects and String methods, if statements, loops, writing classes, arrays, ArrayList, 2D arrays, searching and sorting, recursion and text files."),
}
BCC = {
    "grade-6": ("Grade 6", 6, "Grade 6 computer science (ADST): visual programming with loops, variables and selection, flowcharts, binary numbers, inside a computer, networks and the internet, and online safety."),
    "grade-7": ("Grade 7", 7, "Grade 7 computer science (ADST): computational thinking, algorithms and flowcharts, searching and sorting, cyphers and encryption, binary, hardware and software, networks and digital citizenship."),
    "grade-8": ("Grade 8", 8, "Grade 8 computer science (ADST): Python sequence, selection, loops and lists, binary and hexadecimal, images and sound, logic gates, HTML and CSS, and cybersecurity."),
    "grade-9": ("Grade 9", 9, "Grade 9 computer science (ADST): Python functions and strings, data units and compression, the CPU and memory, networks and protocols, databases and SQL, and law, ethics and the environment."),
    "computer-studies-10": ("Computer Studies 10", 10, "Computer Studies 10: computer hardware, memory and storage, operating systems, networking, security risks, binary, computational thinking, introductory programming and the impacts of technology."),
    "computer-science-11": ("Computer Science 11", 11, "Computer Science 11: data types, number systems, functions and variable scope, logical operators and truth tables, lists, linear and binary search, and testing."),
    "computer-science-12": ("Computer Science 12", 12, "Computer Science 12: classes and encapsulation, data structures in memory, trees, sorting algorithms, Big-O notation, recursion and signed numbers."),
}
CNI = {
    "grade-3": ("三年级", 3, "三年级信息科技（在线学习与生活）：在线学习平台与文件管理、在网上查找信息、在线交流与分享、网络安全与隐私保护、数字设备的硬件和软件。"),
    "grade-4": ("四年级", 4, "四年级信息科技（数据与编码）：身边的数据、用表格整理数据、信息的编码、二进制与计算机、图像与像素。"),
    "grade-5": ("五年级", 5, "五年级信息科技（身边的算法）：认识算法、顺序、分支与循环、用流程图描述算法、用算法解决问题、算法的比较。"),
    "grade-6": ("六年级", 6, "六年级信息科技（过程与控制）：系统与过程、传感器与执行器、反馈与控制、控制中的循环与条件、小型系统模拟。"),
    "grade-7": ("七年级", 7, "七年级信息科技：计算思维、文件与应用软件、计算机硬件与软件、网络与互联网、二进制与数据编码、数字媒体与压缩、电子表格、算法与流程图、网络素养与信息伦理。"),
    "grade-8": ("八年级", 8, "八年级信息科技：Python 的变量与数据类型、条件判断与循环、列表与字典、函数与模块、程序调试、逻辑门、通信协议与 IP 地址、个人信息保护、数据分析。"),
    "grade-9": ("九年级", 9, "九年级信息科技：查找与排序、栈与队列、树与图、递归、建模与仿真、机器人与传感器、并行计算、互联网的运作、虚假信息与媒介素养。"),
    "grade-10": ("高中", 10, "高中信息技术（必修1 数据与计算、必修2 信息系统与社会）：数据库与 SQL、信息安全、密码学、算法的效率、补码、有限状态机与逻辑、人工智能、信息法律与伦理、项目实践与信息职业。"),
}
PLI = {
    "klasa-4": ("Klasa 4", 4, "Informatyka w klasie 4: bezpieczna praca z komputerem, rysowanie w edytorze grafiki, pisanie w edytorze tekstu, algorytmy na co dzień, pierwsze kroki w Scratchu oraz internet i wyszukiwanie informacji."),
    "klasa-5": ("Klasa 5", 5, "Informatyka w klasie 5: pętle, warunki i zmienne w Scratchu, prezentacje multimedialne, tekst z tabelami i obrazami oraz prawo autorskie i netykieta."),
    "klasa-6": ("Klasa 6", 6, "Informatyka w klasie 6: myślenie komputacyjne, pliki i aplikacje, sprzęt i oprogramowanie, sieci, arkusz kalkulacyjny, algorytmy i programowanie w Pythonie, typy danych, bity i bajty oraz odpowiedzialność w sieci."),
    "klasa-7": ("Klasa 7", 7, "Informatyka w klasie 7: grafy, kompresja i multimedia, bramki logiczne, protokoły i adresy IP, dane i statystyka, listy i słowniki, funkcje, debugowanie oraz prywatność i bezpieczne konta."),
    "klasa-8": ("Klasa 8", 8, "Informatyka w klasie 8: wyszukiwanie i sortowanie, stos i kolejka, drzewa i grafy, rekurencja, symulacje, robotyka i czujniki, obliczenia równoległe, jak działa internet i fałszywe informacje."),
    "liceum-1": ("Liceum, klasa 1", 9, "Informatyka w 1. klasie liceum (zakres podstawowy): bazy danych i SQL, cyberbezpieczeństwo, kryptografia, złożoność obliczeniowa, kod U2, automaty i logika, sztuczna inteligencja, prawo i etyka oraz projekty zespołowe."),
    "liceum-2": ("Liceum, klasa 2", 10, "Informatyka w 2. klasie liceum (zakres podstawowy): NWD i algorytm Euklidesa, liczby pierwsze, systemy pozycyjne i schemat Hornera, sortowanie przez scalanie i szybkie, przetwarzanie napisów oraz analiza danych w arkuszu."),
    "liceum-3": ("Liceum, klasa 3", 11, "Informatyka w 3. klasie liceum (zakres podstawowy): zapytania SQL z łączeniem tabel, strony WWW w HTML i CSS, grafika i multimedia, adresacja i usługi sieciowe, licencje oraz chmura, Internet rzeczy i AI."),
}
CHI = {
    "klasse-5": ("5. Klasse", 5, "Medien und Informatik 5. Klasse: das EVA-Prinzip, Algorithmen im Alltag, Programmieren mit dem Roboter, Dateien und Ordner, Bits und Codierung, sicher im Internet."),
    "klasse-6": ("6. Klasse", 6, "Medien und Informatik 6. Klasse: Schleifen und Verzweigungen, Binärzahlen, Internet und WWW, Tabellenkalkulation, Verschlüsselung, Datenschutz und Urheberrecht."),
    "klasse-7": ("7. Klasse", 7, "Medien und Informatik 7. Klasse: Variablen und Datentypen in Python, Verzweigungen, Schleifen, Bilder und Töne digital, Hexadezimalzahlen und binäres Rechnen, Netzwerke und Protokolle."),
    "klasse-8": ("8. Klasse", 8, "Medien und Informatik 8. Klasse: Listen und Zeichenketten, Funktionen in Python, Logik und Schaltungen, Suchen und Sortieren, Datenbanken und SQL, Informatik und Gesellschaft."),
    "klasse-9": ("9. Klasse", 9, "Medien und Informatik 9. Klasse: Sortierverfahren und Laufzeit, Stapel und Warteschlangen, Rekursion, Zweierkomplement, endliche Automaten und künstliche Intelligenz."),
    "gymnasium-1": ("Gymnasium 1. Klasse", 10, "Informatik am Gymnasium, 1. Klasse (Rahmenlehrplan Gymnasiale Maturitätsschulen): objektorientierte Modellierung, Datenbankentwurf, Kryptologie, Schichtenmodell und Protokolle, Algorithmen und Komplexität, Recht und Verantwortung."),
}
KR = {
    "grade-5": ("초등 5학년", 5, "초등 5학년 정보(실과 ‘디지털 사회와 인공지능’): 컴퓨터와 소프트웨어, 생활 속 알고리즘, 블록 코딩의 순차·반복·조건, 디지털 예절과 안전. 단원마다 100문제와 정답이 있습니다."),
    "grade-6": ("초등 6학년", 6, "초등 6학년 정보(실과 ‘디지털 사회와 인공지능’): 데이터 모으고 정리하기, 센서로 만드는 피지컬 컴퓨팅, 우리 생활 속 인공지능, 프로그래밍으로 문제 해결하기, 개인정보와 저작권. 단원마다 100문제와 정답이 있습니다."),
    "grade-7": ("중학교 1학년", 7, "중학교 정보(2022 개정): 컴퓨팅 시스템의 구성, 운영체제, 이진수와 디지털 데이터, 이미지와 소리의 표현, 추상화, 알고리즘과 순서도, 디지털 시민과 저작권. 단원마다 100문제와 정답이 있습니다."),
    "grade-8": ("중학교 2학년", 8, "중학교 정보(2022 개정): 파이썬의 변수와 연산, 선택 구조, 반복 구조, 리스트, 데이터 수집과 분석, 네트워크와 인터넷, 개인정보 보호와 보안. 단원마다 100문제와 정답이 있습니다."),
    "grade-9": ("중학교 3학년", 9, "중학교 정보(2022 개정): 함수, 탐색과 정렬, 피지컬 컴퓨팅, 인공지능의 이해, 기계학습으로 분류와 예측, 인공지능과 윤리, 디지털 사회와 진로. 단원마다 100문제와 정답이 있습니다."),
    "ai-basics": ("인공지능 기초", 11, "고등학교 인공지능 기초(2022 개정 진로 선택 과목): 지능 에이전트, 탐색, 지식 표현과 추론, 기계학습, 모델의 성능 평가, 인공 신경망과 딥러닝, 인공지능 윤리. 단원마다 100문제와 정답이 있습니다."),
    "data-science": ("데이터 과학", 12, "고등학교 데이터 과학(2022 개정 선택 과목): 데이터 수집과 종류, 데이터 정제, 기술 통계, 데이터 시각화, 상관관계와 회귀 분석, 표와 스프레드시트로 분석하기, 데이터 윤리와 개인정보. 단원마다 100문제와 정답이 있습니다."),
    "high-school": ("고등학교", 10, "고등학교 정보(2022 개정 정보과 교육과정): 네트워크와 사물인터넷, 데이터 압축과 암호화, 빅데이터 분석, 문제 분해와 모델링, 정렬과 탐색 알고리즘, 자료형과 입출력, 다차원 데이터 구조, 제어 구조, 클래스와 인스턴스, 지능 에이전트와 기계학습, 정보 보호와 보안, 디지털 사회와 진로. 단원마다 100문제와 정답이 있습니다."),
}
UK = {
    1: "Year 1 computing: following instructions in order, moving a floor robot with arrows, naming the parts of a computer, technology around us and staying safe online.",
    2: "Year 2 computing: algorithms in everyday life, programming a robot, finding and fixing bugs, using a computer, technology around us, sorting data with yes/no questions and being safe and kind online.",
    3: "Year 3 computing: sequences of forward and turn instructions, repeat loops, debugging, inputs, outputs and storage, branching databases and strong passwords.",
    4: "Year 4 computing: loops inside loops, if … then … else, the internet and the World Wide Web, searching the web, data in tables and spreadsheets, and being responsible online.",
    5: "Year 5 computing: variables, conditions, flowcharts, spreadsheet formulas, how search engines work, networks and packets, and your digital footprint.",
    6: "Year 6 computing: variables and loops, selection, binary numbers, how the internet works, HTML web pages, databases, inside a computer, and online safety and wellbeing.",
    7: "Year 7 computing: computational thinking, algorithms and flowcharts, Python sequence, variables and selection, binary numbers, hardware and software, spreadsheets, networks and online safety.",
    8: "Year 8 computing: Python loops and lists, searching and sorting algorithms, binary addition and hexadecimal, images, sound and text, Boolean logic and logic gates, HTML and cyber security.",
    9: "Year 9 computing: Python functions and strings, data representation, the CPU and memory, networks and protocols, databases and SQL, encryption and the legal and ethical side of computing.",
    10: "Year 10 GCSE Computer Science: systems architecture, memory and storage, binary, hexadecimal and binary arithmetic, characters, images and sound, compression, networks, protocols, network security, system software and ethical and legal issues.",
    11: "Year 11 GCSE Computer Science: computational thinking, searching and sorting algorithms, flowcharts and trace tables, programming fundamentals, data types and strings, arrays and files, SQL, subprograms, robust programs and testing, Boolean logic and languages and IDEs.",
    12: "Year 12 A level Computer Science: number systems and two's complement, floating point, Boolean algebra, data structures, programming paradigms and OOP, the processor and assembly language, operating systems, networks and databases.",
    13: "Year 13 A level Computer Science: Big O, advanced searching and sorting, trees and graphs, graph algorithms, hash tables and linked lists, regular expressions and finite state machines, computability and functional programming.",
}
US = {
    "kindergarten": ("Kindergarten", 0, "Kindergarten computer science: steps in order, moving a robot with arrows, parts of a computer and staying safe online."),
    "grade-1": ("Grade 1", 1, "Grade 1 computer science: algorithms in everyday life, programming a robot, finding bugs, using a computer, technology around us, sorting data and being safe and kind online."),
    "grade-2": ("Grade 2", 2, "Grade 2 computer science: sequences of robot instructions, repeat loops, debugging, inputs, outputs and storage, yes/no branching data and strong passwords."),
    "grade-3": ("Grade 3", 3, "Grade 3 computer science: loops, if … then … else, the internet and the web, searching the web, data in tables and being responsible online."),
    "grade-4": ("Grade 4", 4, "Grade 4 computer science: variables, conditions, flowcharts, spreadsheet formulas, how search engines work, networks and packets, and your digital footprint."),
    "grade-5": ("Grade 5", 5, "Grade 5 computer science: variables and loops, selection, binary numbers, how the internet works, HTML web pages, databases, inside a computer and online safety."),
    "grade-6": ("Grade 6", 6, "Grade 6 computer science: computational thinking, algorithms and flowcharts, Python variables and selection, binary numbers, hardware and software, spreadsheet models, networks and digital citizenship."),
    "grade-7": ("Grade 7", 7, "Grade 7 computer science: Python loops and lists, searching and sorting algorithms, binary addition and hexadecimal, images and sound, Boolean logic and logic gates, HTML and CSS, and cybersecurity."),
    "grade-8": ("Grade 8", 8, "Grade 8 computer science: Python functions and strings, text and compression, the CPU and memory, networks and protocols, databases and SQL, encryption, and computer law and ethics."),
    "intro-to-computer-science": ("Intro to Computer Science", 9, "High school Intro to Computer Science (CSTA level 3A): algorithms, Python programming, data representation, computing systems, networks, cybersecurity and impacts of computing."),
    "ap-computer-science-principles": ("AP Computer Science Principles", 10, "AP Computer Science Principles practice in the exam's pseudocode: creative development, data, algorithms and programming, computer systems and networks, and the impact of computing."),
    "ap-computer-science-a": ("AP Computer Science A", 11, "AP Computer Science A practice in Java: primitive types and casting, the Math class, objects and String methods, Boolean expressions and if statements, loops, writing classes, arrays, ArrayList, 2D arrays, searching and sorting, recursion and text files."),
}


def main():
    c = json.load(open(P, encoding="utf-8"))
    for (cc, slug), s in SUBJ.items():
        if not os.path.isdir(os.path.join(HERE, "..", "content", cc, slug)):
            continue
        row = {"country": cc, "slug": slug, "name": s["name"], "intro": s["intro"], "sort": s["sort"]}
        c["subjects"] = [x for x in c["subjects"] if not (x["country"] == cc and x["slug"] == slug)] + [row]
    have = {(g["country"], g["subject"], g["slug"]) for g in c["grades"]}
    base = os.path.join(HERE, "..", "content")
    for n, intro in UK.items():
        slug = "year-%d" % n
        if os.path.isdir(os.path.join(base, "uk", "computing", slug)):
            c["grades"] = [g for g in c["grades"] if (g["country"], g["subject"], g["slug"]) != ("uk", "computing", slug)]
            c["grades"].append({"country": "uk", "subject": "computing", "slug": slug, "name": "Year %d" % n, "intro": intro, "sort": n})
    for slug, (name, sort, intro) in US.items():
        if os.path.isdir(os.path.join(base, "us", "computer-science", slug)):
            c["grades"] = [g for g in c["grades"] if (g["country"], g["subject"], g["slug"]) != ("us", "computer-science", slug)]
            c["grades"].append({"country": "us", "subject": "computer-science", "slug": slug, "name": name, "intro": intro, "sort": sort})
    for slug, (name, sort, intro) in FR.items():
        if os.path.isdir(os.path.join(base, "fr", "informatique", slug)):
            c["grades"] = [g for g in c["grades"] if (g["country"], g["subject"], g["slug"]) != ("fr", "informatique", slug)]
            c["grades"].append({"country": "fr", "subject": "informatique", "slug": slug, "name": name, "intro": intro, "sort": sort})
    for slug, (name, sort, intro) in CAON.items():
        if os.path.isdir(os.path.join(base, "ca-on", "computer-science", slug)):
            c["grades"] = [g for g in c["grades"] if (g["country"], g["subject"], g["slug"]) != ("ca-on", "computer-science", slug)]
            c["grades"].append({"country": "ca-on", "subject": "computer-science", "slug": slug, "name": name, "intro": intro, "sort": sort})
    for slug, (name, sort, intro) in IT.items():
        if os.path.isdir(os.path.join(base, "it", "informatica", slug)):
            c["grades"] = [g for g in c["grades"] if (g["country"], g["subject"], g["slug"]) != ("it", "informatica", slug)]
            c["grades"].append({"country": "it", "subject": "informatica", "slug": slug, "name": name, "intro": intro, "sort": sort})
    for slug, (name, sort, intro) in AU.items():
        if os.path.isdir(os.path.join(base, "au", "digital-technologies", slug)):
            c["grades"] = [g for g in c["grades"] if (g["country"], g["subject"], g["slug"]) != ("au", "digital-technologies", slug)]
            c["grades"].append({"country": "au", "subject": "digital-technologies", "slug": slug, "name": name, "intro": intro, "sort": sort})
    for slug, (name, sort, intro) in KR.items():
        if os.path.isdir(os.path.join(base, "kr", "informatics", slug)):
            c["grades"] = [g for g in c["grades"] if (g["country"], g["subject"], g["slug"]) != ("kr", "informatics", slug)]
            c["grades"].append({"country": "kr", "subject": "informatics", "slug": slug, "name": name, "intro": intro, "sort": sort})
    for slug, (name, sort, intro) in BR.items():
        if os.path.isdir(os.path.join(base, "br", "computacao", slug)):
            c["grades"] = [g for g in c["grades"] if (g["country"], g["subject"], g["slug"]) != ("br", "computacao", slug)]
            c["grades"].append({"country": "br", "subject": "computacao", "slug": slug, "name": name, "intro": intro, "sort": sort})
    for slug, (name, sort, intro) in MX.items():
        if os.path.isdir(os.path.join(base, "mx", "cultura-digital", slug)):
            c["grades"] = [g for g in c["grades"] if (g["country"], g["subject"], g["slug"]) != ("mx", "cultura-digital", slug)]
            c["grades"].append({"country": "mx", "subject": "cultura-digital", "slug": slug, "name": name, "intro": intro, "sort": sort})
    for slug, (name, sort, intro) in ID.items():
        if os.path.isdir(os.path.join(base, "id", "informatika", slug)):
            c["grades"] = [g for g in c["grades"] if (g["country"], g["subject"], g["slug"]) != ("id", "informatika", slug)]
            c["grades"].append({"country": "id", "subject": "informatika", "slug": slug, "name": name, "intro": intro, "sort": sort})
    for slug, (name, sort, intro) in TR.items():
        if os.path.isdir(os.path.join(base, "tr", "bilisim", slug)):
            c["grades"] = [g for g in c["grades"] if (g["country"], g["subject"], g["slug"]) != ("tr", "bilisim", slug)]
            c["grades"].append({"country": "tr", "subject": "bilisim", "slug": slug, "name": name, "intro": intro, "sort": sort})
    for slug, (name, sort, intro) in AR.items():
        if os.path.isdir(os.path.join(base, "ar", "educacion-digital", slug)):
            c["grades"] = [g for g in c["grades"] if (g["country"], g["subject"], g["slug"]) != ("ar", "educacion-digital", slug)]
            c["grades"].append({"country": "ar", "subject": "educacion-digital", "slug": slug, "name": name, "intro": intro, "sort": sort})
    for slug, (name, sort, intro) in ES.items():
        if os.path.isdir(os.path.join(base, "es", "tecnologia-y-digitalizacion", slug)):
            c["grades"] = [g for g in c["grades"] if (g["country"], g["subject"], g["slug"]) != ("es", "tecnologia-y-digitalizacion", slug)]
            c["grades"].append({"country": "es", "subject": "tecnologia-y-digitalizacion", "slug": slug, "name": name, "intro": intro, "sort": sort})
    for n, intro in IN.items():
        slug = "class-%d" % n
        if os.path.isdir(os.path.join(base, "in", "computer-science", slug)):
            c["grades"] = [g for g in c["grades"] if (g["country"], g["subject"], g["slug"]) != ("in", "computer-science", slug)]
            c["grades"].append({"country": "in", "subject": "computer-science", "slug": slug, "name": "Class %d" % n, "intro": intro, "sort": n})
    for slug, (name, sort, intro) in SGC.items():
        if os.path.isdir(os.path.join(base, "sg", "computer-science", slug)):
            c["grades"] = [g for g in c["grades"] if (g["country"], g["subject"], g["slug"]) != ("sg", "computer-science", slug)]
            c["grades"].append({"country": "sg", "subject": "computer-science", "slug": slug, "name": name, "intro": intro, "sort": sort})
    for slug, (name, sort, intro) in PHC.items():
        if os.path.isdir(os.path.join(base, "ph", "computer-science", slug)):
            c["grades"] = [g for g in c["grades"] if (g["country"], g["subject"], g["slug"]) != ("ph", "computer-science", slug)]
            c["grades"].append({"country": "ph", "subject": "computer-science", "slug": slug, "name": name, "intro": intro, "sort": sort})
    for slug, (name, sort, intro) in NGC.items():
        if os.path.isdir(os.path.join(base, "ng", "computer-science", slug)):
            c["grades"] = [g for g in c["grades"] if (g["country"], g["subject"], g["slug"]) != ("ng", "computer-science", slug)]
            c["grades"].append({"country": "ng", "subject": "computer-science", "slug": slug, "name": name, "intro": intro, "sort": sort})
    for slug, (name, sort, intro) in ZAC.items():
        if os.path.isdir(os.path.join(base, "za", "computer-science", slug)):
            c["grades"] = [g for g in c["grades"] if (g["country"], g["subject"], g["slug"]) != ("za", "computer-science", slug)]
            c["grades"].append({"country": "za", "subject": "computer-science", "slug": slug, "name": name, "intro": intro, "sort": sort})
    for slug, (name, sort, intro) in ZACR.items():
        if os.path.isdir(os.path.join(base, "za", "coding-and-robotics", slug)):
            c["grades"] = [g for g in c["grades"] if (g["country"], g["subject"], g["slug"]) != ("za", "coding-and-robotics", slug)]
            c["grades"].append({"country": "za", "subject": "coding-and-robotics", "slug": slug, "name": name, "intro": intro, "sort": sort})
    for n, intro in VNT.items():
        slug = "lop-%d" % n
        if os.path.isdir(os.path.join(base, "vn", "tin-hoc", slug)):
            c["grades"] = [g for g in c["grades"] if (g["country"], g["subject"], g["slug"]) != ("vn", "tin-hoc", slug)]
            c["grades"].append({"country": "vn", "subject": "tin-hoc", "slug": slug, "name": "Lớp %d" % n, "intro": intro, "sort": n})
    for slug, (name, sort, intro) in THC.items():
        if os.path.isdir(os.path.join(base, "th", "computing", slug)):
            c["grades"] = [g for g in c["grades"] if (g["country"], g["subject"], g["slug"]) != ("th", "computing", slug)]
            c["grades"].append({"country": "th", "subject": "computing", "slug": slug, "name": name, "intro": intro, "sort": sort})
    for slug, (name, sort, intro) in SEP.items():
        if os.path.isdir(os.path.join(base, "se", "programmering", slug)):
            c["grades"] = [g for g in c["grades"] if (g["country"], g["subject"], g["slug"]) != ("se", "programmering", slug)]
            c["grades"].append({"country": "se", "subject": "programmering", "slug": slug, "name": name, "intro": intro, "sort": sort})
    for slug, (name, sort, intro) in NLI.items():
        if os.path.isdir(os.path.join(base, "nl", "informatica", slug)):
            c["grades"] = [g for g in c["grades"] if (g["country"], g["subject"], g["slug"]) != ("nl", "informatica", slug)]
            c["grades"].append({"country": "nl", "subject": "informatica", "slug": slug, "name": name, "intro": intro, "sort": sort})
    for (cc, subj, tab) in (("be-vl", "informatica", BEVLI), ("be-fr", "informatique", BEFRI)):
        for slug, (name, sort, intro) in tab.items():
            if os.path.isdir(os.path.join(base, cc, subj, slug)):
                c["grades"] = [g for g in c["grades"] if (g["country"], g["subject"], g["slug"]) != (cc, subj, slug)]
                c["grades"].append({"country": cc, "subject": subj, "slug": slug, "name": name, "intro": intro, "sort": sort})
    for slug, (name, sort, intro) in TWI.items():
        if os.path.isdir(os.path.join(base, "tw", "informatics", slug)):
            c["grades"] = [g for g in c["grades"] if (g["country"], g["subject"], g["slug"]) != ("tw", "informatics", slug)]
            c["grades"].append({"country": "tw", "subject": "informatics", "slug": slug, "name": name, "intro": intro, "sort": sort})
    for slug, (name, sort, intro) in TXC.items():
        if os.path.isdir(os.path.join(base, "us-tx", "computer-science", slug)):
            c["grades"] = [g for g in c["grades"] if (g["country"], g["subject"], g["slug"]) != ("us-tx", "computer-science", slug)]
            c["grades"].append({"country": "us-tx", "subject": "computer-science", "slug": slug, "name": name, "intro": intro, "sort": sort})
    for slug, (name, sort, intro) in BCC.items():
        if os.path.isdir(os.path.join(base, "ca-bc", "computer-science", slug)):
            c["grades"] = [g for g in c["grades"] if (g["country"], g["subject"], g["slug"]) != ("ca-bc", "computer-science", slug)]
            c["grades"].append({"country": "ca-bc", "subject": "computer-science", "slug": slug, "name": name, "intro": intro, "sort": sort})
    for slug, (name, sort, intro) in CNI.items():
        if os.path.isdir(os.path.join(base, "cn", "informatics", slug)):
            c["grades"] = [g for g in c["grades"] if (g["country"], g["subject"], g["slug"]) != ("cn", "informatics", slug)]
            c["grades"].append({"country": "cn", "subject": "informatics", "slug": slug, "name": name, "intro": intro, "sort": sort})
    for slug, (name, sort, intro) in PLI.items():
        if os.path.isdir(os.path.join(base, "pl", "informatyka", slug)):
            c["grades"] = [g for g in c["grades"] if (g["country"], g["subject"], g["slug"]) != ("pl", "informatyka", slug)]
            c["grades"].append({"country": "pl", "subject": "informatyka", "slug": slug, "name": name, "intro": intro, "sort": sort})
    for slug, (name, sort, intro) in CHI.items():
        if os.path.isdir(os.path.join(base, "ch", "informatik", slug)):
            c["grades"] = [g for g in c["grades"] if (g["country"], g["subject"], g["slug"]) != ("ch", "informatik", slug)]
            c["grades"].append({"country": "ch", "subject": "informatik", "slug": slug, "name": name, "intro": intro, "sort": sort})
    for n, intro in DE.items():
        slug = "klasse-%d" % n
        if os.path.isdir(os.path.join(base, "de", "informatik", slug)):
            c["grades"] = [g for g in c["grades"] if (g["country"], g["subject"], g["slug"]) != ("de", "informatik", slug)]
            c["grades"].append({"country": "de", "subject": "informatik", "slug": slug, "name": "Klasse %d" % n, "intro": intro, "sort": n})
    with open(P, "w", encoding="utf-8") as f:
        f.write(json.dumps(c, ensure_ascii=False, indent=1) + "\n")
    print("ok", sum(1 for g in c["grades"] if g["subject"] in ("computing", "computer-science", "informatik", "informatique", "informatica", "computacao", "digital-technologies", "informatics", "tecnologia-y-digitalizacion", "cultura-digital", "educacion-digital", "informatika", "bilisim")), "computing grades")


if __name__ == "__main__":
    main()
