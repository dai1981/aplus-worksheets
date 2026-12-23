<?php
/* Words of the worksheets home (/worksheets/ and /worksheets/?lang=xx).
   One version per language, linked by hreflang. The visitor's browser language picks the version (assets: home script in views/home.php).
   feat: countries shown first for that language (the browser region can move one of them to the top). */

function home_langs() {
    return array('en', 'de', 'fr', 'it', 'es', 'pt-BR', 'nl', 'sv', 'nb', 'da', 'pl', 'tr', 'id', 'vi', 'th', 'ko', 'zh-CN', 'zh-TW', 'ja');
}

function home_alternates() {
    $a = array('x-default' => '');
    foreach (home_langs() as $l) $a[$l] = $l === 'en' ? '' : '?lang=' . $l;
    return $a;
}

function home_text($l) {
    static $X = null;
    if ($X === null) $X = array(
'en' => array('name' => 'English', 'feat' => array('us', 'uk', 'ie', 'au', 'nz', 'my', 'ca-on', 'ca-bc', 'ca-ab', 'in', 'sg', 'ph', 'za', 'ng', 'us-tx'),
    'title' => 'Free Quizzes & Printable Worksheets by Country and Grade | Aplus',
    'desc' => 'Free quizzes and worksheets that follow your country\'s curriculum: a short lesson, 100 practice questions and a printable worksheet with an answer key for every skill.',
    'h1' => 'Free quizzes & worksheets for your curriculum',
    'f' => array('All free', 'Quizzes', 'Printable', 'Answer keys'),
    'yours' => 'Choose your country', 'others' => 'Other countries', 'lang' => 'Language',
    'about_h' => 'About these quizzes & worksheets',
    'about' => array('Aplus quizzes and worksheets follow the official curriculum of each country, so every skill matches what children learn at school in that grade. Each skill page has a short lesson, 100 practice questions in 10 sets of 10 with instant feedback, and a 4-page printable worksheet with an answer key.',
                     'Choose your country, then a subject and a grade. Parents can use the worksheets for homework help, and teachers can print and copy them for the classroom. Everything is free and needs no sign-up.'),
    'faq' => array(array('Are the worksheets really free?', 'Yes. Every lesson, quiz and printable worksheet is free to use, print and copy for home and classroom use. No account is needed.'),
                   array('Which curriculum do the worksheets follow?', 'Each country follows its own official curriculum, for example the Common Core State Standards in the United States and the National Curriculum in England. The standard is shown on every page.'),
                   array('What is on the printable worksheet?', 'Four pages: a warm-up, two practice pages and an answer key. It prints on A4 or US Letter paper.'))),
'de' => array('name' => 'Deutsch', 'feat' => array('de', 'ch', 'at'),
    'title' => 'Kostenlose Arbeitsblätter zum Ausdrucken nach Land und Klasse | Aplus',
    'desc' => 'Kostenlose Arbeitsblätter nach dem Lehrplan deines Landes: kurze Erklärung, 100 Übungsaufgaben und ein Arbeitsblatt mit Lösungen zu jedem Thema.',
    'h1' => 'Kostenlose Arbeitsblätter nach Lehrplan',
    'f' => array('Kostenlos', 'Quiz', 'Druckbar', 'Lösungen'),
    'yours' => 'Wähle dein Land', 'others' => 'Weitere Länder', 'lang' => 'Sprache',
    'about_h' => 'Über diese Arbeitsblätter',
    'about' => array('Die Arbeitsblätter von Aplus folgen dem offiziellen Lehrplan jedes Landes, in Deutschland den Bildungsstandards der KMK und den Lehrplänen der Länder. Zu jedem Thema gibt es eine kurze Erklärung, 100 Übungsaufgaben in 10 Runden mit sofortiger Rückmeldung und ein vierseitiges Arbeitsblatt mit Lösungen.',
                     'Wähle dein Land, dann Fach und Klasse. Eltern nutzen die Blätter zum Üben zu Hause, Lehrkräfte können sie für den Unterricht ausdrucken und kopieren. Alles ist kostenlos und ohne Anmeldung.'),
    'faq' => array(array('Sind die Arbeitsblätter wirklich kostenlos?', 'Ja. Alle Erklärungen, Übungen und Arbeitsblätter dürfen kostenlos genutzt, ausgedruckt und für Zuhause und den Unterricht kopiert werden. Ein Konto ist nicht nötig.'),
                   array('Nach welchem Lehrplan sind die Aufgaben?', 'Jedes Land folgt seinem eigenen Lehrplan. Der passende Standard steht auf jeder Seite.'),
                   array('Was steht auf dem Arbeitsblatt?', 'Vier Seiten: Aufwärmen, zwei Übungsseiten und die Lösungen. Es wird auf A4 gedruckt.'))),
'fr' => array('name' => 'Français', 'feat' => array('fr', 'be-fr'),
    'title' => 'Fiches d\'exercices gratuites à imprimer par pays et par classe | Aplus',
    'desc' => 'Fiches gratuites conformes au programme de ton pays : une courte leçon, 100 exercices et une fiche à imprimer avec corrigé pour chaque notion.',
    'h1' => 'Fiches d\'exercices gratuites selon ton programme',
    'f' => array('Gratuit', 'QCM', 'À imprimer', 'Corrigés'),
    'yours' => 'Choisis ton pays', 'others' => 'Autres pays', 'lang' => 'Langue',
    'about_h' => 'À propos de ces fiches',
    'about' => array('Les fiches Aplus suivent le programme officiel de chaque pays, par exemple les programmes de l\'Éducation nationale en France. Chaque notion propose une courte leçon, 100 exercices en 10 séries avec correction immédiate et une fiche de 4 pages à imprimer avec le corrigé.',
                     'Choisis ton pays, puis la matière et la classe. Les parents s\'en servent pour les devoirs, les enseignants peuvent les imprimer et les photocopier pour la classe. Tout est gratuit, sans inscription.'),
    'faq' => array(array('Les fiches sont-elles vraiment gratuites ?', 'Oui. Leçons, exercices et fiches sont gratuits et peuvent être imprimés et photocopiés pour la maison et la classe. Aucun compte n\'est nécessaire.'),
                   array('Quel programme suivent les fiches ?', 'Chaque pays suit son programme officiel. Le programme suivi est indiqué sur chaque page.'),
                   array('Que contient la fiche à imprimer ?', 'Quatre pages : un échauffement, deux pages d\'exercices et le corrigé, au format A4.'))),
'it' => array('name' => 'Italiano', 'feat' => array('it'),
    'title' => 'Schede didattiche gratuite da stampare per paese e classe | Aplus',
    'desc' => 'Schede gratuite secondo le Indicazioni nazionali: una breve lezione, 100 esercizi e una scheda da stampare con soluzioni per ogni argomento.',
    'h1' => 'Schede gratuite per il tuo programma',
    'f' => array('Gratis', 'Quiz', 'Stampabili', 'Soluzioni'),
    'yours' => 'Scegli il tuo paese', 'others' => 'Altri paesi', 'lang' => 'Lingua',
    'about_h' => 'Informazioni su queste schede',
    'about' => array('Le schede Aplus seguono il programma ufficiale di ogni paese; in Italia le Indicazioni nazionali per il curricolo. Ogni argomento ha una breve lezione, 100 esercizi in 10 serie con correzione immediata e una scheda di 4 pagine da stampare con le soluzioni.',
                     'Scegli la materia e la classe. I genitori le usano per i compiti, gli insegnanti possono stamparle e fotocopiarle per la classe. Tutto è gratuito e senza registrazione.'),
    'faq' => array(array('Le schede sono davvero gratuite?', 'Sì. Lezioni, esercizi e schede sono gratuiti e si possono stampare e fotocopiare per casa e scuola. Non serve un account.'),
                   array('Quale programma seguono?', 'Ogni paese segue il proprio programma ufficiale, indicato su ogni pagina.'),
                   array('Cosa c\'è nella scheda da stampare?', 'Quattro pagine: riscaldamento, due pagine di esercizi e le soluzioni, in formato A4.'))),
'es' => array('name' => 'Español', 'feat' => array('es', 'mx', 'ar'),
    'title' => 'Fichas y hojas de ejercicios gratis para imprimir por país y curso | Aplus',
    'desc' => 'Fichas gratis según el currículo de tu país: una lección breve, 100 ejercicios y una ficha para imprimir con solucionario en cada tema.',
    'h1' => 'Fichas gratis según tu currículo',
    'f' => array('Gratis', 'Test', 'Imprimibles', 'Soluciones'),
    'yours' => 'Elige tu país', 'others' => 'Otros países', 'lang' => 'Idioma',
    'about_h' => 'Sobre estas fichas',
    'about' => array('Las fichas de Aplus siguen el currículo oficial de cada país: la LOMLOE en España, los programas de la SEP en México y los NAP en Argentina. Cada tema tiene una lección breve, 100 ejercicios en 10 series con corrección inmediata y una ficha de 4 páginas para imprimir con soluciones.',
                     'Elige tu país, luego la asignatura y el curso. Las familias las usan para repasar en casa y los docentes pueden imprimirlas y fotocopiarlas para la clase. Todo es gratis y sin registro.'),
    'faq' => array(array('¿Las fichas son realmente gratis?', 'Sí. Las lecciones, los ejercicios y las fichas son gratis y se pueden imprimir y fotocopiar para casa y el aula. No hace falta crear una cuenta.'),
                   array('¿Qué currículo siguen?', 'Cada país sigue su currículo oficial, que aparece indicado en cada página.'),
                   array('¿Qué incluye la ficha para imprimir?', 'Cuatro páginas: calentamiento, dos páginas de práctica y el solucionario.'))),
'pt-BR' => array('name' => 'Português', 'feat' => array('br'),
    'title' => 'Atividades e exercícios grátis para imprimir por país e ano | Aplus',
    'desc' => 'Atividades grátis alinhadas à BNCC: uma aula curta, 100 exercícios e uma folha para imprimir com gabarito para cada habilidade.',
    'h1' => 'Atividades grátis alinhadas ao seu currículo',
    'f' => array('Grátis', 'Quiz', 'Imprimível', 'Gabarito'),
    'yours' => 'Escolha seu país', 'others' => 'Outros países', 'lang' => 'Idioma',
    'about_h' => 'Sobre estas atividades',
    'about' => array('As atividades da Aplus seguem o currículo oficial de cada país; no Brasil, a Base Nacional Comum Curricular (BNCC). Cada habilidade tem uma aula curta, 100 exercícios em 10 rodadas com correção na hora e uma folha de 4 páginas para imprimir com gabarito.',
                     'Escolha a matéria e o ano. Famílias usam para estudar em casa e professores podem imprimir e copiar para a sala de aula. Tudo é grátis e sem cadastro.'),
    'faq' => array(array('As atividades são mesmo grátis?', 'Sim. Aulas, exercícios e folhas são grátis e podem ser impressos e copiados para casa e para a escola. Não é preciso criar conta.'),
                   array('Qual currículo elas seguem?', 'Cada país segue seu currículo oficial; no Brasil, a BNCC. O código da habilidade aparece em cada página.'),
                   array('O que vem na folha para imprimir?', 'Quatro páginas: aquecimento, duas páginas de prática e o gabarito.'))),
'nl' => array('name' => 'Nederlands', 'feat' => array('nl', 'be-vl'),
    'title' => 'Gratis werkbladen om te printen per land en groep | Aplus',
    'desc' => 'Gratis werkbladen volgens het leerplan van jouw land: een korte uitleg, 100 oefenvragen en een werkblad om te printen met antwoorden.',
    'h1' => 'Gratis werkbladen volgens jouw leerplan',
    'f' => array('Gratis', 'Quiz', 'Printbaar', 'Antwoorden'),
    'yours' => 'Kies je land', 'others' => 'Andere landen', 'lang' => 'Taal',
    'about_h' => 'Over deze werkbladen',
    'about' => array('De werkbladen van Aplus volgen het officiële leerplan van elk land, zoals de kerndoelen en referentieniveaus in Nederland en de minimumdoelen in Vlaanderen. Bij elk onderwerp horen een korte uitleg, 100 oefenvragen in 10 rondes met directe feedback en een werkblad van 4 pagina\'s met antwoorden.',
                     'Kies je land, dan het vak en de groep of het leerjaar. Ouders gebruiken ze om thuis te oefenen en leerkrachten mogen ze printen en kopiëren voor de klas. Alles is gratis en zonder account.'),
    'faq' => array(array('Zijn de werkbladen echt gratis?', 'Ja. Uitleg, oefeningen en werkbladen zijn gratis en mogen geprint en gekopieerd worden voor thuis en in de klas.'),
                   array('Welk leerplan volgen ze?', 'Elk land volgt zijn eigen officiële leerplan. Dat staat op elke pagina.'),
                   array('Wat staat er op het werkblad?', 'Vier pagina\'s: opwarmen, twee oefenpagina\'s en de antwoorden.'))),
'sv' => array('name' => 'Svenska', 'feat' => array('se'),
    'title' => 'Gratis arbetsblad att skriva ut efter land och årskurs | Aplus',
    'desc' => 'Gratis arbetsblad enligt Lgr22: en kort genomgång, 100 övningsuppgifter och ett utskrivbart blad med facit för varje område.',
    'h1' => 'Gratis arbetsblad enligt din läroplan',
    'f' => array('Gratis', 'Quiz', 'Utskrift', 'Facit'),
    'yours' => 'Välj ditt land', 'others' => 'Andra länder', 'lang' => 'Språk',
    'about_h' => 'Om arbetsbladen',
    'about' => array('Aplus arbetsblad följer varje lands officiella läroplan; i Sverige Lgr22. Varje område har en kort genomgång, 100 övningsuppgifter i 10 omgångar med direkt återkoppling och ett arbetsblad på 4 sidor med facit.',
                     'Välj ämne och årskurs. Föräldrar använder bladen för läxhjälp och lärare får skriva ut och kopiera dem till klassrummet. Allt är gratis och utan inloggning.'),
    'faq' => array(array('Är arbetsbladen verkligen gratis?', 'Ja. Genomgångar, övningar och arbetsblad är gratis och får skrivas ut och kopieras för hemmet och skolan.'),
                   array('Vilken läroplan följer de?', 'Varje land följer sin officiella läroplan, och den står på varje sida.'),
                   array('Vad finns på arbetsbladet?', 'Fyra sidor: uppvärmning, två övningssidor och facit.'))),
'nb' => array('name' => 'Norsk', 'feat' => array('no'),
    'title' => 'Gratis arbeidsark til utskrift etter land og trinn | Aplus',
    'desc' => 'Gratis arbeidsark etter LK20: en kort gjennomgang, 100 øvingsoppgaver og et arbeidsark til utskrift med fasit for hvert emne.',
    'h1' => 'Gratis arbeidsark etter din læreplan',
    'f' => array('Gratis', 'Quiz', 'Utskrift', 'Fasit'),
    'yours' => 'Velg ditt land', 'others' => 'Andre land', 'lang' => 'Språk',
    'about_h' => 'Om arbeidsarkene',
    'about' => array('Aplus-arbeidsarkene følger hvert lands offisielle læreplan; i Norge LK20. Hvert emne har en kort gjennomgang, 100 øvingsoppgaver i 10 runder med svar med en gang og et arbeidsark på 4 sider med fasit.',
                     'Velg fag og trinn. Foreldre bruker arkene til leksehjelp, og lærere kan skrive dem ut og kopiere dem til klasserommet. Alt er gratis og uten innlogging.'),
    'faq' => array(array('Er arbeidsarkene virkelig gratis?', 'Ja. Gjennomganger, øvinger og arbeidsark er gratis og kan skrives ut og kopieres hjemme og på skolen.'),
                   array('Hvilken læreplan følger de?', 'Hvert land følger sin offisielle læreplan, og den står på hver side.'),
                   array('Hva står på arbeidsarket?', 'Fire sider: oppvarming, to øvingssider og fasit.'))),
'da' => array('name' => 'Dansk', 'feat' => array('dk'),
    'title' => 'Gratis arbejdsark til udskrift efter land og klasse | Aplus',
    'desc' => 'Gratis arbejdsark efter folkeskolens fagplaner: en kort gennemgang, 100 øvelsesopgaver og et arbejdsark til udskrift med facit til hvert emne.',
    'h1' => 'Gratis arbejdsark efter jeres fagplan',
    'f' => array('Gratis', 'Quiz', 'Udskrift', 'Facit'),
    'yours' => 'Vælg dit land', 'others' => 'Andre lande', 'lang' => 'Sprog',
    'about_h' => 'Om arbejdsarkene',
    'about' => array('Aplus-arbejdsarkene følger hvert lands officielle læreplan; i Danmark folkeskolens fagplaner og læreplanerne for stx. Hvert emne har en kort gennemgang, 100 øvelsesopgaver i 10 runder med svar med det samme og et arbejdsark på 4 sider med facit.',
                     'Vælg fag og klasse. Forældre bruger arkene til lektiehjælp, og lærere kan udskrive og kopiere dem til klassen. Alt er gratis og uden login.'),
    'faq' => array(array('Er arbejdsarkene virkelig gratis?', 'Ja. Gennemgange, øvelser og arbejdsark er gratis og må udskrives og kopieres hjemme og i skolen.'),
                   array('Hvilken læreplan følger de?', 'Hvert land følger sin officielle læreplan, og den står på hver side.'),
                   array('Hvad står der på arbejdsarket?', 'Fire sider: opvarmning, to øvelsessider og facit.'))),
'pl' => array('name' => 'Polski', 'feat' => array('pl'),
    'title' => 'Darmowe karty pracy do druku według kraju i klasy | Aplus',
    'desc' => 'Darmowe karty pracy zgodne z podstawą programową: krótka lekcja, 100 zadań i karta do druku z odpowiedziami do każdego tematu.',
    'h1' => 'Darmowe karty pracy zgodne z programem',
    'f' => array('Za darmo', 'Quizy', 'Do druku', 'Odpowiedzi'),
    'yours' => 'Wybierz swój kraj', 'others' => 'Inne kraje', 'lang' => 'Język',
    'about_h' => 'O tych kartach pracy',
    'about' => array('Karty pracy Aplus są zgodne z oficjalnym programem każdego kraju; w Polsce z podstawą programową. Każdy temat ma krótką lekcję, 100 zadań w 10 seriach z natychmiastową odpowiedzią i 4-stronicową kartę do druku z odpowiedziami.',
                     'Wybierz przedmiot i klasę. Rodzice używają ich do nauki w domu, a nauczyciele mogą je drukować i kopiować na lekcje. Wszystko jest bezpłatne i bez rejestracji.'),
    'faq' => array(array('Czy karty pracy są naprawdę darmowe?', 'Tak. Lekcje, zadania i karty są bezpłatne i można je drukować oraz kopiować do domu i szkoły.'),
                   array('Z jakim programem są zgodne?', 'Każdy kraj ma swój oficjalny program, podany na każdej stronie.'),
                   array('Co zawiera karta do druku?', 'Cztery strony: rozgrzewkę, dwie strony ćwiczeń i odpowiedzi.'))),
'tr' => array('name' => 'Türkçe', 'feat' => array('tr'),
    'title' => 'Ülke ve sınıfa göre ücretsiz yazdırılabilir çalışma kağıtları | Aplus',
    'desc' => 'Öğretim programına uygun ücretsiz çalışma kağıtları: kısa konu anlatımı, 100 alıştırma ve cevap anahtarlı yazdırılabilir sayfa.',
    'h1' => 'Programına uygun ücretsiz çalışma kağıtları',
    'f' => array('Ücretsiz', 'Test', 'Yazdır', 'Cevaplar'),
    'yours' => 'Ülkeni seç', 'others' => 'Diğer ülkeler', 'lang' => 'Dil',
    'about_h' => 'Bu çalışma kağıtları hakkında',
    'about' => array('Aplus çalışma kağıtları her ülkenin resmî öğretim programını izler; Türkiye\'de MEB öğretim programlarını. Her konuda kısa bir anlatım, anında geri bildirimli 10 turda 100 alıştırma ve cevap anahtarlı 4 sayfalık bir çalışma kağıdı vardır.',
                     'Dersi ve sınıfı seç. Veliler evde tekrar için, öğretmenler sınıfta kullanmak için yazdırıp çoğaltabilir. Hepsi ücretsizdir, üyelik gerekmez.'),
    'faq' => array(array('Çalışma kağıtları gerçekten ücretsiz mi?', 'Evet. Konu anlatımları, alıştırmalar ve çalışma kağıtları ücretsizdir; ev ve okul için yazdırılıp çoğaltılabilir.'),
                   array('Hangi programa uygun?', 'Her ülke kendi resmî programını izler; programın adı her sayfada yazar.'),
                   array('Yazdırılabilir sayfada neler var?', 'Dört sayfa: ısınma, iki alıştırma sayfası ve cevap anahtarı.'))),
'id' => array('name' => 'Bahasa Indonesia', 'feat' => array('id'),
    'title' => 'Lembar Kerja Gratis untuk Dicetak per Negara dan Kelas | Aplus',
    'desc' => 'Lembar kerja gratis sesuai Kurikulum Merdeka: materi singkat, 100 latihan soal, dan lembar cetak dengan kunci jawaban untuk setiap materi.',
    'h1' => 'Lembar kerja gratis sesuai kurikulummu',
    'f' => array('Gratis', 'Kuis', 'Cetak', 'Kunci jawaban'),
    'yours' => 'Pilih negaramu', 'others' => 'Negara lain', 'lang' => 'Bahasa',
    'about_h' => 'Tentang lembar kerja ini',
    'about' => array('Lembar kerja Aplus mengikuti kurikulum resmi setiap negara; di Indonesia, Kurikulum Merdeka. Setiap materi berisi penjelasan singkat, 100 latihan soal dalam 10 set dengan umpan balik langsung, dan lembar kerja 4 halaman dengan kunci jawaban.',
                     'Pilih mata pelajaran dan kelas. Orang tua memakainya untuk belajar di rumah, guru boleh mencetak dan memperbanyaknya untuk kelas. Semua gratis tanpa daftar.'),
    'faq' => array(array('Apakah lembar kerja ini benar-benar gratis?', 'Ya. Materi, latihan, dan lembar kerja gratis dan boleh dicetak serta diperbanyak untuk rumah dan kelas.'),
                   array('Kurikulum apa yang diikuti?', 'Setiap negara mengikuti kurikulum resminya, yang tertulis di setiap halaman.'),
                   array('Apa isi lembar cetaknya?', 'Empat halaman: pemanasan, dua halaman latihan, dan kunci jawaban.'))),
'vi' => array('name' => 'Tiếng Việt', 'feat' => array('vn'),
    'title' => 'Phiếu bài tập miễn phí để in theo quốc gia và lớp | Aplus',
    'desc' => 'Phiếu bài tập miễn phí theo Chương trình GDPT 2018: bài học ngắn, 100 câu luyện tập và phiếu in kèm đáp án cho từng bài.',
    'h1' => 'Phiếu bài tập miễn phí theo chương trình',
    'f' => array('Miễn phí', 'Trắc nghiệm', 'In được', 'Đáp án'),
    'yours' => 'Chọn quốc gia', 'others' => 'Quốc gia khác', 'lang' => 'Ngôn ngữ',
    'about_h' => 'Về các phiếu bài tập',
    'about' => array('Phiếu bài tập Aplus theo chương trình chính thức của từng nước; ở Việt Nam là Chương trình giáo dục phổ thông 2018. Mỗi bài có phần học ngắn, 100 câu luyện tập chia 10 lượt, có chấm ngay, và phiếu in 4 trang kèm đáp án.',
                     'Chọn môn học và lớp. Phụ huynh dùng để con ôn tập ở nhà, giáo viên có thể in và photo cho lớp. Tất cả đều miễn phí, không cần đăng ký.'),
    'faq' => array(array('Phiếu bài tập có thật sự miễn phí không?', 'Có. Bài học, bài luyện tập và phiếu in đều miễn phí, được in và photo cho gia đình và lớp học.'),
                   array('Phiếu theo chương trình nào?', 'Mỗi nước theo chương trình chính thức của mình, được ghi trên từng trang.'),
                   array('Phiếu in gồm những gì?', 'Bốn trang: khởi động, hai trang luyện tập và đáp án.'))),
'th' => array('name' => 'ไทย', 'feat' => array('th'),
    'title' => 'ใบงานฟรีพร้อมพิมพ์ ตามประเทศและระดับชั้น | Aplus',
    'desc' => 'ใบงานฟรีตามหลักสูตรแกนกลางฯ: บทเรียนสั้น แบบฝึกหัด 100 ข้อ และใบงานพร้อมพิมพ์พร้อมเฉลยทุกเรื่อง',
    'h1' => 'ใบงานฟรีตามหลักสูตรของคุณ',
    'f' => array('ฟรี', 'แบบทดสอบ', 'พิมพ์ได้', 'เฉลย'),
    'yours' => 'เลือกประเทศ', 'others' => 'ประเทศอื่น', 'lang' => 'ภาษา',
    'about_h' => 'เกี่ยวกับใบงานนี้',
    'about' => array('ใบงานของ Aplus ทำตามหลักสูตรทางการของแต่ละประเทศ สำหรับประเทศไทยคือหลักสูตรแกนกลางการศึกษาขั้นพื้นฐาน แต่ละเรื่องมีบทเรียนสั้น แบบฝึกหัด 100 ข้อ แบ่งเป็น 10 ชุด ตรวจคำตอบทันที และใบงาน 4 หน้าพร้อมเฉลย',
                     'เลือกวิชาและระดับชั้น ผู้ปกครองใช้ทบทวนที่บ้าน ครูพิมพ์และถ่ายเอกสารใช้ในห้องเรียนได้ ใช้ฟรีทั้งหมด ไม่ต้องสมัครสมาชิก'),
    'faq' => array(array('ใบงานฟรีจริงหรือไม่', 'ฟรีจริง บทเรียน แบบฝึกหัด และใบงานทั้งหมดใช้ พิมพ์ และถ่ายเอกสารได้ฟรีทั้งที่บ้านและในห้องเรียน'),
                   array('ใบงานทำตามหลักสูตรใด', 'แต่ละประเทศทำตามหลักสูตรทางการของตนเอง ซึ่งระบุไว้ในทุกหน้า'),
                   array('ใบงานพร้อมพิมพ์มีอะไรบ้าง', 'มี 4 หน้า ได้แก่ อุ่นเครื่อง แบบฝึก 2 หน้า และเฉลย'))),
'ko' => array('name' => '한국어', 'feat' => array('kr'),
    'title' => '무료 학습지 출력 | 나라별·학년별 교육과정 | Aplus',
    'desc' => '2022 개정 교육과정에 맞춘 무료 학습지. 단원마다 짧은 개념 설명, 100문제 연습, 정답이 있는 출력용 학습지를 제공합니다.',
    'h1' => '교육과정에 맞춘 무료 학습지',
    'f' => array('무료', '객관식', '출력', '정답'),
    'yours' => '나라를 고르세요', 'others' => '다른 나라', 'lang' => '언어',
    'about_h' => '이 학습지에 대하여',
    'about' => array('Aplus 학습지는 나라마다 공식 교육과정을 따릅니다. 한국은 2022 개정 교육과정 기준입니다. 단원마다 짧은 개념 설명, 바로 채점되는 10세트 100문제, 정답이 포함된 4쪽 학습지가 있습니다.',
                     '과목과 학년을 선택하세요. 부모님은 집에서 복습용으로, 선생님은 수업용으로 출력하고 복사해서 쓸 수 있습니다. 모두 무료이며 회원가입이 필요 없습니다.'),
    'faq' => array(array('학습지는 정말 무료인가요?', '네. 개념 설명, 문제, 학습지 모두 무료이며 가정과 교실에서 출력·복사해 쓸 수 있습니다. 회원가입도 필요 없습니다.'),
                   array('어떤 교육과정을 따르나요?', '나라마다 공식 교육과정을 따르며, 한국은 2022 개정 교육과정입니다. 성취기준 코드는 각 페이지에 표시됩니다.'),
                   array('출력용 학습지는 어떻게 구성되나요?', '준비 문제, 연습 2쪽, 정답의 4쪽입니다. A4로 출력됩니다.'))),
'zh-CN' => array('name' => '简体中文', 'feat' => array('cn'),
    'title' => '免费可打印练习题｜按国家和年级 | Aplus',
    'desc' => '按课程标准编写的免费练习题：每个知识点都有简短讲解、100道练习题和带答案的可打印练习纸。',
    'h1' => '按课程标准编写的免费练习题',
    'f' => array('免费', '选择题', '可打印', '答案'),
    'yours' => '选择国家', 'others' => '其他国家', 'lang' => '语言',
    'about_h' => '关于这些练习题',
    'about' => array('Aplus 练习题依据各国的官方课程编写，中国大陆依据义务教育课程标准（2022年版）和普通高中课程标准。每个知识点都有简短讲解、分10组共100道即时判分的练习题，以及4页带答案的可打印练习纸。',
                     '选择科目和年级即可开始。家长可用于在家复习，老师可打印、复印用于课堂。全部免费，无需注册。'),
    'faq' => array(array('练习题真的免费吗？', '是的。讲解、练习题和练习纸全部免费，可在家庭和课堂中打印、复印使用，无需注册。'),
                   array('依据什么课程编写？', '每个国家依据本国的官方课程，课程名称写在每一页上。'),
                   array('打印的练习纸包括什么？', '共4页：热身题、两页练习和答案。'))),
'zh-TW' => array('name' => '繁體中文', 'feat' => array('tw'),
    'title' => '免費可列印學習單｜依國家與年級 | Aplus',
    'desc' => '依照108課綱編寫的免費學習單：每個單元都有簡短講解、100題練習與附解答的可列印學習單。',
    'h1' => '依課綱編寫的免費學習單',
    'f' => array('免費', '選擇題', '可列印', '解答'),
    'yours' => '選擇國家', 'others' => '其他國家', 'lang' => '語言',
    'about_h' => '關於這些學習單',
    'about' => array('Aplus 學習單依照各國的官方課程編寫，台灣依照十二年國教課綱（108課綱）。每個單元都有簡短講解、分10回共100題即時對答案的練習，以及4頁附解答的可列印學習單。',
                     '選擇科目與年級即可開始。家長可在家複習使用，老師可列印、影印於課堂使用。全部免費，不需註冊。'),
    'faq' => array(array('學習單真的免費嗎？', '是的。講解、練習題與學習單全部免費，可於家庭與教室列印、影印使用，不需註冊。'),
                   array('依照哪個課綱？', '每個國家依照自己的官方課程；台灣為108課綱，學習內容代碼標示在各頁。'),
                   array('可列印的學習單有什麼？', '共4頁：暖身、兩頁練習與解答。'))),
'ja' => array('name' => '日本語', 'feat' => array('jp'),
    'title' => '無料の学習プリント｜国・学年別 | Aplus',
    'desc' => '各国の学習指導要領に沿った無料プリント。単元ごとに短い解説、100問の練習、解答つきの印刷用プリントがあります。',
    'h1' => '学習指導要領に沿った無料プリント',
    'f' => array('無料', '4択クイズ', '印刷OK', '答えつき'),
    'yours' => '国をえらぶ', 'others' => 'ほかの国', 'lang' => '言語',
    'about_h' => 'このプリントについて',
    'about' => array('Aplus のプリントは、各国の公式なカリキュラムに沿って作っています。日本は学習指導要領に沿っています。単元ごとに短い解説、すぐ答え合わせできる10セット100問の練習、解答つき4ページの印刷用プリントがあります。',
                     '教科と学年を選んでください。家庭学習にも、授業での印刷・コピーにも使えます。すべて無料で、登録はいりません。'),
    'faq' => array(array('本当に無料ですか？', 'はい。解説・問題・プリントはすべて無料で、家庭や教室で印刷・コピーして使えます。登録もいりません。'),
                   array('どのカリキュラムに沿っていますか？', '国ごとに公式なカリキュラムに沿っています。日本は学習指導要領です。'),
                   array('印刷用プリントの中身は？', 'ウォームアップ、練習2ページ、解答の4ページです。')))
    );
    return isset($X[$l]) ? $X[$l] : $X['en'];
}

