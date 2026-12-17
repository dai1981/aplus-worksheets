<?php
/* /worksheets/{country}/{subject}/topics/{topic}/ : every skill on one topic, lowest grade first */
require_once __DIR__ . '/../inc/topics.php';
$country = get_country($seg[0]);
$subject = $country ? get_subject($seg[0], $seg[1]) : null;
if (!$subject) not_found();
T(array($country['lang']));
$country['standard'] = subject_standard($country, $seg[1]);
$defs = topic_defs($seg[0], $seg[1]);
$all = topics_for($seg[0], $seg[1]);
if (!isset($all[$seg[3]])) not_found();
$tk = $seg[3];
$units = $all[$tk];
$name = topic_name($defs[$tk], $seg[0]);
$lc = topic_lc($name);
$range = topic_range($units);
$sbase = $seg[0] . '/' . $seg[1] . '/';
$path = $sbase . 'topics/' . $tk . '/';
$paper = $country['paper'] === 'letter' ? ($country['lang'] === 'es-MX' ? 'tamaño carta' : 'Letter') : 'A4';
$crumbs = array(array(T('worksheets'), ''), array($country['name'], $seg[0] . '/'),
                array($subject['name'], $sbase), array($name, $path));

$groups = array();
foreach ($units as $u) $groups[$u['grade']][] = $u;
$gnames = array();
foreach ($units as $u) $gnames[$u['grade']] = $u['grade_name'];
$titles = array();
foreach ($units as $u) $titles[] = $u['short_title'];
$first = $units[0]; $last = $units[count($units) - 1];

