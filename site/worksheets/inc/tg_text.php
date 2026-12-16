<?php
/* Topic-in-grade pages (/{country}/{subject}/topics/{topic}/{grade}/) in languages other than English.
   tg_lang() picks the text set from the country's language ('' = no pages: Japanese, Norwegian, Danish).
   Placeholders: {t} topic, {tl} topic inside a sentence, {g} grade, {gl} grade inside a sentence, {n} number of skills,
   {list} skill names, {paper} A4 / Letter, {std} standard, {codes} " (codes)", {pg}/{pgl}/{plist} grade before, {ng}/{ngl}/{nlist} grade after. */

function tg_lang($country) {
    $l = $country['lang'];
    if (strpos($l, 'en') === 0) return 'en';
    $T = tg_texts();
    if (isset($T[$l])) return $l;
    $b = substr($l, 0, 2);
    return isset($T[$b]) ? $b : '';
}

/* first letter lower case inside a sentence ("Classe quarta" → "classe quarta"), but not "CM1" or German nouns */
function tg_lcf($s, $L) {
    if (in_array($L, array('de', 'id', 'tr', 'ko', 'zh-CN', 'zh-TW', 'th'), true)) return $s;
    $a = mb_substr($s, 0, 1); $b = mb_substr($s, 1, 1);
    if ($b !== '' && mb_strtolower($b) === $b && mb_strtoupper($b) !== $b && mb_strtolower($a) !== $a) return mb_strtolower($a) . mb_substr($s, 1);
    return $s;
}

function tg($key, $vars, $L) {
    $T = tg_texts();
    $s = isset($T[$L][$key]) ? $T[$L][$key] : (isset($T[substr($L, 0, 2)][$key]) ? $T[substr($L, 0, 2)][$key] : $key);
    $r = array();
    foreach ($vars as $k => $v) $r['{' . $k . '}'] = $v;
    $s = strtr($s, $r);
    if ($L === 'fr') $s = preg_replace('/ ([:;?!])/u', "\u{a0}$1", $s);
    return $s;
}