/* Subject picture: one small SVG per kind of subject (math, science, english, computing, japanese, social, health, home). */
function subject_kind($slug) {
    if (preg_match('/^(math|maths|mathe|mathematik|matematica|matematicas|matematika|matematik|matematyka|toan|rekenen|wiskunde)$/', $slug)) return 'math';
    if (is_exam_subject($slug)) return 'exam';
    if ($slug === 'science') return 'science';
    if ($slug === 'english' || in_array($slug, array('spanish', 'french', 'german'), true)) return 'english';   // foreign languages: speech bubble
    if (in_array($slug, array('ela', 'language', 'english-language-arts', 'deutsch', 'francais', 'italiano', 'lengua', 'espanol', 'portugues', 'yuwen', 'guoyu', 'korean', 'nederlands', 'svenska', 'bahasa-indonesia', 'turkce', 'polski', 'tieng-viet', 'phasa-thai', 'norsk', 'dansk', 'bahasa-melayu'), true)) return 'japanese';   // native-language arts: the book icon
    if (preg_match('/^(computing|computer-science|informatik|informatique|informatica|informatika|informatyka|computacao|informatics|digital-technologies|tecnologia-y-digitalizacion|cultura-digital|educacion-digital|bilisim|programmering|tin-hoc|coding-and-robotics|comptia)$/', $slug)) return 'computing';
    if (in_array($slug, array('social-studies', 'history', 'geography', 'citizenship-test'), true)) return 'social';
    if (in_array($slug, array('japanese', 'social', 'health', 'home'), true)) return $slug;
    return 'math';
}