$zh = strpos($country['lang'], 'zh') === 0;   // zh-TW and zh-CN (zt() converts the text for zh-CN)
$ko = $country['lang'] === 'ko';
$idn = $country['lang'] === 'id';
$trk = $country['lang'] === 'tr';
$sv = $country['lang'] === 'sv';
$vi = $country['lang'] === 'vi';
$th = $country['lang'] === 'th';
$nl = $country['lang'] === 'nl';
$pl = $country['lang'] === 'pl';
$de = $country['lang'] === 'de';
$fr = $country['lang'] === 'fr';
$it = $country['lang'] === 'it';
$pt = $country['lang'] === 'pt-BR';
$es = strpos($country['lang'], 'es') === 0;
if ($pl) {
    $n = count($units); $tem = $n . (($n % 10 >= 2 && $n % 10 <= 4 && ($n % 100 < 12 || $n % 100 > 14)) ? ' tematy' : ' tematów');
    $faq = array(
        array('q' => 'Jakie karty pracy z działu „' . $name . '” są na tej stronie?',
              'a' => 'Na stronie są ' . $tem . ' (' . $range . '): '
                   . implode(', ', array_slice($titles, 0, 6)) . (count($titles) > 6 ? ' i więcej' : '') . '.'),
        array('q' => 'W której klasie pojawia się ten dział według podstawy programowej?',
              'a' => 'Dział zaczyna się w ' . preg_replace('/^Klasa/u', 'klasie', $first['grade_name']) . ' tematem „' . $first['short_title'] . '”'
                   . ($first['grade'] === $last['grade'] ? '.' : ' i trwa do ' . preg_replace('/^Klasa/u', 'klasy', $last['grade_name']) . ' (temat „' . $last['short_title'] . '”).')),
        array('q' => 'Jak korzystać z kart pracy?',
              'a' => 'Wybierz temat dla swojej klasy, przeczytaj krótkie wyjaśnienie i rozwiąż 5 serii po 20 pytań. '
                   . 'Każda odpowiedź jest sprawdzana od razu. Jeśli chcesz poćwiczyć więcej, wydrukuj kartę pracy w formacie ' . $paper . '. Odpowiedzi są na ostatniej stronie.'),
        array('q' => 'Czy karty pracy są bezpłatne?',
              'a' => 'Tak. Wyjaśnienia, ćwiczenia online i karty pracy z odpowiedziami są bezpłatne do użytku w domu i w szkole. Nie trzeba się logować.'),
    );
} elseif ($nl) {
    $faq = array(
        array('q' => 'Welke werkbladen over ' . mb_strtolower($name) . ' staan op deze pagina?',
              'a' => 'Er zijn ' . count($units) . ' onderwerpen voor ' . mb_strtolower($range) . ': '
                   . implode(', ', array_slice($titles, 0, 6)) . (count($titles) > 6 ? ' en meer' : '') . '.'),
        array('q' => 'In welke groep komt dit aan bod volgens de ' . $country['standard'] . '?',
              'a' => 'Het thema begint in ' . mb_strtolower($first['grade_name']) . ' met ' . mb_strtolower($first['short_title'])
                   . ($first['grade'] === $last['grade'] ? '.' : ' en loopt door tot ' . mb_strtolower($last['grade_name']) . ' met ' . mb_strtolower($last['short_title']) . '.')),
        array('q' => 'Hoe gebruikt mijn kind de werkbladen?',
              'a' => 'Kies een onderwerp voor de juiste groep, lees de korte uitleg en maak de 5 rondes van 20 vragen. '
                   . 'Elk antwoord wordt meteen nagekeken. Wil je meer oefenen, print dan het werkblad op ' . $paper . '. De antwoorden staan op de laatste pagina.'),
        array('q' => 'Zijn de werkbladen gratis?',
              'a' => 'Ja. De uitleg, de online oefeningen en de werkbladen met antwoorden zijn gratis te gebruiken, thuis en op school. Inloggen is niet nodig.'),
    );
} elseif ($th) {
    $faq = array(
        array('q' => 'หน้านี้มีแบบฝึกหัด' . $name . ' เรื่องใดบ้าง',
              'a' => 'มี ' . count($units) . ' เรื่อง (' . $range . '): '
                   . implode(' ', array_slice($titles, 0, 6)) . (count($titles) > 6 ? ' และเรื่องอื่น ๆ' : '')),
        array('q' => 'ตาม' . $country['standard'] . ' หัวข้อนี้เรียนชั้นใด',
              'a' => 'หัวข้อนี้เริ่มที่ชั้น' . $first['grade_name'] . ' เรื่อง' . $first['short_title']
                   . ($first['grade'] === $last['grade'] ? '' : ' และต่อเนื่องถึงชั้น' . $last['grade_name'] . ' เรื่อง' . $last['short_title'])),
        array('q' => 'ควรใช้แบบฝึกหัดเหล่านี้อย่างไร',
              'a' => 'เลือกเรื่องให้ตรงกับชั้นเรียน อ่านบทเรียนสั้น ๆ แล้วทำแบบฝึก 5 ชุด ชุดละ 20 ข้อ '
                   . 'ทุกข้อตรวจคำตอบทันที ถ้าต้องการฝึกเพิ่ม พิมพ์ใบงานขนาด ' . $paper . ' ได้ เฉลยอยู่หน้าสุดท้าย'),
        array('q' => 'แบบฝึกหัดเหล่านี้ใช้ฟรีหรือไม่',
              'a' => 'ฟรี บทเรียน แบบฝึกออนไลน์ และใบงานพร้อมเฉลยใช้ได้ฟรีทั้งที่บ้านและที่โรงเรียน ไม่ต้องสมัครสมาชิก'),
    );
} elseif ($vi) {
    $faq = array(
        array('q' => 'Trang này có những phiếu bài tập ' . mb_strtolower($name) . ' nào?',
              'a' => 'Có ' . count($units) . ' bài ' . $range . ': '
                   . implode(', ', array_slice($titles, 0, 6)) . (count($titles) > 6 ? ' và các bài khác' : '') . '.'),
        array('q' => 'Theo ' . $country['standard'] . ', chủ đề này học ở lớp nào?',
              'a' => 'Chủ đề bắt đầu ở ' . mb_strtolower($first['grade_name']) . ' với bài ' . mb_strtolower($first['short_title'])
                   . ($first['grade'] === $last['grade'] ? '.' : ' và tiếp tục đến ' . mb_strtolower($last['grade_name']) . ' với bài ' . mb_strtolower($last['short_title']) . '.')),
        array('q' => 'Con tôi nên dùng các phiếu bài tập này thế nào?',
              'a' => 'Chọn bài đúng lớp, đọc phần bài học ngắn rồi làm 5 lượt, mỗi lượt 20 câu. '
                   . 'Mỗi câu được chấm ngay. Muốn luyện thêm, hãy in phiếu bài tập khổ ' . $paper . '; đáp án ở trang cuối.'),
        array('q' => 'Các phiếu bài tập này có miễn phí không?',
              'a' => 'Có. Bài học, luyện tập trực tuyến và phiếu bài tập có đáp án đều miễn phí, dùng ở nhà và ở trường. Không cần đăng ký.'),
    );
} elseif ($sv) {
    $faq = array(
        array('q' => 'Vilka arbetsblad om ' . mb_strtolower($name) . ' finns på sidan?',
              'a' => 'Det finns ' . count($units) . ' områden för ' . mb_strtolower($range) . ': '
                   . implode(', ', array_slice($titles, 0, 6)) . (count($titles) > 6 ? ' med flera' : '') . '.'),
        array('q' => 'I vilken årskurs kommer det här i ' . $country['standard'] . '?',
              'a' => 'Temat börjar i ' . mb_strtolower($first['grade_name']) . ' med ' . mb_strtolower($first['short_title'])
                   . ($first['grade'] === $last['grade'] ? '.' : ' och fortsätter till ' . mb_strtolower($last['grade_name']) . ' med ' . mb_strtolower($last['short_title']) . '.')),
        array('q' => 'Hur använder mitt barn arbetsbladen?',
              'a' => 'Välj ett område för rätt årskurs, läs den korta genomgången och gör de 5 omgångarna med 20 uppgifter. '
                   . 'Varje svar rättas direkt. Vill du öva mer kan du skriva ut arbetsbladet i ' . $paper . '. Facit finns på sista sidan.'),
        array('q' => 'Är arbetsbladen gratis?',
              'a' => 'Ja. Genomgångar, övningar på nätet och arbetsblad med facit är gratis att använda hemma och i skolan. Ingen inloggning behövs.'),
    );
} elseif ($trk) {
    $faq = array(
        array('q' => 'Bu sayfada hangi ' . $name . ' çalışma kâğıtları var?',
              'a' => $range . ' için ' . count($units) . ' konu var: '
                   . implode(', ', array_slice($titles, 0, 6)) . (count($titles) > 6 ? ' ve diğerleri' : '') . '.'),
        array('q' => $country['standard'] . ' programında bu konu hangi sınıfta işlenir?',
              'a' => 'Bu konu ' . $first['grade_name'] . ' düzeyinde ' . $first['short_title'] . ' ile başlar'
                   . ($first['grade'] === $last['grade'] ? '.' : ' ve ' . $last['grade_name'] . ' düzeyinde ' . $last['short_title'] . ' ile devam eder.')),
        array('q' => 'Çocuğum bu çalışma kâğıtlarını nasıl kullanmalı?',
              'a' => 'Sınıfına uygun konuyu seçsin, kısa konu anlatımını okusun, sonra 20 soruluk 5 seti çözsün. '
                   . 'Her cevap hemen kontrol edilir. Ek alıştırma için ' . $paper . ' çalışma kâğıdını yazdırabilirsiniz; cevap anahtarı son sayfadadır.'),
        array('q' => 'Bu çalışma kâğıtları ücretsiz mi?',
              'a' => 'Evet. Konu anlatımları, çevrim içi alıştırmalar ve cevap anahtarlı çalışma kâğıtları evde ve sınıfta ücretsiz kullanılabilir. Üyelik gerekmez.'),
    );
} elseif ($idn) {
    $faq = array(
        array('q' => 'Lembar kerja ' . $name . ' apa saja yang ada di halaman ini?',
              'a' => 'Ada ' . count($units) . ' materi ' . $name . ' untuk ' . $range . ': '
                   . implode(', ', array_slice($titles, 0, 6)) . (count($titles) > 6 ? ', dan lainnya' : '') . '.'),
        array('q' => 'Di kelas berapa ' . $name . ' dipelajari menurut ' . $country['standard'] . '?',
              'a' => 'Topik ini dimulai di ' . $first['grade_name'] . ' dengan materi ' . $first['short_title']
                   . ($first['grade'] === $last['grade'] ? '.' : ' dan berlanjut sampai ' . $last['grade_name'] . ' dengan materi ' . $last['short_title'] . '.')),
        array('q' => 'Bagaimana anak saya sebaiknya memakai lembar kerja ini?',
              'a' => 'Pilih materi sesuai kelasnya, baca penjelasan singkatnya, lalu kerjakan 5 set latihan yang masing-masing berisi 20 soal. '
                   . 'Setiap jawaban langsung diperiksa. Untuk latihan tambahan, cetak lembar kerja ukuran ' . $paper . '; kunci jawaban ada di halaman terakhir.'),
        array('q' => 'Apakah lembar kerja ini gratis?',
              'a' => 'Ya. Penjelasan, latihan online, dan lembar kerja cetak dengan kunci jawaban gratis dipakai di rumah dan di kelas. Tidak perlu mendaftar.'),
    );
} elseif ($es) {
    $faq = array(
        array('q' => '¿Qué fichas sobre «' . $name . '» hay aquí?',
              'a' => 'Hay ' . count($units) . ' temas, ' . $range . ': '
                   . implode(', ', array_slice($titles, 0, 6)) . (count($titles) > 6 ? ', etc.' : '.')),
        array('q' => '¿En qué curso se estudia este tema?',
              'a' => 'El tema empieza en ' . $first['grade_name'] . ' con «' . $first['short_title'] . '»'
                   . ($first['grade'] === $last['grade'] ? '.' : ' y llega hasta ' . $last['grade_name'] . ' con «' . $last['short_title'] . '».')),
        array('q' => '¿Cómo puede practicar mi hijo con estas fichas?',
              'a' => 'Elige el tema de su curso, lee la lección breve y haz las 5 series de 20 ejercicios. '
                   . 'Cada respuesta se corrige al momento. Para practicar más, imprime la ficha en ' . $paper . ': las soluciones están en la última página.'),
        array('q' => '¿Las fichas son gratis?',
              'a' => 'Sí. Las lecciones, los ejercicios en línea y las fichas con soluciones son gratis para usar en casa y en el aula. No hace falta registrarse.'),
    );
} elseif ($pt) {
    $faq = array(
        array('q' => 'Quais atividades sobre « ' . $name . ' » há aqui?',
              'a' => 'Há ' . count($units) . ' conteúdos, ' . $range . ': '
                   . implode(', ', array_slice($titles, 0, 6)) . (count($titles) > 6 ? ' etc.' : '.')),
        array('q' => 'Em que ano esse tema é estudado?',
              'a' => 'O tema começa no ' . $first['grade_name'] . ' com « ' . $first['short_title'] . ' »'
                   . ($first['grade'] === $last['grade'] ? '.' : ' e vai até o ' . $last['grade_name'] . ' com « ' . $last['short_title'] . ' ».')),
        array('q' => 'Como meu filho pode praticar com estas atividades?',
              'a' => 'Escolha o conteúdo do ano dele, leia a aula curta e faça as 5 séries de 20 exercícios. '
                   . 'Cada resposta é corrigida na hora. Para praticar mais, imprima a atividade em ' . $paper . ': o gabarito está na última página.'),
        array('q' => 'As atividades são grátis?',
              'a' => 'Sim. As aulas, os exercícios on-line e as atividades com gabarito são grátis para usar em casa e na escola. Não precisa de cadastro.'),
    );
} elseif ($it) {
    $faq = array(
        array('q' => 'Quali schede sull’argomento « ' . $name . ' » ci sono qui?',
              'a' => 'Ci sono ' . count($units) . ' argomenti, ' . $range . ': '
                   . implode(', ', array_slice($titles, 0, 6)) . (count($titles) > 6 ? ', ecc.' : '.')),
        array('q' => 'In quale classe si studia questo argomento?',
              'a' => 'L’argomento comincia in ' . strtolower($first['grade_name']) . ' con « ' . $first['short_title'] . ' »'
                   . ($first['grade'] === $last['grade'] ? '.' : ' e arriva fino alla ' . strtolower($last['grade_name']) . ' con « ' . $last['short_title'] . ' ».')),
        array('q' => 'Come può esercitarsi mio figlio con queste schede?',
              'a' => 'Scegli l’argomento della sua classe, leggi la lezione breve, poi fai le 5 serie da 20 esercizi. '
                   . 'Ogni risposta viene corretta subito. Per esercitarsi ancora, stampa la scheda in formato ' . $paper . ': le soluzioni sono nell’ultima pagina.'),
        array('q' => 'Le schede sono gratis?',
              'a' => 'Sì. Le lezioni, gli esercizi online e le schede con le soluzioni sono gratis per la casa e la classe. Non serve registrarsi.'),
    );
} elseif ($fr) {
    $faq = array(
        array('q' => 'Quelles fiches sur le thème « ' . $name . ' » trouve-t-on ici ?',
              'a' => 'Il y a ' . count($units) . ' notions sur ce thème, ' . $range . ' : '
                   . implode(', ', array_slice($titles, 0, 6)) . (count($titles) > 6 ? ', etc.' : '.')),
        array('q' => 'En quelle classe travaille-t-on ce thème ?',
              'a' => 'Le thème commence en ' . $first['grade_name'] . ' avec « ' . $first['short_title'] . ' »'
                   . ($first['grade'] === $last['grade'] ? '.' : ' et va jusqu’au ' . $last['grade_name'] . ' avec « ' . $last['short_title'] . ' ».')),
        array('q' => 'Comment mon enfant peut-il s’entraîner avec ces fiches ?',
              'a' => 'Choisis la notion de sa classe, lis la leçon courte, puis fais les 5 séries de 20 exercices. '
                   . 'Chaque réponse est corrigée tout de suite. Pour s’entraîner encore, imprime la fiche au format ' . $paper . ' : le corrigé est sur la dernière page.'),
        array('q' => 'Les fiches sont-elles gratuites ?',
              'a' => 'Oui. Les leçons, les exercices en ligne et les fiches avec corrigé sont gratuits pour la maison et la classe. Aucune inscription n’est nécessaire.'),
    );
} elseif ($de) {
    $faq = array(
        array('q' => 'Welche Arbeitsblätter zum Thema ' . $name . ' gibt es hier?',
              'a' => 'Hier findest du ' . count($units) . ' Themen zu ' . $name . ' von ' . $range . ': '
                   . implode(', ', array_slice($titles, 0, 6)) . (count($titles) > 6 ? ' und weitere' : '') . '.'),
        array('q' => 'In welcher Klasse lernen Kinder ' . $name . '?',
              'a' => 'Das Thema beginnt in ' . $first['grade_name'] . ' mit „' . $first['short_title'] . '“'
                   . ($first['grade'] === $last['grade'] ? '.' : ' und geht bis ' . $last['grade_name'] . ' mit „' . $last['short_title'] . '“.')),
        array('q' => 'Wie übt mein Kind am besten mit diesen Arbeitsblättern?',
              'a' => 'Wähle das Thema für die Klasse deines Kindes, lies die kurze Erklärung und löse dann die 5 Runden mit je 20 Aufgaben. '
                   . 'Jede Antwort wird sofort geprüft. Für zusätzliche Übung kannst du das Arbeitsblatt im Format ' . $paper . ' ausdrucken; die Lösungen stehen auf der letzten Seite.'),
        array('q' => 'Sind die Arbeitsblätter kostenlos?',
              'a' => 'Ja. Die Erklärungen, die Online-Übungen und die Arbeitsblätter mit Lösungen sind kostenlos für zu Hause und den Unterricht. Eine Anmeldung ist nicht nötig.'),
    );
} elseif ($ko) {
    $faq = array(
        array('q' => '이 페이지에는 어떤 ' . $name . ' 학습지가 있나요?',
              'a' => $range . '의 ' . $name . ' 단원 ' . count($units) . '개가 있습니다: '
                   . implode(', ', array_slice($titles, 0, 6)) . (count($titles) > 6 ? ' 등.' : '.')),
        array('q' => ko_josa($name, '은', '는') . ' ' . $country['standard'] . '에서 몇 학년부터 배우나요?',
              'a' => $first['grade_name'] . '의 「' . $first['short_title'] . '」에서 시작해'
                   . ($first['grade'] === $last['grade'] ? '요.' : ' ' . $last['grade_name'] . '의 「' . $last['short_title'] . '」까지 배워요.')),
        array('q' => '아이가 이 학습지를 어떻게 쓰면 좋을까요?',
              'a' => '아이 학년의 단원을 고르고 짧은 개념 정리를 읽은 다음, 20문제씩 5회 연습을 풀게 하세요. 답을 고르면 바로 채점됩니다. '
                   . '더 연습하려면 ' . $paper . ' 학습지를 인쇄하세요. 정답은 마지막 쪽에 있습니다.'),
        array('q' => '이 학습지는 무료인가요?',
              'a' => '네. 개념 정리, 온라인 연습, 정답이 있는 인쇄용 학습지 모두 가정과 교실에서 무료로 쓸 수 있습니다. 회원 가입도 필요 없습니다.'),
    );
} elseif ($zh) {
    $faq = array(
        array('q' => zt('這一頁有哪些') . $name . zt('學習單？'),
              'a' => zt('共有 ') . count($units) . zt(' 個') . $name . zt('單元，從') . $range . '：'
                   . implode('、', array_slice($titles, 0, 6)) . (count($titles) > 6 ? zt('等') : '') . '。'),
        array('q' => $name . zt('在') . $country['standard'] . zt('中從幾年級開始學？'),
              'a' => $name . zt('從') . $first['grade_name'] . zt('的「') . $first['short_title'] . zt('」開始')
                   . ($first['grade'] === $last['grade'] ? '。' : zt('，一直學到') . $last['grade_name'] . zt('的「') . $last['short_title'] . '」。')),
        array('q' => zt('孩子要怎麼使用這些') . $name . zt('學習單？'),
              'a' => zt('選擇孩子所在年級的單元，先讀簡短的說明，再做 5 組、每組 20 題的練習，每題作答後立刻知道對錯。')
                   . zt('也可以列印 ') . $paper . zt(' 學習單多練習，最後一頁是解答。')),
        array('q' => zt('這些') . $name . zt('學習單免費嗎？'),
              'a' => zt('免費。說明、線上練習和附解答的列印學習單，在家裡和教室都可以免費使用，不需要註冊。')),
    );
} else {
    $faq = array(
        array('q' => 'What ' . $lc . ' worksheets are on this page?',
              'a' => 'There are ' . count($units) . ' ' . $lc . ' skills from ' . $range . ': '
                   . implode(', ', array_slice($titles, 0, 6)) . (count($titles) > 6 ? ', and more' : '') . '.'),
        array('q' => 'When do students learn ' . $lc . ' in the ' . $country['standard'] . '?',
              'a' => $name . ' starts in ' . $first['grade_name'] . ' with ' . $first['short_title']
                   . ($first['grade'] === $last['grade'] ? '.' : ' and goes up to ' . $last['grade_name'] . ' with ' . $last['short_title'] . '.')),
        array('q' => 'How should my child use these ' . $lc . ' worksheets?',
              'a' => 'Pick the skill for their ' . strtolower(rtrim(T('grades'), 's')) . ', read the short lesson, then do the 5 practice sets of 20 questions. '
                   . 'Each answer is checked right away. Print the ' . $paper . ' worksheet for extra practice; the answer key is on the last page.'),
        array('q' => 'Are these ' . $lc . ' worksheets free?',
              'a' => 'Yes. The lessons, the online practice and the printable worksheets with answer keys are free for home and classroom use. No sign-up is needed.'),
    );
}