function tg_texts() {
    static $T = null;
    if ($T !== null) return $T;
    $es = array(
        'h1' => '{t} {g}: fichas y ejercicios',
        'title' => '{t} {g}: fichas con soluciones gratis',
        'desc' => 'Fichas gratis ({t}, {g}): {list}. Explicación breve, 100 preguntas por tema y soluciones para imprimir.',
        'intro' => '{t} ({g}): {n} temas – {list}. Cada tema tiene una explicación breve, 100 preguntas que se corrigen al momento y una ficha {paper} para imprimir con las soluciones.',
        'sample' => 'Pregunta de ejemplo', 'show' => 'Ver la respuesta', 'answer' => 'Respuesta:',
        'q_skills' => '¿Qué temas de {tl} se trabajan en {g}?',
        'a_skills' => 'Esta página tiene {n} temas: {list}. Cada uno tiene una explicación breve, 100 preguntas de práctica y una ficha para imprimir con las soluciones.',
        'q_std' => '¿Qué currículo siguen estas fichas?', 'a_std' => 'Siguen: {std}{codes}.',
        'q_around' => '¿Qué se ve antes y después de {g}?', 'a_before' => 'Antes ({pg}): {plist}.', 'a_after' => 'Después ({ng}): {nlist}.',
        'q_how' => '¿Cómo practicar con estas fichas?',
        'a_how' => 'Empieza por el primer tema, lee la explicación breve y responde las preguntas en línea: cada respuesta se corrige al momento con una explicación. Repite las preguntas que fallaste y luego imprime la ficha {paper} para practicar más. Las soluciones están en la última página.',
        'q_free' => '¿Las fichas son gratis?',
        'a_free' => 'Sí. Las explicaciones, la práctica en línea y las fichas con soluciones son gratis, en casa y en clase. No es necesario registrarse.',
        'other' => '{t} en otros cursos', 'all' => 'Todas las fichas: {t}', 'more' => '{t} {g}: explicaciones y preguntas de ejemplo', 'chip' => '{t} {g}',
    );
    $zh = array(
        'h1' => '{g}{t}练习题', 'title' => '{g}{t}练习题（附答案，免费）',
        'desc' => '免费{g}{t}练习题：{list}。每个知识点有简短讲解、100道题和可打印的答案。',
        'intro' => '{g}{t}：共{n}个知识点——{list}。每个知识点都有简短讲解、100道即时批改的题目和可打印的{paper}练习纸（附答案）。',
        'sample' => '例题', 'show' => '查看答案', 'answer' => '答案：',
        'q_skills' => '{g}{t}学哪些内容？', 'a_skills' => '本页有{n}个知识点：{list}。每个知识点都有简短讲解、100道练习题和可打印的练习纸（附答案）。',
        'q_std' => '这些练习题依据什么课程标准？', 'a_std' => '依据{std}{codes}。',
        'q_around' => '前后年级学什么？', 'a_before' => '之前（{pg}）：{plist}。', 'a_after' => '之后（{ng}）：{nlist}。',
        'q_how' => '怎样用这些练习题学习？',
        'a_how' => '从第一个知识点开始，先读简短讲解，再在线做题：每道题都会立即批改并给出解析。重做做错的题，然后打印{paper}练习纸继续练习。答案在最后一页。',
        'q_free' => '这些练习题免费吗？', 'a_free' => '免费。讲解、在线练习和附答案的练习纸在家里和课堂上都可以免费使用，无需注册。',
        'other' => '其他年级的{t}', 'all' => '全部{t}练习题', 'more' => '{g}{t}：讲解和例题', 'chip' => '{g}{t}',
    );
    $T = array(
        'de' => array(
            'h1' => '{t} {g}: Arbeitsblätter und Übungen',
            'title' => '{t} {g}: kostenlose Arbeitsblätter mit Lösungen',
            'desc' => 'Kostenlose Arbeitsblätter ({t}, {g}): {list}. Kurze Erklärung, 100 Übungsaufgaben je Thema und Lösungen zum Ausdrucken.',
            'intro' => '{t} ({g}): {n} Themen – {list}. Zu jedem Thema gibt es eine kurze Erklärung, 100 Aufgaben mit sofortiger Rückmeldung und ein {paper}-Arbeitsblatt mit Lösungen zum Ausdrucken.',
            'sample' => 'Beispielaufgabe', 'show' => 'Lösung anzeigen', 'answer' => 'Lösung:',
            'q_skills' => 'Welche Themen gehören zu {t} ({g})?',
            'a_skills' => 'Diese Seite hat {n} Themen: {list}. Zu jedem Thema gibt es eine kurze Erklärung, 100 Übungsaufgaben und ein Arbeitsblatt mit Lösungen zum Ausdrucken.',
            'q_std' => 'Nach welchem Lehrplan richten sich die Arbeitsblätter?', 'a_std' => 'Sie richten sich nach: {std}{codes}.',
            'q_around' => 'Was kommt davor und danach?', 'a_before' => 'Vorher ({pg}): {plist}.', 'a_after' => 'Danach ({ng}): {nlist}.',
            'q_how' => 'Wie übt man am besten mit diesen Arbeitsblättern?',
            'a_how' => 'Mit dem ersten Thema beginnen, die kurze Erklärung lesen und dann online üben: Jede Antwort wird sofort geprüft, und die Erklärung zeigt den Lösungsweg. Falsche Aufgaben wiederholen und danach das {paper}-Arbeitsblatt ausdrucken. Die Lösungen stehen auf der letzten Seite.',
            'q_free' => 'Sind die Arbeitsblätter kostenlos?',
            'a_free' => 'Ja. Erklärungen, Online-Übungen und Arbeitsblätter mit Lösungen sind für zu Hause und die Schule kostenlos. Eine Anmeldung ist nicht nötig.',
            'other' => '{t} in anderen Klassen', 'all' => 'Alle Arbeitsblätter: {t}', 'more' => '{t} {g}: Erklärungen und Beispielaufgaben', 'chip' => '{t} {g}',
        ),
        'fr' => array(
            'h1' => '{t} {g} : fiches d’exercices',
            'title' => '{t} {g} : fiches d’exercices gratuites et corrigées',
            'desc' => 'Fiches d’exercices gratuites ({t}, {g}) : {list}. Leçon courte, 100 questions par notion et corrigé à imprimer.',
            'intro' => '{t} ({g}) : {n} notions – {list}. Chaque notion a une leçon courte, 100 questions corrigées tout de suite et une fiche {paper} à imprimer avec le corrigé.',
            'sample' => 'Exemple de question', 'show' => 'Voir la réponse', 'answer' => 'Réponse :',
            'q_skills' => 'Quelles notions sont au programme ({t}, {g}) ?',
            'a_skills' => 'Cette page propose {n} notions : {list}. Chacune a une leçon courte, 100 questions d’entraînement et une fiche à imprimer avec le corrigé.',
            'q_std' => 'Sur quel programme s’appuient ces fiches ?', 'a_std' => 'Elles suivent : {std}{codes}.',
            'q_around' => 'Et avant, et après {g} ?', 'a_before' => 'Avant ({pg}) : {plist}.', 'a_after' => 'Après ({ng}) : {nlist}.',
            'q_how' => 'Comment s’entraîner avec ces fiches ?',
            'a_how' => 'Commence par la première notion, lis la leçon courte, puis réponds aux questions en ligne : chaque réponse est corrigée tout de suite avec une explication. Refais les questions ratées, puis imprime la fiche {paper} pour t’entraîner encore. Le corrigé est à la dernière page.',
            'q_free' => 'Ces fiches sont-elles gratuites ?',
            'a_free' => 'Oui. Les leçons, l’entraînement en ligne et les fiches avec corrigé sont gratuits, à la maison comme en classe. Aucune inscription n’est nécessaire.',
            'other' => '{t} dans les autres classes', 'all' => 'Toutes les fiches : {t}', 'more' => '{t} {g} : leçons et exemples de questions', 'chip' => '{t} {g}',
        ),
        'it' => array(
            'h1' => '{t} {gl}: schede ed esercizi',
            'title' => '{t} {gl}: schede ed esercizi con soluzioni gratis',
            'desc' => 'Schede gratuite ({t}, {gl}): {list}. Lezione breve, 100 esercizi per argomento e soluzioni da stampare.',
            'intro' => '{t} ({gl}): {n} argomenti – {list}. Ogni argomento ha una lezione breve, 100 domande con correzione immediata e una scheda {paper} da stampare con le soluzioni.',
            'sample' => 'Esempio di domanda', 'show' => 'Mostra la risposta', 'answer' => 'Risposta:',
            'q_skills' => 'Quali argomenti ci sono ({t}, {gl})?',
            'a_skills' => 'Questa pagina ha {n} argomenti: {list}. Ognuno ha una lezione breve, 100 esercizi e una scheda da stampare con le soluzioni.',
            'q_std' => 'Quale programma seguono queste schede?', 'a_std' => 'Seguono: {std}{codes}.',
            'q_around' => 'Che cosa viene prima e dopo?', 'a_before' => 'Prima ({pgl}): {plist}.', 'a_after' => 'Dopo ({ngl}): {nlist}.',
            'q_how' => 'Come esercitarsi con queste schede?',
            'a_how' => 'Inizia dal primo argomento, leggi la lezione breve e rispondi alle domande online: ogni risposta viene corretta subito con una spiegazione. Rifai le domande sbagliate, poi stampa la scheda {paper} per esercitarti ancora. Le soluzioni sono nell’ultima pagina.',
            'q_free' => 'Le schede sono gratuite?',
            'a_free' => 'Sì. Le lezioni, gli esercizi online e le schede con le soluzioni sono gratuiti, a casa e in classe. Non serve registrarsi.',
            'other' => '{t} nelle altre classi', 'all' => 'Tutte le schede: {t}', 'more' => '{t} {gl}: lezioni ed esempi di domande', 'chip' => '{t} {gl}',
        ),
        'es' => $es,
        'es-MX' => array_merge($es, array(
            'h1' => '{t} {g}: ejercicios y hojas de trabajo', 'title' => '{t} {g}: ejercicios con respuestas gratis',
            'desc' => 'Ejercicios gratis ({t}, {g}): {list}. Explicación breve, 100 preguntas por tema y respuestas para imprimir.',
            'other' => '{t} en otros grados',
        )),
        'es-AR' => array_merge($es, array(
            'a_how' => 'Empezá por el primer tema, leé la explicación breve y respondé las preguntas en línea: cada respuesta se corrige al momento con una explicación. Repetí las preguntas que fallaste y después imprimí la ficha {paper} para practicar más. Las respuestas están en la última página.',
            'other' => '{t} en otros años',
        )),
        'pt-BR' => array(
            'h1' => '{t} {g}: atividades e exercícios',
            'title' => '{t} {g}: atividades com gabarito grátis',
            'desc' => 'Atividades grátis ({t}, {g}): {list}. Explicação curta, 100 questões por tema e gabarito para imprimir.',
            'intro' => '{t} ({g}): {n} temas – {list}. Cada tema tem uma explicação curta, 100 questões com correção na hora e uma atividade {paper} para imprimir com gabarito.',
            'sample' => 'Exemplo de questão', 'show' => 'Ver a resposta', 'answer' => 'Resposta:',
            'q_skills' => 'O que se estuda de {tl} – {g}?',
            'a_skills' => 'Esta página tem {n} temas: {list}. Cada um tem uma explicação curta, 100 questões de prática e uma atividade para imprimir com gabarito.',
            'q_std' => 'Qual currículo essas atividades seguem?', 'a_std' => 'Elas seguem: {std}{codes}.',
            'q_around' => 'O que vem antes e depois?', 'a_before' => 'Antes ({pg}): {plist}.', 'a_after' => 'Depois ({ng}): {nlist}.',
            'q_how' => 'Como praticar com essas atividades?',
            'a_how' => 'Comece pelo primeiro tema, leia a explicação curta e responda às questões on-line: cada resposta é corrigida na hora, com explicação. Refaça as questões que errou e depois imprima a atividade {paper} para praticar mais. O gabarito está na última página.',
            'q_free' => 'As atividades são grátis?',
            'a_free' => 'Sim. As explicações, a prática on-line e as atividades com gabarito são grátis, em casa e na escola. Não é preciso cadastro.',
            'other' => '{t} em outros anos', 'all' => 'Todas as atividades: {t}', 'more' => '{t} {g}: explicações e exemplos de questões', 'chip' => '{t} {g}',
        ),
        'nl' => array(
            'h1' => '{t} {gl}: werkbladen en oefeningen',
            'title' => '{t} {gl}: gratis werkbladen met antwoorden',
            'desc' => 'Gratis werkbladen ({t}, {gl}): {list}. Korte uitleg, 100 oefenvragen per onderwerp en antwoorden om te printen.',
            'intro' => '{t} ({gl}): {n} onderwerpen – {list}. Elk onderwerp heeft een korte uitleg, 100 vragen die meteen worden nagekeken en een {paper}-werkblad om te printen met de antwoorden.',
            'sample' => 'Voorbeeldvraag', 'show' => 'Toon het antwoord', 'answer' => 'Antwoord:',
            'q_skills' => 'Welke onderwerpen komen aan bod bij {tl} ({gl})?',
            'a_skills' => 'Deze pagina heeft {n} onderwerpen: {list}. Bij elk onderwerp horen een korte uitleg, 100 oefenvragen en een werkblad om te printen met de antwoorden.',
            'q_std' => 'Welk leerplan volgen deze werkbladen?', 'a_std' => 'Ze volgen: {std}{codes}.',
            'q_around' => 'Wat komt ervoor en erna?', 'a_before' => 'Ervoor ({pgl}): {plist}.', 'a_after' => 'Erna ({ngl}): {nlist}.',
            'q_how' => 'Hoe oefen je met deze werkbladen?',
            'a_how' => 'Begin bij het eerste onderwerp, lees de korte uitleg en beantwoord de vragen online: elk antwoord wordt meteen nagekeken, met uitleg. Maak de foute vragen opnieuw en print daarna het {paper}-werkblad om verder te oefenen. De antwoorden staan op de laatste pagina.',
            'q_free' => 'Zijn de werkbladen gratis?',
            'a_free' => 'Ja. De uitleg, het online oefenen en de werkbladen met antwoorden zijn gratis, thuis en in de klas. Je hoeft geen account te maken.',
            'other' => '{t} in andere jaren', 'all' => 'Alle werkbladen: {t}', 'more' => '{t} {gl}: uitleg en voorbeeldvragen', 'chip' => '{t} {gl}',
        ),
        'pl' => array(
            'h1' => '{t} – {gl}: karty pracy i ćwiczenia',
            'title' => '{t} – {gl}: darmowe karty pracy z odpowiedziami',
            'desc' => 'Darmowe karty pracy ({t}, {gl}): {list}. Krótkie wyjaśnienie, 100 pytań do każdego tematu i odpowiedzi do druku.',
            'intro' => '{t} ({gl}) – tematy: {list}. Każdy temat ma krótkie wyjaśnienie, 100 pytań sprawdzanych od razu i kartę pracy {paper} do druku z odpowiedziami.',
            'sample' => 'Przykładowe pytanie', 'show' => 'Pokaż odpowiedź', 'answer' => 'Odpowiedź:',
            'q_skills' => 'Jakie tematy są na tej stronie ({t}, {gl})?',
            'a_skills' => 'Na tej stronie są tematy: {list}. Każdy ma krótkie wyjaśnienie, 100 pytań do ćwiczeń i kartę pracy do druku z odpowiedziami.',
            'q_std' => 'Na czym opierają się te karty pracy?', 'a_std' => 'Podstawa: {std}{codes}.',
            'q_around' => 'Co jest wcześniej, a co później?', 'a_before' => 'Wcześniej ({pgl}): {plist}.', 'a_after' => 'Później ({ngl}): {nlist}.',
            'q_how' => 'Jak ćwiczyć z tymi kartami pracy?',
            'a_how' => 'Zacznij od pierwszego tematu, przeczytaj krótkie wyjaśnienie i odpowiadaj na pytania online: każda odpowiedź jest od razu sprawdzana i wyjaśniona. Powtórz pytania z błędami, a potem wydrukuj kartę pracy {paper}, żeby poćwiczyć więcej. Odpowiedzi są na ostatniej stronie.',
            'q_free' => 'Czy karty pracy są darmowe?',
            'a_free' => 'Tak. Wyjaśnienia, ćwiczenia online i karty pracy z odpowiedziami są darmowe, w domu i w szkole. Nie trzeba zakładać konta.',
            'other' => '{t} w innych klasach', 'all' => 'Wszystkie karty pracy: {t}', 'more' => '{t} – {gl}: wyjaśnienia i przykładowe pytania', 'chip' => '{t} – {gl}',
        ),
        'sv' => array(
            'h1' => '{t} {gl}: arbetsblad och övningar',
            'title' => '{t} {gl}: gratis arbetsblad med facit',
            'desc' => 'Gratis arbetsblad ({t}, {gl}): {list}. Kort genomgång, 100 övningsfrågor per moment och facit att skriva ut.',
            'intro' => '{t} ({gl}): {n} moment – {list}. Varje moment har en kort genomgång, 100 frågor som rättas direkt och ett arbetsblad i {paper} att skriva ut med facit.',
            'sample' => 'Exempelfråga', 'show' => 'Visa svaret', 'answer' => 'Svar:',
            'q_skills' => 'Vilka moment ingår i {tl} ({gl})?',
            'a_skills' => 'Sidan har {n} moment: {list}. Varje moment har en kort genomgång, 100 övningsfrågor och ett arbetsblad med facit att skriva ut.',
            'q_std' => 'Vilken kursplan följer arbetsbladen?', 'a_std' => 'De följer: {std}{codes}.',
            'q_around' => 'Vad kommer före och efter?', 'a_before' => 'Före ({pgl}): {plist}.', 'a_after' => 'Efter ({ngl}): {nlist}.',
            'q_how' => 'Hur övar man med arbetsbladen?',
            'a_how' => 'Börja med det första momentet, läs den korta genomgången och svara på frågorna online: varje svar rättas direkt med en förklaring. Gör om frågorna du svarade fel på och skriv sedan ut arbetsbladet i {paper} för att öva mer. Facit finns på sista sidan.',
            'q_free' => 'Är arbetsbladen gratis?',
            'a_free' => 'Ja. Genomgångarna, övningarna online och arbetsbladen med facit är gratis, hemma och i skolan. Du behöver inte skapa något konto.',
            'other' => '{t} i andra årskurser', 'all' => 'Alla arbetsblad: {t}', 'more' => '{t} {gl}: genomgång och exempelfrågor', 'chip' => '{t} {gl}',
        ),
        'tr' => array(
            'h1' => '{g} {t}: çalışma kâğıtları ve testler',
            'title' => '{g} {t}: ücretsiz cevaplı çalışma kâğıtları',
            'desc' => 'Ücretsiz çalışma kâğıtları ({g}, {t}): {list}. Kısa konu anlatımı, her konuda 100 soru ve yazdırılabilir cevap anahtarı.',
            'intro' => '{g} {t}: {n} konu – {list}. Her konuda kısa bir konu anlatımı, anında kontrol edilen 100 soru ve cevap anahtarıyla yazdırılabilir {paper} çalışma kâğıdı var.',
            'sample' => 'Örnek soru', 'show' => 'Cevabı göster', 'answer' => 'Cevap:',
            'q_skills' => '{g} {t} hangi konuları içerir?',
            'a_skills' => 'Bu sayfada {n} konu var: {list}. Her birinde kısa bir konu anlatımı, 100 alıştırma sorusu ve cevap anahtarıyla yazdırılabilir bir çalışma kâğıdı bulunur.',
            'q_std' => 'Bu çalışma kâğıtları hangi programa göre hazırlandı?', 'a_std' => 'Şu programa göre hazırlandı: {std}{codes}.',
            'q_around' => 'Öncesinde ve sonrasında neler var?', 'a_before' => 'Önce ({pg}): {plist}.', 'a_after' => 'Sonra ({ng}): {nlist}.',
            'q_how' => 'Bu çalışma kâğıtlarıyla nasıl çalışılır?',
            'a_how' => 'İlk konudan başla, kısa konu anlatımını oku ve soruları çevrim içi çöz: her cevap hemen kontrol edilir ve açıklaması gösterilir. Yanlış yaptığın soruları tekrar çöz, sonra daha fazla alıştırma için {paper} çalışma kâğıdını yazdır. Cevap anahtarı son sayfadadır.',
            'q_free' => 'Çalışma kâğıtları ücretsiz mi?',
            'a_free' => 'Evet. Konu anlatımları, çevrim içi alıştırmalar ve cevap anahtarlı çalışma kâğıtları evde ve sınıfta ücretsizdir. Üyelik gerekmez.',
            'other' => 'Diğer sınıflarda {t}', 'all' => 'Tüm çalışma kâğıtları: {t}', 'more' => '{g} {t}: konu anlatımı ve örnek sorular', 'chip' => '{g} {t}',
        ),
        'id' => array(
            'h1' => '{t} {g}: latihan soal dan lembar kerja',
            'title' => '{t} {g}: latihan soal gratis dengan kunci jawaban',
            'desc' => 'Latihan soal gratis ({t}, {g}): {list}. Penjelasan singkat, 100 soal per materi, dan lembar kerja dengan kunci jawaban untuk dicetak.',
            'intro' => '{t} {g}: {n} materi – {list}. Setiap materi punya penjelasan singkat, 100 soal yang langsung dikoreksi, dan lembar kerja {paper} dengan kunci jawaban untuk dicetak.',
            'sample' => 'Contoh soal', 'show' => 'Lihat jawaban', 'answer' => 'Jawaban:',
            'q_skills' => 'Materi apa saja yang ada di {t} {g}?',
            'a_skills' => 'Halaman ini berisi {n} materi: {list}. Setiap materi punya penjelasan singkat, 100 soal latihan, dan lembar kerja dengan kunci jawaban.',
            'q_std' => 'Kurikulum apa yang diikuti?', 'a_std' => 'Mengikuti: {std}{codes}.',
            'q_around' => 'Apa yang dipelajari sebelum dan sesudahnya?', 'a_before' => 'Sebelumnya ({pg}): {plist}.', 'a_after' => 'Sesudahnya ({ng}): {nlist}.',
            'q_how' => 'Bagaimana cara berlatih dengan lembar kerja ini?',
            'a_how' => 'Mulailah dari materi pertama, baca penjelasan singkatnya, lalu kerjakan soalnya secara online: setiap jawaban langsung dikoreksi dan dijelaskan. Ulangi soal yang salah, lalu cetak lembar kerja {paper} untuk berlatih lagi. Kunci jawaban ada di halaman terakhir.',
            'q_free' => 'Apakah lembar kerjanya gratis?',
            'a_free' => 'Ya. Penjelasan, latihan online, dan lembar kerja dengan kunci jawaban gratis untuk di rumah dan di kelas. Tidak perlu mendaftar.',
            'other' => '{t} di kelas lain', 'all' => 'Semua lembar kerja: {t}', 'more' => '{t} {g}: penjelasan dan contoh soal', 'chip' => '{t} {g}',
        ),
        'vi' => array(
            'h1' => '{t} {gl}: phiếu bài tập có đáp án',
            'title' => '{t} {gl}: phiếu bài tập có đáp án miễn phí',
            'desc' => 'Phiếu bài tập miễn phí ({t}, {gl}): {list}. Phần giải thích ngắn, 100 câu hỏi mỗi bài và đáp án để in.',
            'intro' => '{t} {gl}: {n} bài – {list}. Mỗi bài có phần giải thích ngắn, 100 câu hỏi được chấm ngay và phiếu bài tập khổ {paper} kèm đáp án để in.',
            'sample' => 'Câu hỏi ví dụ', 'show' => 'Xem đáp án', 'answer' => 'Đáp án:',
            'q_skills' => '{t} {gl} gồm những bài nào?',
            'a_skills' => 'Trang này có {n} bài: {list}. Mỗi bài có phần giải thích ngắn, 100 câu hỏi luyện tập và phiếu bài tập kèm đáp án để in.',
            'q_std' => 'Các phiếu bài tập này theo chương trình nào?', 'a_std' => 'Theo: {std}{codes}.',
            'q_around' => 'Trước và sau đó học gì?', 'a_before' => 'Trước đó ({pgl}): {plist}.', 'a_after' => 'Sau đó ({ngl}): {nlist}.',
            'q_how' => 'Luyện tập với các phiếu bài tập này như thế nào?',
            'a_how' => 'Bắt đầu từ bài đầu tiên, đọc phần giải thích ngắn rồi làm bài trực tuyến: mỗi câu trả lời được chấm ngay và có giải thích. Làm lại các câu sai, sau đó in phiếu bài tập khổ {paper} để luyện thêm. Đáp án ở trang cuối.',
            'q_free' => 'Các phiếu bài tập có miễn phí không?',
            'a_free' => 'Có. Phần giải thích, bài luyện tập trực tuyến và phiếu bài tập có đáp án đều miễn phí, ở nhà hay ở lớp. Không cần đăng ký.',
            'other' => '{t} ở các lớp khác', 'all' => 'Tất cả phiếu bài tập: {t}', 'more' => '{t} {gl}: giải thích và câu hỏi ví dụ', 'chip' => '{t} {gl}',
        ),
        'th' => array(
            'h1' => '{t} {g} แบบฝึกหัดพร้อมเฉลย', 'title' => '{t} {g} แบบฝึกหัดพร้อมเฉลย ฟรี',
            'desc' => 'แบบฝึกหัดฟรี ({t} {g}): {list} มีคำอธิบายสั้น ๆ คำถาม 100 ข้อต่อเรื่อง และเฉลยสำหรับพิมพ์',
            'intro' => '{t} {g}: {n} เรื่อง – {list} แต่ละเรื่องมีคำอธิบายสั้น ๆ คำถาม 100 ข้อที่ตรวจคำตอบทันที และแบบฝึกหัดขนาด {paper} พร้อมเฉลยสำหรับพิมพ์',
            'sample' => 'ตัวอย่างคำถาม', 'show' => 'ดูคำตอบ', 'answer' => 'คำตอบ:',
            'q_skills' => '{t} {g} มีเรื่องอะไรบ้าง',
            'a_skills' => 'หน้านี้มี {n} เรื่อง ได้แก่ {list} แต่ละเรื่องมีคำอธิบายสั้น ๆ คำถาม 100 ข้อ และแบบฝึกหัดพร้อมเฉลยสำหรับพิมพ์',
            'q_std' => 'แบบฝึกหัดนี้อิงหลักสูตรอะไร', 'a_std' => 'อิงตาม {std}{codes}',
            'q_around' => 'ก่อนและหลังชั้นนี้เรียนอะไร', 'a_before' => 'ก่อนหน้า ({pg}): {plist}', 'a_after' => 'ถัดไป ({ng}): {nlist}',
            'q_how' => 'ฝึกกับแบบฝึกหัดนี้อย่างไร',
            'a_how' => 'เริ่มจากเรื่องแรก อ่านคำอธิบายสั้น ๆ แล้วตอบคำถามออนไลน์ ทุกคำตอบจะตรวจทันทีพร้อมคำอธิบาย ทำข้อที่ผิดซ้ำ แล้วพิมพ์แบบฝึกหัดขนาด {paper} เพื่อฝึกเพิ่ม เฉลยอยู่หน้าสุดท้าย',
            'q_free' => 'แบบฝึกหัดนี้ฟรีหรือไม่',
            'a_free' => 'ฟรี คำอธิบาย แบบฝึกออนไลน์ และแบบฝึกหัดพร้อมเฉลยใช้ได้ฟรีทั้งที่บ้านและในห้องเรียน ไม่ต้องสมัครสมาชิก',
            'other' => '{t} ชั้นอื่น', 'all' => 'แบบฝึกหัด{t}ทั้งหมด', 'more' => '{t} {g}: คำอธิบายและตัวอย่างคำถาม', 'chip' => '{t} {g}',
        ),
        'ko' => array(
            'h1' => '{g} {t} 학습지', 'title' => '{g} {t} 학습지 (정답 포함, 무료)',
            'desc' => '{g} {t} 무료 학습지: {list}. 짧은 설명, 단원마다 100문제, 인쇄용 정답지.',
            'intro' => '{g} {t}: {n}개 단원 – {list}. 단원마다 짧은 설명, 바로 채점되는 100문제, 정답이 있는 {paper} 인쇄용 학습지가 있습니다.',
            'sample' => '예시 문제', 'show' => '정답 보기', 'answer' => '정답:',
            'q_skills' => '{g} {t}에서는 무엇을 배우나요?',
            'a_skills' => '이 페이지에는 {n}개 단원이 있습니다: {list}. 단원마다 짧은 설명, 연습 문제 100개, 정답이 있는 인쇄용 학습지가 있습니다.',
            'q_std' => '이 학습지는 어떤 교육과정을 따르나요?', 'a_std' => '{std}{codes}에 맞추었습니다.',
            'q_around' => '앞뒤 학년에서는 무엇을 배우나요?', 'a_before' => '이전 ({pg}): {plist}.', 'a_after' => '다음 ({ng}): {nlist}.',
            'q_how' => '이 학습지로 어떻게 공부하나요?',
            'a_how' => '첫 단원부터 시작해 짧은 설명을 읽고 온라인으로 문제를 푸세요. 답은 바로 채점되고 풀이가 나옵니다. 틀린 문제를 다시 풀고, {paper} 학습지를 인쇄해 더 연습하세요. 정답은 마지막 페이지에 있습니다.',
            'q_free' => '학습지는 무료인가요?',
            'a_free' => '네. 설명, 온라인 연습, 정답이 있는 학습지 모두 집과 교실에서 무료로 쓸 수 있습니다. 가입할 필요가 없습니다.',
            'other' => '다른 학년의 {t}', 'all' => '{t} 학습지 전체', 'more' => '{g} {t}: 설명과 예시 문제', 'chip' => '{g} {t}',
        ),
        'zh-CN' => $zh,
        'zh-TW' => array(
            'h1' => '{g}{t}練習題', 'title' => '{g}{t}練習題（附答案，免費）',
            'desc' => '免費{g}{t}練習題：{list}。每個單元有簡短說明、100題練習和可列印的答案。',
            'intro' => '{g}{t}：共{n}個單元——{list}。每個單元都有簡短說明、100題立即批改的題目和可列印的{paper}學習單（附答案）。',
            'sample' => '例題', 'show' => '查看答案', 'answer' => '答案：',
            'q_skills' => '{g}{t}學哪些內容？', 'a_skills' => '本頁有{n}個單元：{list}。每個單元都有簡短說明、100題練習題和可列印的學習單（附答案）。',
            'q_std' => '這些練習題依據什麼課綱？', 'a_std' => '依據{std}{codes}。',
            'q_around' => '前後年級學什麼？', 'a_before' => '之前（{pg}）：{plist}。', 'a_after' => '之後（{ng}）：{nlist}。',
            'q_how' => '怎麼用這些練習題學習？',
            'a_how' => '從第一個單元開始，先讀簡短說明，再線上作答：每題都會立即批改並附上解說。重做答錯的題目，再列印{paper}學習單繼續練習。答案在最後一頁。',
            'q_free' => '這些練習題免費嗎？', 'a_free' => '免費。說明、線上練習和附答案的學習單在家和課堂都能免費使用，不需註冊。',
            'other' => '其他年級的{t}', 'all' => '全部{t}練習題', 'more' => '{g}{t}：說明與例題', 'chip' => '{g}{t}',
        ),
    );
    return $T;
}