function subject_icon($kind) {
    static $P = array(
        'math' => '<path d="M5 6h6M8 3v6M13 6h6M5 15l5 5M10 15l-5 5M13 16h6M13 20h6"/>',
        'science' => '<path d="M9 3h6M10 3v6l-5 9a2 2 0 0 0 1.8 3h10.4A2 2 0 0 0 19 18l-5-9V3"/><path d="M7.5 14h9"/>',
        'english' => '<path d="M4 5h12a2 2 0 0 1 2 2v7a2 2 0 0 1-2 2H9l-4 3v-3H4a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2z"/><path d="M7 13l2-5 2 5M7.8 11.2h2.4"/>',
        'computing' => '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4M9 8l-2 2 2 2M15 8l2 2-2 2"/>',
        'japanese' => '<path d="M4 5a2 2 0 0 1 2-2h12v16H6a2 2 0 0 0-2 2z"/><path d="M4 19a2 2 0 0 1 2-2h12"/><path d="M9 7h5M9 10h5"/>',
        'social' => '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.5 3.8 5.5 3.8 9S14.5 18.5 12 21c-2.5-2.5-3.8-5.5-3.8-9S9.5 5.5 12 3z"/>',
        'health' => '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>',
        'home' => '<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-5h4v5"/>',
        'exam' => '<rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 4V3h6v1M9 10l1.5 1.5L13 9M9 15.5l1.5 1.5L13 14.5M15 10.5h0M15 16h0"/>',
        'lesson' => '<path d="M4 5a2 2 0 0 1 2-2h12v16H6a2 2 0 0 0-2 2z"/><path d="M4 19a2 2 0 0 1 2-2h12"/>',
        'free' => '<path d="M20 12l-8 8-9-9V3h8z"/><circle cx="7.5" cy="7.5" r="1.5"/>',
        'quiz' => '<rect x="3" y="3" width="18" height="18" rx="3"/><path d="M7.5 12.5l3 3 6-7"/>',
        'print' => '<path d="M7 9V3h10v6"/><rect x="3" y="9" width="18" height="8" rx="2"/><path d="M7 14h10v7H7z"/>',
        'globe' => '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.5 3.8 5.5 3.8 9S14.5 18.5 12 21c-2.5-2.5-3.8-5.5-3.8-9S9.5 5.5 12 3z"/>',
        'pin' => '<path d="M12 21s-6-5.4-6-11a6 6 0 0 1 12 0c0 5.6-6 11-6 11z"/><circle cx="12" cy="10" r="2.2"/>'
    );
    return '<svg class="hm-ic" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">' . (isset($P[$kind]) ? $P[$kind] : $P['math']) . '</svg>';
}