page_head(array(
    'lang' => $country['lang'], 'hreflang' => $country['hreflang'],
    'title' => $pl ? $name . ' – karty pracy z odpowiedziami (' . $range . ') | ' . SITE_NAME : ($nl ? $name . ' – werkbladen voor ' . mb_strtolower($range) . ' met antwoorden | ' . SITE_NAME : ($vi ? 'Phiếu bài tập ' . mb_strtolower($name) . ' ' . $range . ' có đáp án | ' . SITE_NAME : ($th ? 'แบบฝึกหัด' . $name . ' ' . $range . ' พร้อมเฉลย | ' . SITE_NAME : ($sv ? $name . ' – arbetsblad för ' . mb_strtolower($range) . ' med facit | ' . SITE_NAME : ($trk ? $name . ' Çalışma Kâğıtları ' . $range . ': Ücretsiz ve Cevap Anahtarlı | ' . SITE_NAME : ($idn ? 'Lembar Kerja ' . $name . ' ' . $range . ': Latihan Gratis dengan Kunci Jawaban | ' . SITE_NAME : ($ko ? $name . ' 학습지 | ' . $range . ' 무료 연습 (정답 포함) | ' . SITE_NAME : ($es ? $name . ': fichas ' . $range . ' gratis con soluciones | ' . SITE_NAME : ($pt ? $name . ': atividades ' . $range . ' grátis com gabarito | ' . SITE_NAME : ($it ? $name . ': schede ' . $range . ' gratis con soluzioni | ' . SITE_NAME : ($fr ? $name . ' : fiches ' . $range . ' gratuites avec corrigé | ' . SITE_NAME : ($de ? $name . ' Arbeitsblätter ' . $range . ': kostenlos üben mit Lösungen | ' . SITE_NAME
             : ($zh ? $name . zt('學習單｜') . $range . zt('免費練習（附解答）| ') . SITE_NAME
                   : $name . ' Worksheets: Free ' . $range . ' ' . $subject['name'] . ' Practice with Answers | ' . SITE_NAME))))))))))))),
    'desc' => $pl ? 'Bezpłatne karty pracy z działu „' . $name . '” (' . $range . ') zgodne z podstawą programową: ' . $tem . ', każdy z wyjaśnieniem, 100 pytaniami i odpowiedziami do druku.' : ($nl ? 'Gratis werkbladen over ' . mb_strtolower($name) . ' voor ' . mb_strtolower($range) . ' volgens de ' . $country['standard'] . ': ' . count($units) . ' onderwerpen, elk met uitleg, 100 oefenvragen en antwoorden om te printen.' : ($vi ? 'Phiếu bài tập ' . mb_strtolower($name) . ' miễn phí ' . $range . ' theo ' . $country['standard'] . ': ' . count($units) . ' bài, mỗi bài có bài học, 100 câu luyện tập và đáp án để in.' : ($th ? 'แบบฝึกหัด' . $name . ' ฟรี ' . $range . ' ตาม' . $country['standard'] . ': ' . count($units) . ' เรื่อง แต่ละเรื่องมีบทเรียน แบบฝึก 100 ข้อ และเฉลยสำหรับพิมพ์' : ($sv ? 'Gratis arbetsblad om ' . mb_strtolower($name) . ' för ' . mb_strtolower($range) . ' enligt ' . $country['standard'] . ': ' . count($units) . ' områden, alla med genomgång, 100 övningsuppgifter och facit att skriva ut.' : ($trk ? $country['standard'] . ' ile uyumlu ücretsiz ' . $name . ' çalışma kâğıtları, ' . $range . ': ' . count($units) . ' konu; her birinde konu anlatımı, 100 alıştırma sorusu ve yazdırılabilir cevap anahtarı.' : ($idn ? 'Lembar kerja ' . $name . ' gratis untuk ' . $range . ' sesuai ' . $country['standard'] . ': ' . count($units) . ' materi, masing-masing dengan penjelasan, 100 soal latihan, dan kunci jawaban siap cetak.' : ($ko ? $country['standard'] . '에 맞춘 무료 ' . $name . ' 학습지. ' . $range . ' ' . count($units) . '개 단원, 단원마다 개념 정리, 100문제, 인쇄용 정답이 있습니다.' : ($es ? 'Fichas gratis sobre «' . $name . '», ' . $range . ', según la ' . $country['standard'] . ': '
                    . count($units) . ' temas, cada uno con una lección, 100 ejercicios y soluciones para imprimir.' : ($pt ? 'Atividades grátis sobre « ' . $name . ' », ' . $range . ', de acordo com a ' . $country['standard'] . ': '
                    . count($units) . ' conteúdos, cada um com aula, 100 exercícios e gabarito para imprimir.' : ($it ? 'Schede gratis sull’argomento « ' . $name . ' », ' . $range . ', secondo le ' . $country['standard'] . ': '
                    . count($units) . ' argomenti, ognuno con una lezione, 100 esercizi e le soluzioni da stampare.' : ($fr ? 'Fiches gratuites sur le thème « ' . $name . ' », ' . $range . ', conformes aux ' . $country['standard'] . ' : '
                    . count($units) . ' notions, chacune avec une leçon, 100 exercices et un corrigé à imprimer.' : ($de ? 'Kostenlose Arbeitsblätter zum Thema ' . $name . ' für ' . $range . ' nach den ' . $country['standard'] . ': '
                    . count($units) . ' Themen, jeweils mit Erklärung, 100 Übungsaufgaben und Lösungen zum Ausdrucken.'
            : ($zh ? zt('免費') . $name . zt('學習單，依照') . $country['standard'] . zt('，從') . $range . zt('共 ') . count($units)
                    . zt(' 個單元，每個單元都有說明、100 題練習和可列印的解答。')
                  : 'Free ' . $lc . ' worksheets for ' . $range . ', aligned to the ' . $country['standard'] . ': '
                    . count($units) . ' skills, each with a lesson, 100 practice questions and a printable answer key.'))))))))))))),
    'canonical' => $path, 'image' => preview_path($path),
));
site_header($crumbs);
?>
<main class="sn-wrap">
<span class="sn-grade"><?= h($range . ' · ' . $country['standard']) ?></span>
<h1><?= h(sprintf(T('topic_h1'), $name)) ?></h1>
<?php ob_start(); ?><div class="sx-hero"><p><?= h(topic_blurb($defs[$tk], $seg[0])) ?><?= $pl ? h(' Przy każdym temacie jest krótkie wyjaśnienie, 100 pytań sprawdzanych od razu i karta pracy w formacie ' . $paper . ' z odpowiedziami. Bezpłatnie, bez logowania.') : ($nl ? h(' Bij elk onderwerp staan een korte uitleg, 100 vragen die meteen worden nagekeken en een werkblad op ' . $paper . ' met antwoorden. Gratis, zonder inloggen.') : ($vi ? h(' Mỗi bài có phần bài học ngắn, 100 câu được chấm ngay và phiếu bài tập khổ ' . $paper . ' có đáp án. Miễn phí, không cần đăng ký.') : ($th ? h(' แต่ละเรื่องมีบทเรียนสั้น ๆ แบบฝึก 100 ข้อที่ตรวจทันที และใบงานขนาด ' . $paper . ' พร้อมเฉลย ใช้ฟรี ไม่ต้องสมัครสมาชิก') : ($sv ? h(' Varje område har en kort genomgång, 100 uppgifter som rättas direkt och ett arbetsblad i ' . $paper . ' med facit. Gratis, ingen inloggning.') : ($trk ? h(' Her konuda kısa bir anlatım, hemen kontrol edilen 100 soru ve cevap anahtarlı ' . $paper . ' çalışma kâğıdı var. Ücretsiz, üyelik yok.') : ($idn ? h(' Setiap materi berisi penjelasan singkat, 100 soal yang langsung dinilai, dan lembar kerja ' . $paper . ' siap cetak dengan kunci jawaban. Gratis, tanpa daftar.') : ($ko ? h(' 단원마다 짧은 개념 정리, 바로 채점되는 100문제, 정답이 있는 ' . $paper . ' 인쇄용 학습지가 있습니다. 무료, 회원 가입 없음.') : ($es ? h(' Cada tema tiene una lección breve, 100 ejercicios corregidos al momento y una ficha (' . $paper . ') para imprimir con soluciones. Gratis, sin registro.') : ($pt ? h(' Cada conteúdo tem uma aula curta, 100 exercícios corrigidos na hora e uma atividade (' . $paper . ') para imprimir com gabarito. Grátis, sem cadastro.') : ($it ? h(' Ogni argomento ha una lezione breve, 100 esercizi corretti subito e una scheda (' . $paper . ') da stampare con le soluzioni. Gratis, senza registrazione.') : ($fr ? h(' Chaque notion a une leçon courte, 100 exercices corrigés tout de suite et une fiche (' . $paper . ') à imprimer avec corrigé. Gratuit, sans inscription.') : ($de ? h(' Zu jedem Thema gibt es eine kurze Erklärung, 100 Übungsaufgaben mit sofortiger Rückmeldung und ein Arbeitsblatt (' . $paper . ') mit Lösungen zum Ausdrucken. Kostenlos, ohne Anmeldung.') : ($zh ? h(zt('每個單元都有簡短的說明、100 題立即對答的練習，以及附解答的 ') . $paper . zt(' 列印學習單。免費，不需要註冊。'))
  : ' Every skill below has a short lesson, 100 practice questions with instant feedback and a printable ' . h($paper) . ' worksheet with an answer key. Free, no sign-up.'))))))))))))) ?></p></div><?php $HERO = ob_get_clean(); ?>

<?php if (count($groups) > 1): ?>
<ul class="tp-grades" aria-label="<?= h(T('grades')) ?>">
<?php foreach ($groups as $g => $list): ?>
  <li><a href="#<?= h($g) ?>"><?= h($gnames[$g]) ?></a></li>
<?php endforeach; ?>
</ul>
<?php endif; ?>

<?php foreach ($groups as $g => $list): $gbase = $sbase . $g . '/'; $tgp = topic_grade_path($country, $seg[1], $tk, $g); ?>
<h2 id="<?= h($g) ?>"><?= h($pl ? $name . ' – ' . mb_strtolower($gnames[$g]) : ($nl ? $name . ' in ' . mb_strtolower($gnames[$g]) : ($vi ? $name . ' – ' . mb_strtolower($gnames[$g]) : ($th ? $name . ' – ' . $gnames[$g] : ($sv ? $name . ' i ' . mb_strtolower($gnames[$g]) : ($trk ? $gnames[$g] . ': ' . $name : ($idn ? $name . ' di ' . $gnames[$g] : ($ko ? $gnames[$g] . ' ' . $name : ($es ? $name . ' en ' . $gnames[$g] : ($pt ? $name . ' – ' . $gnames[$g] : ($it ? $name . ' in ' . strtolower($gnames[$g]) : ($fr ? $name . ' en ' . $gnames[$g] : $gnames[$g] . ($zh ? '' : ($de ? ': ' : ' ')) . $name)))))))))))) ?></h2>
<?php if ($tgp !== ''): ?><p class="tg-more"><a href="<?= url($tgp) ?>"><?php $tgl = tg_lang($country); ?><?= h($tgl === 'en' ? $gnames[$g] . ' ' . $name . ' worksheets: lessons and sample questions' : tg('more', array('t' => $name, 'g' => $gnames[$g], 'gl' => tg_lcf($gnames[$g], $tgl)), $tgl)) ?></a></p><?php endif; ?>
<ul class="sx-list">
<?php foreach ($list as $u): $up = $gbase . $u['slug'] . '/'; ?>
<li><div class="m"><span class="t"><?= h($u['title']) ?></span>
  <span class="d"><?= h($u['standard_code']) ?> · 100 <?= h(T('questions')) ?></span>
  <?php if ($u['key_big']): ?><span class="k"><?= h($u['key_big']) ?></span><?php endif; ?>
  <span class="sp-bar" data-prog="<?= h(prog_key($seg[0], $seg[1], $g, $u['slug'])) ?>"<?php $sh = set_shape($seg[0], $seg[1], $g); ?> data-sets="<?= $sh[0] ?>" data-per="<?= $sh[1] ?>"></span></div>
  <p class="act"><a class="q" href="<?= url($up) ?>"><?= h(T('learn_quiz')) ?></a><a href="<?= url($up . 'print/') ?>"><?= h(T('print')) ?></a><a href="<?= url($gbase) ?>"><?= h($gnames[$g]) ?></a></p></li>