/* One country: big subject tiles (icon + name) with every grade as a button. Used by the home and the country page. */
// 国旗（assets/flags/{国}.svg。なければ ピンのアイコン）
function flag_img($cc) {
    if (!preg_match('/^[a-z-]+$/', $cc) || !is_file(__DIR__ . '/../assets/flags/' . $cc . '.svg')) return subject_icon('pin');
    return '<img class="fl" src="' . url('assets/flags/' . $cc . '.svg') . '" width="24" height="18" alt="" loading="lazy">';
}

function us_state_tests() {
    static $r = null;
    if ($r === null) $r = json_decode(file_get_contents(__DIR__ . '/us_states.json'), true) ?: array();
    return $r;
}

// Subjects that share a kind (exams, languages) get their own icon and colour (same table as tools/apu2_top/cards.py LOOK)
function subject_look($slug) {
    static $L = array(
        'spanish' => array('les', '#c53030', '#fdecec'),
        'french' => array('lfr', '#3c5ab8', '#edf0fb'),
        'german' => array('lde', '#b7791f', '#fdf5e6'),
        'sat' => array('pencil', '#9b2c2c', '#fdf0ec'),
        'act' => array('target', '#dd6b20', '#fff3e8'),
        'ap' => array('cap', '#2c5282', '#ebf1fa'),
        'state' => array('flag', '#2f855a', '#ecf8f0'),
        'ged' => array('scroll', '#805ad5', '#f3efff'),
        'asvab' => array('shield', '#4a5568', '#eef0f3'),
        'gcse' => array('pencil', '#9b2c2c', '#fdf0ec'),
        '11-plus' => array('target', '#dd6b20', '#fff3e8'),
        'a-level' => array('cap', '#2c5282', '#ebf1fa'),
        'ks2-sats' => array('star', '#2f855a', '#ecf8f0'),
        'history' => array('hourglass', '#975a16', '#fbf3e6'),
        'naplan' => array('pencil', '#9b2c2c', '#fdf0ec'),
        'hsc' => array('cap', '#2c5282', '#ebf1fa'),
        'vce' => array('scroll', '#805ad5', '#f3efff'),
        'qce' => array('target', '#dd6b20', '#fff3e8'),
        'wace' => array('flag', '#2f855a', '#ecf8f0'),
        'psle' => array('pencil', '#9b2c2c', '#fdf0ec'),
        'o-level' => array('cap', '#2c5282', '#ebf1fa'),
        'eqao' => array('pencil', '#9b2c2c', '#fdf0ec'),
        'fsa' => array('pencil', '#9b2c2c', '#fdf0ec'),
        'graduation-assessments' => array('cap', '#2c5282', '#ebf1fa'),
        'pat' => array('pencil', '#9b2c2c', '#fdf0ec'),
        'diploma-exams' => array('scroll', '#805ad5', '#f3efff'),
        'map-growth' => array('target', '#2b6cb0', '#ebf4ff'),
        'i-ready' => array('star', '#c05621', '#fff3e8'),
        'psat' => array('cap', '#2b6cb0', '#ebf4ff'),
        'isee' => array('shield', '#2f855a', '#e9f7ef'),
        'ssat' => array('flag', '#b7791f', '#fdf6e3'),
        'hspt' => array('hourglass', '#9b2c2c', '#fdf0ec'),
        'citizenship-test' => array('capitol', '#2c7a7b', '#e8f7f7'), 'life-in-the-uk-test' => array('capitol', '#2c7a7b', '#e8f7f7'), 'canadian-citizenship-test' => array('capitol', '#2c7a7b', '#e8f7f7'), 'australian-citizenship-test' => array('capitol', '#2c7a7b', '#e8f7f7'), 'examen-civique' => array('capitol', '#2c7a7b', '#e8f7f7'), 'ccse' => array('capitol', '#2c7a7b', '#e8f7f7'), 'knm' => array('capitol', '#2c7a7b', '#e8f7f7'), 'staatsbuergerschaftstest' => array('capitol', '#2c7a7b', '#e8f7f7'), 'einbuergerungstest' => array('capitol', '#2c7a7b', '#e8f7f7'),
        'comptia' => array('chip', '#6b46c1', '#f3efff'),
        'dmv' => array('car', '#2b6cb0', '#ebf4ff'), 'kpp-theory-test' => array('car', '#2b6cb0', '#ebf4ff'), 'teoriprove' => array('car', '#2b6cb0', '#ebf4ff'), 'teoriproeve' => array('car', '#2b6cb0', '#ebf4ff'), 'frsc-driving-test' => array('car', '#2b6cb0', '#ebf4ff'), 'theoriepruefung' => array('car', '#2b6cb0', '#ebf4ff'), 'rijbewijs' => array('car', '#2b6cb0', '#ebf4ff'), 'permis-de-conduire' => array('car', '#2b6cb0', '#ebf4ff'), 'fuehrerscheintest' => array('car', '#2b6cb0', '#ebf4ff'), 'ujian-sim' => array('car', '#2b6cb0', '#ebf4ff'), 'ehliyet-sinavi' => array('car', '#2b6cb0', '#ebf4ff'), 'examen-de-manejo' => array('car', '#2b6cb0', '#ebf4ff'), 'thi-lai-xe' => array('car', '#2b6cb0', '#ebf4ff'), 'simulado-detran' => array('car', '#2b6cb0', '#ebf4ff'), 'prawo-jazdy' => array('car', '#2b6cb0', '#ebf4ff'), 'driving-test' => array('car', '#2b6cb0', '#ebf4ff'), 'korkortsteori' => array('car', '#2b6cb0', '#ebf4ff'), 'theorie-examen' => array('car', '#2b6cb0', '#ebf4ff'), 'btt' => array('car', '#2b6cb0', '#ebf4ff'), 'fuehrerschein' => array('car', '#2b6cb0', '#ebf4ff'), 'code-de-la-route' => array('car', '#2b6cb0', '#ebf4ff'), 'quiz-patente' => array('car', '#2b6cb0', '#ebf4ff'), 'test-dgt' => array('car', '#2b6cb0', '#ebf4ff'), 'll-test' => array('car', '#2b6cb0', '#ebf4ff'), 'lto-exam' => array('car', '#2b6cb0', '#ebf4ff'), 'driver-theory-test' => array('car', '#2b6cb0', '#ebf4ff'), 'learners-licence-test' => array('car', '#2b6cb0', '#ebf4ff'), 'road-code-test' => array('car', '#2b6cb0', '#ebf4ff'), 'theory-test' => array('car', '#2b6cb0', '#ebf4ff'), 'g1-test' => array('car', '#2b6cb0', '#ebf4ff'), 'knowledge-test' => array('car', '#2b6cb0', '#ebf4ff'), 'dkt' => array('car', '#2b6cb0', '#ebf4ff')
    );
    return isset($L[$slug]) ? $L[$slug] : null;
}
function look_icon($k) {
    static $P = array(
        'cap' => '<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c3 2.5 9 2.5 12 0v-5M22 9v6"/>',
        'capitol' => '<path d="M3 21h18M5 21v-7M9 21v-7M15 21v-7M19 21v-7M3 14h18"/><path d="M6 14a6 6 0 0 1 12 0M12 5v3M12 3v2"/>',
        'car' => '<path d="M5 17h14M3 17v-4l2-5a2 2 0 0 1 1.9-1.3h10.2A2 2 0 0 1 19 8l2 5v4"/><path d="M3 13h18"/><circle cx="7.5" cy="17.5" r="1.8"/><circle cx="16.5" cy="17.5" r="1.8"/>',
        'chip' => '<rect x="6" y="6" width="12" height="12" rx="2"/><rect x="9.5" y="9.5" width="5" height="5"/><path d="M9 3v3M15 3v3M9 18v3M15 18v3M3 9h3M3 15h3M18 9h3M18 15h3"/>',
        'flag' => '<path d="M5 21V4"/><path d="M5 4h12l-2.5 4L17 12H5"/>',
        'hourglass' => '<path d="M6 3h12M6 21h12M7 3c0 5 10 5 10 9s-10 4-10 9M17 3c0 5-10 5-10 9s10 4 10 9"/>',
        'lde' => '<path d="M4 4h16a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2h-9l-5 3.5V18H4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2z"/><text x="12" y="13.6" text-anchor="middle" font-size="7.5" font-weight="800" fill="currentColor" stroke="none" font-family="Arial,sans-serif">DE</text>',
        'les' => '<path d="M4 4h16a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2h-9l-5 3.5V18H4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2z"/><text x="12" y="13.6" text-anchor="middle" font-size="7.5" font-weight="800" fill="currentColor" stroke="none" font-family="Arial,sans-serif">ES</text>',
        'lfr' => '<path d="M4 4h16a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2h-9l-5 3.5V18H4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2z"/><text x="12" y="13.6" text-anchor="middle" font-size="7.5" font-weight="800" fill="currentColor" stroke="none" font-family="Arial,sans-serif">FR</text>',
        'pencil' => '<path d="M4 20l1-5L16 4l4 4L9 19z"/><path d="M13.5 6.5l4 4M4 20l5-1"/>',
        'scroll' => '<path d="M7 3h11a2 2 0 0 1 2 2v2h-4"/><path d="M16 7v12a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2v-2h10"/><path d="M7 3a2 2 0 0 0-2 2v12M9 8h4M9 12h4"/>',
        'shield' => '<path d="M12 3l8 3v6c0 4.5-3.4 8-8 9-4.6-1-8-4.5-8-9V6z"/><path d="M12 8l1.3 2.6 2.9.4-2.1 2 .5 2.9L12 14.5 9.4 15.9l.5-2.9-2.1-2 2.9-.4z"/>',
        'star' => '<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/>',
        'target' => '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5"/>'
    );
    return '<svg class="hm-ic" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">' . $P[$k] . '</svg>';
}