<?php endforeach; ?>
</ul>
<?php endforeach; ?>

<section class="sn-faq">
<h2><?= h(T('faq')) ?></h2>
<?php foreach ($faq as $f): ?>
  <details><summary><?= h($f['q']) ?></summary><div class="sn-a"><?= h($f['a']) ?></div></details>
<?php endforeach; ?>
</section>

<h2><?= h($pl ? 'Inne działy: ' . mb_strtolower($subject['name']) : ($nl ? 'Meer thema’s in ' . mb_strtolower($subject['name']) : ($vi ? 'Các chủ đề ' . mb_strtolower($subject['name']) . ' khác' : ($th ? 'เรื่องอื่น ๆ ใน' . $subject['name'] : ($sv ? 'Fler teman i ' . mb_strtolower($subject['name']) : ($trk ? 'Diğer ' . $subject['name'] . ' konuları' : ($idn ? 'Topik ' . $subject['name'] . ' lainnya' : ($ko ? '다른 ' . $subject['name'] . ' 주제' : ($es ? 'Otros temas de ' . mb_strtolower($subject['name']) : ($pt ? 'Outros temas de ' . mb_strtolower($subject['name']) : ($it ? 'Altri argomenti di ' . strtolower($subject['name']) : ($fr ? 'Autres thèmes de ' . strtolower($subject['name']) : ($de ? 'Weitere Themen in ' . $subject['name'] : ($zh ? zt('其他') . $subject['name'] . zt('主題') : 'More ' . strtolower($subject['name']) . ' topics')))))))))))))) ?></h2>
<ul class="tp-chips">
<?php foreach ($all as $ok => $ou): if ($ok === $tk) continue; ?>
  <li><a href="<?= url($sbase . 'topics/' . $ok . '/') ?>"><?= h(topic_name($defs[$ok], $seg[0])) ?><span class="n"><?= count($ou) ?></span></a></li>