function home_tile($cc, $s, $gl, $ic = '', $sub = '', $cls = '') {
    $k = subject_kind($s['slug']);
    $lk = $ic ? null : subject_look($s['slug']);
    $o = '<div class="hm-t hm-' . $k . $cls . '"' . ($lk ? ' style="--c:' . $lk[1] . ';--bg:' . $lk[2] . '"' : '') . '>';
    $o .= '<a class="hm-th" href="' . url($cc . '/' . $s['slug'] . '/') . '"><span class="hm-bi' . ($ic ? ' hm-fl' : '') . '">' . ($ic ?: ($lk ? look_icon($lk[0]) : subject_icon($k))) . '</span>'
        . '<span class="hm-tn">' . h($s['name']) . ($sub ? '<small>' . h($sub) . '</small>' : '') . '</span>' . arrow_svg() . '</a>';
    if ($gl) {
        $o .= '<ul class="hm-gr">';
        foreach ($gl as $g) $o .= '<li><a href="' . url($cc . '/' . $s['slug'] . '/' . $g['slug'] . '/') . '">' . h($g['name']) . '</a></li>';
        $o .= '</ul>';
    }
    return $o . '</div>';
}

// アメリカの州テスト：人口の多い州から。最初の1行だけ見せて、残りは More で
function home_states($lang) {
    $o = '';
    $i = 0;
    $more = $lang === 'en' ? 'Show all %d state tests' : 'Show all (%d)';
    $less = $lang === 'en' ? 'Show fewer' : 'Show fewer';
    foreach (us_state_tests() as $st) {
        $s = q1('SELECT * FROM ws_subject WHERE country=? AND slug=?', array($st['cc'], $st['slug']));
        if (!$s) continue;
        $gl = qa('SELECT slug, name FROM ws_grade WHERE country=? AND subject=? ORDER BY sort', array($st['cc'], $st['slug']));
        if (!$gl) continue;
        $ic = '<img src="' . url('assets/states/' . $st['st'] . '.svg') . '" width="44" height="30" alt="' . h($st['state']) . ' flag" loading="lazy">';
        $o .= home_tile($st['cc'], $s, $gl, $ic, $st['state'], $i >= 3 ? ' hm-x' : ($i >= 2 ? ' hm-m' : ''));
        $i++;
    }
    if (!$i) return '';
    $m = sprintf($more, $i);
    return '<h2 class="hm-gh" id="state-tests">State tests</h2><div class="hm-subj hm-st">' . $o . '</div>'
        . '<button type="button" class="hm-more" aria-expanded="false" data-more="' . h($m) . '" data-less="' . h($less) . '"><span>' . h($m) . '</span>'
        . '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg></button>'
        . '<script>document.querySelectorAll(".hm-more").forEach(function(b){if(b.dataset.on)return;b.dataset.on=1;b.addEventListener("click",function(){var w=b.previousElementSibling,o=w.classList.toggle("open");'
        . 'b.querySelector("span").textContent=o?b.dataset.less:b.dataset.more;b.setAttribute("aria-expanded",o)})});</script>';
}

function home_country($c, $subs, $gr, $on) {
    echo '<section class="hm-cty" id="c-' . h($c['code']) . '" data-cc="' . h($c['code']) . '"' . ($on ? '' : ' hidden') . '>';
    echo '<p class="hm-std">' . flag_img($c['code']) . '<b>' . h($c['name']) . '</b><span>' . h($c['standard']) . '</span></p>';
    $skip = array();
    if ($c['code'] === 'us') foreach (us_state_tests() as $st) if ($st['cc'] === 'us') $skip[$st['slug']] = 1;
    echo '<div class="hm-subj">';
    foreach ($subs as $s) {
        if (isset($skip[$s['slug']])) continue;
        $gl = isset($gr[$c['code'] . '/' . $s['slug']]) ? $gr[$c['code'] . '/' . $s['slug']] : array();
        echo home_tile($c['code'], $s, $gl);
    }
    echo '</div>';
    if ($skip) echo home_states($c['lang']);
    echo "</section>\n";
}