<?php endforeach; ?>
</ul>
<?= str_replace('class="sx-hero"', 'class="sx-hero sx-about"', $HERO) ?>
</main>
<?php
echo breadcrumb_ld($crumbs);
$items = array();
foreach ($units as $i => $u) {
    $items[] = array('@type' => 'ListItem', 'position' => $i + 1, 'name' => $u['grade_name'] . ': ' . $u['title'],
                     'url' => abs_url($sbase . $u['grade'] . '/' . $u['slug'] . '/'));
}
$cp = array('@context' => 'https://schema.org', '@type' => 'CollectionPage',
    'name' => sprintf(T('topic_h1'), $name), 'description' => topic_blurb($defs[$tk], $seg[0]), 'url' => abs_url($path),
    'inLanguage' => $country['hreflang'], 'isAccessibleForFree' => true,
    'about' => array('@type' => 'Thing', 'name' => $name),
    'mainEntity' => array('@type' => 'ItemList', 'numberOfItems' => count($items), 'itemListElement' => $items));
if (preview_path($path)) $cp['image'] = abs_url(preview_path($path));
echo jsonld($cp);
$qs = array();
foreach ($faq as $f) $qs[] = array('@type' => 'Question', 'name' => $f['q'], 'acceptedAnswer' => array('@type' => 'Answer', 'text' => $f['a']));
echo jsonld(array('@context' => 'https://schema.org', '@type' => 'FAQPage', 'mainEntity' => $qs));
site_footer($country['lang']);
?>
</body>
</html>
