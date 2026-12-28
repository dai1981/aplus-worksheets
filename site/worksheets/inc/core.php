<?php
/* Aplus worksheets: shared helpers (DB, URLs, text, layout) */

require __DIR__ . '/config.php';
require __DIR__ . '/mix_text.php';
require __DIR__ . '/review_text.php';
require __DIR__ . '/flash_text.php';
require __DIR__ . '/me_text.php';

/* ---------------------------------------------------------------- DB */
function db() {
    static $pdo = null;
    if ($pdo === null) {
        $pdo = new PDO(DB_DSN, DB_USER, DB_PASS, array(
            PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
            PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
        ));
    }
    return $pdo;
}
function q1($sql, $args = array()) {
    $st = db()->prepare($sql);
    $st->execute($args);
    $r = $st->fetch();
    return $r ? $r : null;
}
function qa($sql, $args = array()) {
    $st = db()->prepare($sql);
    $st->execute($args);
    return $st->fetchAll();
}

/* ---------------------------------------------------------------- text */
$GLOBALS['ZH_CN'] = false;   // set by the router for zh-CN pages (see zt())
function h($s) { return htmlspecialchars((string)$s, ENT_QUOTES, 'UTF-8'); }
function url($path = '') {           // url('us/math/') -> /worksheets/us/math/
    return BASE_PATH . '/' . ltrim($path, '/');
}
function abs_url($path = '') { return BASE_URL . '/' . ltrim($path, '/'); }
function jsonld($data) {
    return '<script type="application/ld+json">'
        . json_encode($data, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES | JSON_HEX_TAG)
        . "</script>\n";
}
function strip_figs($html) {         // text of a question without its picture
    return trim(preg_replace("/<div class='qfig'>.*?<\\/div>/s", '', $html));
}
function has_fig($html) { return strpos($html, "<div class='qfig'>") !== false; }

/* UI text. Add a language by adding a block (key = ws_country.lang). */
function T($key = null) {
    static $T = array(
        'en' => array(
            'home' => 'Quizzes & Worksheets', 'grades' => 'Grades', 'units' => 'skills',
            'questions' => 'questions', 'points' => 'Key idea', 'quiz100' => '100-Question Practice',
            'quiz_lead' => '5 sets of 20 questions. You get the answer and a hint right away.',
            'learn_quiz' => 'Lesson + 100 questions', 'print' => 'Printable', 'pdf' => 'PDF',
            'your_score' => 'Your score', 'clear_grade' => 'Clear scores for this grade',
            'hook_title' => '100-question practice', 'hook_sub' => '10 sets of 10 · instant feedback',
            'hook_go' => 'Start practicing', 'faq' => 'Frequently asked questions',
            'related' => 'Keep learning', 'prev' => 'Previous', 'next_u' => 'Next',
            'all_units' => 'All skills in', 'printable_of' => 'Printable worksheet with answer key',
            'standard' => 'Standard', 'updated' => 'Updated', 'by' => 'By',
            'pick_grade' => 'Choose a grade', 'pick_subject' => 'Choose a subject',
            'print_sheets' => 'Printable worksheets',
            'print_note' => '4 pages: Warm-up, Practice 1, Practice 2, Answer key',
            'print_btn' => 'Print / Save as PDF', 'pdf_btn' => 'Download PDF',
            'lesson_link' => 'Lesson and online practice',
            'p_warmup' => 'Warm-up', 'p_prac1' => 'Practice 1', 'p_prac2' => 'Practice 2',
            'p_key' => 'Answer key', 'name' => 'Name', 'date' => 'Date', 'score' => 'Score',
            'circle' => 'Circle the number of the correct answer.', 'total_q' => '%d questions',
            'for_check' => 'For checking',
            'license' => 'Free to print and copy for home and classroom use.',
            'worksheets' => 'Quizzes & Worksheets', 'grade_ws' => '%s %s Quizzes & Worksheets',
            'notfound' => 'Page not found', 'back_home' => 'Back to all quizzes & worksheets',
            'skills_count' => '%d skills', 'free' => 'Free · no sign‑up',
            'by_grade' => 'by Grade', 'pin_save' => 'Save to Pinterest',
            // sentences built with sprintf (each language puts the words in its own order)
            'grade_title_sfx' => ': Free PDF with Answers',
            'grade_desc' => 'Free %1$s %2$s worksheets aligned to the %3$s: %4$s. Every topic has 100 practice questions and a printable PDF worksheet with answers.',
            'list_sep' => ', ', 'paren' => ' (%s)', 'topics_all' => 'Topics across all %s', 'pages4' => '4 pages',
            'subj_title' => 'Free %1$s Quizzes & Worksheets %2$s (%3$s)', 'subj_h1' => '%s Quizzes & Worksheets', 'browse_topic' => 'Browse by topic',
            'country_title' => 'Free %1$s Quizzes & Worksheets (%2$s)', 'country_h1' => '%s Quizzes & Worksheets',
            'topic_ws' => '%1$s worksheets: %2$s', 'topic_h1' => '%s Quizzes & Worksheets',
            'pin_unit' => 'Free %1$s %2$s %3$s worksheet: short lesson, 100 practice questions and a printable answer key.',
            'date_fmt' => 'F j, Y',
            'pr_title' => '%1$s %2$s Worksheet with Answer Key (Printable, %3$s)',
            'pr_desc' => 'Free printable %1$s %2$s worksheet%3$s: %4$d questions on 3 pages plus an answer key. Print it or save it as a PDF.',
            'pr_h' => '%1$s Worksheet (%2$s)', 'pr_pin' => 'Free printable %1$s %2$s worksheet with answer key.',
            'pv_brand' => '%s Quizzes & Worksheets', 'pv_cta_unit' => 'FREE · Lesson + 100 questions + answer key',
            'pv_cta_grade' => 'FREE · %d printable worksheets', 'pv_cta_topic' => 'FREE · %d skills with answer keys',
            'pv_skills' => '%d skills', 'pv_100each' => '100 questions each', 'pv_keys' => 'Answer keys',
            'pv_lesson' => 'Lesson', 'pv_lessons' => 'Lessons', 'pv_100' => '100 questions', 'pv_print' => 'Printable %s',
            'pv_key' => 'Answer key', 'pv_practice' => 'Practice · %s',
            'pv_name1' => 'Name ______________   Date ________', 'pv_name2' => 'Name ____________________    Date __________',
            'pv_foot' => 'Free · apu2.com/worksheets',
        ),
        // Taiwan: Traditional Chinese (台灣用語)
        'zh-TW' => array(
            'home' => '學習單', 'grades' => '年級', 'units' => '單元',
            'questions' => '題', 'points' => '重點', 'quiz100' => '100題練習',
            'quiz_lead' => '共5回、每回20題。作答後馬上知道答案和解說。',
            'learn_quiz' => '重點＋100題', 'print' => '列印', 'pdf' => 'PDF',
            'your_score' => '你的成績', 'clear_grade' => '清除這個年級的成績',
            'hook_title' => '100題練習', 'hook_sub' => '每回10題・共10回・馬上對答案',
            'hook_go' => '開始練習', 'faq' => '常見問題',
            'related' => '繼續學習', 'prev' => '上一個', 'next_u' => '下一個',
            'all_units' => '全部單元：', 'printable_of' => '可列印的學習單（附解答）',
            'standard' => '課綱', 'updated' => '更新', 'by' => '製作',
            'pick_grade' => '選擇年級', 'pick_subject' => '選擇科目',
            'print_sheets' => '可列印的學習單',
            'print_note' => '共4頁：暖身、練習1、練習2、解答',
            'print_btn' => '列印／存成PDF', 'pdf_btn' => '下載PDF',
            'lesson_link' => '重點說明與線上練習',
            'p_warmup' => '暖身', 'p_prac1' => '練習1', 'p_prac2' => '練習2',
            'p_key' => '解答', 'name' => '姓名', 'date' => '日期', 'score' => '得分',
            'circle' => '請圈出正確答案的號碼。', 'total_q' => '共%d題',
            'for_check' => '對答案用',
            'license' => '可免費列印、影印，供家庭與教室使用。',
            'worksheets' => '學習單', 'grade_ws' => '%s%s學習單',
            'notfound' => '找不到這個頁面', 'back_home' => '回到全部學習單',
            'skills_count' => '%d個單元', 'free' => '免費・免註冊',
            'by_grade' => '依年級', 'pin_save' => '存到 Pinterest',
            'grade_title_sfx' => '｜免費下載列印＋線上練習',
            'grade_desc' => '%1$s%2$s免費學習單，依照%3$s編排：%4$s。每個單元100題練習，附可列印的解答。',
            'list_sep' => '、', 'paren' => '（%s）', 'topics_all' => '各%s的主題', 'pages4' => '4頁',
            'subj_title' => '%1$s學習單｜%2$s免費下載（%3$s）', 'subj_h1' => '%s學習單', 'browse_topic' => '依主題找',
            'country_title' => '%1$s免費學習單（%2$s）', 'country_h1' => '%s學習單',
            'topic_ws' => '%1$s學習單：%2$s', 'topic_h1' => '%s學習單',
            'pin_unit' => '免費%1$s%2$s「%3$s」學習單：重點說明、100題練習、可列印的解答。',
            'date_fmt' => 'Y年n月j日',
            'pr_title' => '%1$s「%2$s」學習單（附解答・%3$s列印）',
            'pr_desc' => '免費列印的%1$s「%2$s」學習單%3$s：3頁共%4$d題，最後一頁是解答。可以直接列印或存成PDF。',
            'pr_h' => '%1$s學習單（%2$s）', 'pr_pin' => '免費列印的%1$s「%2$s」學習單（附解答）',
            'pv_brand' => '%s 學習單', 'pv_cta_unit' => '免費・重點說明＋100題＋解答',
            'pv_cta_grade' => '免費・%d份可列印學習單', 'pv_cta_topic' => '免費・%d個單元（附解答）',
            'pv_skills' => '%d個單元', 'pv_100each' => '每單元100題', 'pv_keys' => '附解答',
            'pv_lesson' => '重點說明', 'pv_lessons' => '重點說明', 'pv_100' => '100題', 'pv_print' => '%s列印',
            'pv_key' => '附解答', 'pv_practice' => '練習・%s',
            'pv_name1' => '姓名 ______________   日期 ________', 'pv_name2' => '姓名 ____________________    日期 __________',
            'pv_foot' => '免費・apu2.com/worksheets',
        ),
        // China mainland: Simplified Chinese (人教版の用語)
        'zh-CN' => array(
            'home' => '练习题', 'grades' => '年级', 'units' => '单元',
            'questions' => '题', 'points' => '重点', 'quiz100' => '100题练习',
            'quiz_lead' => '共5组，每组20题。作答后马上知道答案和讲解。',
            'learn_quiz' => '重点＋100题', 'print' => '打印', 'pdf' => 'PDF',
            'your_score' => '你的成绩', 'clear_grade' => '清除这个年级的成绩',
            'hook_title' => '100题练习', 'hook_sub' => '每组10题・共10组・马上对答案',
            'hook_go' => '开始练习', 'faq' => '常见问题',
            'related' => '继续学习', 'prev' => '上一个', 'next_u' => '下一个',
            'all_units' => '全部单元：', 'printable_of' => '可打印的练习题（附答案）',
            'standard' => '课标', 'updated' => '更新', 'by' => '制作',
            'pick_grade' => '选择年级', 'pick_subject' => '选择科目',
            'print_sheets' => '可打印的练习题',
            'print_note' => '共4页：热身、练习1、练习2、答案',
            'print_btn' => '打印／保存为PDF', 'pdf_btn' => '下载PDF',
            'lesson_link' => '重点说明与在线练习',
            'p_warmup' => '热身', 'p_prac1' => '练习1', 'p_prac2' => '练习2',
            'p_key' => '答案', 'name' => '姓名', 'date' => '日期', 'score' => '得分',
            'circle' => '请圈出正确答案的号码。', 'total_q' => '共%d题',
            'for_check' => '对答案用',
            'license' => '可免费打印、复印，供家庭与教室使用。',
            'worksheets' => '练习题', 'grade_ws' => '%s%s练习题',
            'notfound' => '找不到这个页面', 'back_home' => '回到全部练习题',
            'skills_count' => '%d个单元', 'free' => '免费・免注册',
            'by_grade' => '按年级', 'pin_save' => '存到 Pinterest',
            'grade_title_sfx' => '｜免费下载打印＋在线练习',
            'grade_desc' => '%1$s%2$s免费练习题，依据%3$s编排：%4$s。每个单元100题练习，附可打印的答案。',
            'list_sep' => '、', 'paren' => '（%s）', 'topics_all' => '各%s的主题', 'pages4' => '4页',
            'subj_title' => '%1$s练习题｜%2$s免费下载（%3$s）', 'subj_h1' => '%s练习题', 'browse_topic' => '按主题找',
            'country_title' => '%1$s免费练习题（%2$s）', 'country_h1' => '%s练习题',
            'topic_ws' => '%1$s练习题：%2$s', 'topic_h1' => '%s练习题',
            'pin_unit' => '免费%1$s%2$s“%3$s”练习题：重点说明、100题练习、可打印的答案。',
            'date_fmt' => 'Y年n月j日',
            'pr_title' => '%1$s“%2$s”练习题（附答案・%3$s打印）',
            'pr_desc' => '免费打印的%1$s“%2$s”练习题%3$s：3页共%4$d题，最后一页是答案。可以直接打印或保存为PDF。',
            'pr_h' => '%1$s练习题（%2$s）', 'pr_pin' => '免费打印的%1$s“%2$s”练习题（附答案）',
            'pv_brand' => '%s 练习题', 'pv_cta_unit' => '免费・重点说明＋100题＋答案',
            'pv_cta_grade' => '免费・%d份可打印练习题', 'pv_cta_topic' => '免费・%d个单元（附答案）',
            'pv_skills' => '%d个单元', 'pv_100each' => '每单元100题', 'pv_keys' => '附答案',
            'pv_lesson' => '重点说明', 'pv_lessons' => '重点说明', 'pv_100' => '100题', 'pv_print' => '%s打印',
            'pv_key' => '附答案', 'pv_practice' => '练习・%s',
            'pv_name1' => '姓名 ______________   日期 ________', 'pv_name2' => '姓名 ____________________    日期 __________',
            'pv_foot' => '免费・apu2.com/worksheets',
        ),
        // Germany: German (Grundschule)
        'de' => array(
            'home' => 'Arbeitsblätter', 'grades' => 'Klassen', 'units' => 'Themen',
            'questions' => 'Aufgaben', 'points' => 'Das Wichtigste', 'quiz100' => '100 Übungsaufgaben',
            'quiz_lead' => '5 Runden mit je 20 Aufgaben. Du siehst sofort die Lösung und einen Tipp.',
            'learn_quiz' => 'Erklärung + 100 Aufgaben', 'print' => 'Drucken', 'pdf' => 'PDF',
            'your_score' => 'Dein Ergebnis', 'clear_grade' => 'Ergebnisse dieser Klasse löschen',
            'hook_title' => '100 Übungsaufgaben', 'hook_sub' => '10 Runden mit je 10 · sofort Rückmeldung',
            'hook_go' => 'Jetzt üben', 'faq' => 'Häufige Fragen',
            'related' => 'Weiterlernen', 'prev' => 'Zurück', 'next_u' => 'Weiter',
            'all_units' => 'Alle Themen:', 'printable_of' => 'Arbeitsblatt zum Ausdrucken mit Lösungen',
            'standard' => 'Bildungsstandards', 'updated' => 'Aktualisiert am', 'by' => 'Von',
            'pick_grade' => 'Klasse wählen', 'pick_subject' => 'Fach wählen',
            'print_sheets' => 'Arbeitsblätter zum Ausdrucken',
            'print_note' => '4 Seiten: Aufwärmen, Übung 1, Übung 2, Lösungen',
            'print_btn' => 'Drucken / als PDF speichern', 'pdf_btn' => 'PDF herunterladen',
            'lesson_link' => 'Erklärung und Online-Übung',
            'p_warmup' => 'Aufwärmen', 'p_prac1' => 'Übung 1', 'p_prac2' => 'Übung 2',
            'p_key' => 'Lösungen', 'name' => 'Name', 'date' => 'Datum', 'score' => 'Punkte',
            'circle' => 'Kreise die Nummer der richtigen Antwort ein.', 'total_q' => '%d Aufgaben',
            'for_check' => 'Zum Kontrollieren',
            'license' => 'Kostenlos zum Ausdrucken und Kopieren für zu Hause und den Unterricht.',
            'worksheets' => 'Arbeitsblätter', 'grade_ws' => '%2$s %1$s Arbeitsblätter',
            'notfound' => 'Seite nicht gefunden', 'back_home' => 'Zurück zu allen Arbeitsblättern',
            'skills_count' => '%d Themen', 'free' => 'Kostenlos · ohne Anmeldung',
            'by_grade' => 'nach Klassen', 'pin_save' => 'Auf Pinterest merken',
            'grade_title_sfx' => ': kostenlos ausdrucken + online üben',
            'grade_desc' => 'Kostenlose %2$s-Arbeitsblätter für die %1$s nach den %3$s: %4$s. 100 Übungsaufgaben pro Thema und Lösungen zum Ausdrucken.',
            'list_sep' => ', ', 'paren' => ' (%s)', 'topics_all' => 'Themen über alle %s', 'pages4' => '4 Seiten',
            'subj_title' => 'Kostenlose %1$s-Arbeitsblätter %2$s (%3$s)', 'subj_h1' => '%s-Arbeitsblätter', 'browse_topic' => 'Nach Themen suchen',
            'country_title' => 'Kostenlose Arbeitsblätter für %1$s (%2$s)', 'country_h1' => 'Arbeitsblätter für %s',
            'topic_ws' => '%1$s: Arbeitsblätter (%2$s)', 'topic_h1' => '%s: Arbeitsblätter',
            'pin_unit' => '%2$s %1$s, %3$s: kostenloses Arbeitsblatt mit kurzer Erklärung, 100 Übungsaufgaben und Lösungen.',
            'date_fmt' => 'd.m.Y',
            'pr_title' => '%2$s %1$s: Arbeitsblatt mit Lösungen (zum Ausdrucken, %3$s)',
            'pr_desc' => 'Kostenloses Arbeitsblatt zum Ausdrucken: %2$s, %1$s%3$s. %4$d Aufgaben auf 3 Seiten und ein Lösungsblatt. Direkt ausdrucken oder als PDF speichern.',
            'pr_h' => 'Arbeitsblatt: %1$s (%2$s)', 'pr_pin' => 'Kostenloses Arbeitsblatt zum Ausdrucken: %2$s, %1$s, mit Lösungen.',
            'pv_brand' => '%s Arbeitsblätter', 'pv_cta_unit' => 'KOSTENLOS · Erklärung + 100 Aufgaben + Lösungen',
            'pv_cta_grade' => 'KOSTENLOS · %d Arbeitsblätter zum Ausdrucken', 'pv_cta_topic' => 'KOSTENLOS · %d Themen mit Lösungen',
            'pv_skills' => '%d Themen', 'pv_100each' => 'je 100 Aufgaben', 'pv_keys' => 'Lösungen',
            'pv_lesson' => 'Erklärung', 'pv_lessons' => 'Erklärungen', 'pv_100' => '100 Aufgaben', 'pv_print' => 'Druckvorlage %s',
            'pv_key' => 'Lösungen', 'pv_practice' => 'Übung · %s',
            'pv_name1' => 'Name ______________   Datum ________', 'pv_name2' => 'Name ____________________    Datum __________',
            'pv_foot' => 'Kostenlos · apu2.com/worksheets',
            'gs' => '%2$s %1$s', 'lc' => 'keep', 'range' => '%1$s bis %2$s',
        ),
        // Türkiye: Turkish (Türkiye Yüzyılı Maarif Modeli)
        'tr' => array(
            'home' => 'Çalışma Kâğıtları', 'grades' => 'Sınıflar', 'units' => 'konu',
            'questions' => 'soru', 'points' => 'Konunun özü', 'quiz100' => '100 Soruluk Alıştırma',
            'quiz_lead' => '20 sorudan oluşan 5 set. Cevap ve açıklama hemen görünür.',
            'learn_quiz' => 'Konu anlatımı + 100 soru', 'print' => 'Yazdır', 'pdf' => 'PDF',
            'your_score' => 'Puanın', 'clear_grade' => 'Bu sınıfın puanlarını sil',
            'hook_title' => '100 soruluk alıştırma', 'hook_sub' => '10 set × 10 soru · anında kontrol',
            'hook_go' => 'Alıştırmaya başla', 'faq' => 'Sık sorulan sorular',
            'related' => 'Öğrenmeye devam et', 'prev' => 'Önceki', 'next_u' => 'Sonraki',
            'all_units' => 'Tüm konular:', 'printable_of' => 'Cevap anahtarlı çalışma kâğıdı',
            'standard' => 'Öğretim programı', 'updated' => 'Güncelleme', 'by' => 'Hazırlayan',
            'pick_grade' => 'Sınıf seç', 'pick_subject' => 'Ders seç',
            'print_sheets' => 'Yazdırılabilir çalışma kâğıtları',
            'print_note' => '4 sayfa: Isınma, Alıştırma 1, Alıştırma 2, Cevap anahtarı',
            'print_btn' => 'Yazdır / PDF olarak kaydet', 'pdf_btn' => 'PDF indir',
            'lesson_link' => 'Konu anlatımı ve çevrim içi alıştırma',
            'p_warmup' => 'Isınma', 'p_prac1' => 'Alıştırma 1', 'p_prac2' => 'Alıştırma 2',
            'p_key' => 'Cevap anahtarı', 'name' => 'Ad Soyad', 'date' => 'Tarih', 'score' => 'Puan',
            'circle' => 'Doğru cevabın numarasını daire içine al.', 'total_q' => '%d soru',
            'for_check' => 'Kontrol için',
            'license' => 'Evde ve sınıfta ücretsiz yazdırılabilir ve çoğaltılabilir.',
            'worksheets' => 'Çalışma Kâğıtları', 'grade_ws' => '%1$s %2$s Çalışma Kâğıtları',
            'notfound' => 'Sayfa bulunamadı', 'back_home' => 'Tüm çalışma kâğıtlarına dön',
            'skills_count' => '%d konu', 'free' => 'Ücretsiz · üyelik yok',
            'by_grade' => 'sınıflara göre', 'pin_save' => 'Pinterest’e kaydet',
            'grade_title_sfx' => ': Ücretsiz Çalışma Kâğıtları ve Çevrim İçi Alıştırma',
            'grade_desc' => '%3$s ile uyumlu ücretsiz %1$s %2$s çalışma kâğıtları: %4$s. Her konuda 100 alıştırma sorusu ve yazdırılabilir cevap anahtarı.',
            'list_sep' => ', ', 'paren' => ' (%s)', 'topics_all' => 'Tüm %s konuları', 'pages4' => '4 sayfa',
            'subj_title' => 'Ücretsiz %1$s Çalışma Kâğıtları, %2$s (%3$s)', 'subj_h1' => '%s Çalışma Kâğıtları', 'browse_topic' => 'Konulara göre bul',
            'country_title' => '%1$s için Ücretsiz Çalışma Kâğıtları (%2$s)', 'country_h1' => '%s Çalışma Kâğıtları',
            'topic_ws' => '%1$s Çalışma Kâğıtları: %2$s', 'topic_h1' => '%s Çalışma Kâğıtları',
            'pin_unit' => 'Ücretsiz %1$s %2$s çalışma kâğıdı: %3$s. Kısa konu anlatımı, 100 soru ve cevap anahtarı.',
            'date_fmt' => 'd.m.Y',
            'pr_title' => '%1$s %2$s Çalışma Kâğıdı, Cevap Anahtarlı (Yazdırılabilir, %3$s)',
            'pr_desc' => 'Yazdırılabilir ücretsiz çalışma kâğıdı: %2$s, %1$s%3$s. 3 sayfada %4$d soru ve 1 sayfa cevap anahtarı. Hemen yazdır veya PDF olarak kaydet.',
            'pr_h' => 'Çalışma kâğıdı: %1$s (%2$s)', 'pr_pin' => 'Yazdırılabilir ücretsiz çalışma kâğıdı: %2$s, %1$s, cevap anahtarlı.',
            'pv_brand' => '%s Çalışma Kâğıtları', 'pv_cta_unit' => 'ÜCRETSİZ · Konu + 100 soru + cevap anahtarı',
            'pv_cta_grade' => 'ÜCRETSİZ · %d yazdırılabilir çalışma kâğıdı', 'pv_cta_topic' => 'ÜCRETSİZ · Cevap anahtarlı %d konu',
            'pv_skills' => '%d konu', 'pv_100each' => 'Her konuda 100 soru', 'pv_keys' => 'Cevap anahtarı',
            'pv_lesson' => 'Konu anlatımı', 'pv_lessons' => 'Konu anlatımları', 'pv_100' => '100 soru', 'pv_print' => '%s yazdır',
            'pv_key' => 'Cevap anahtarı', 'pv_practice' => 'Alıştırma · %s',
            'pv_name1' => 'Ad Soyad ______________   Tarih ________', 'pv_name2' => 'Ad Soyad ____________________    Tarih __________',
            'pv_foot' => 'Ücretsiz · apu2.com/worksheets',
            'gs' => '%1$s %2$s', 'lc' => 'keep', 'range' => '%1$s – %2$s',
        ),
        // Nederland: Dutch (kerndoelen SLO)
        'nl' => array(
            'home' => 'Werkbladen', 'grades' => 'Groepen', 'units' => 'onderwerpen',
            'questions' => 'vragen', 'points' => 'Het belangrijkste', 'quiz100' => '100 oefenvragen',
            'quiz_lead' => '5 rondes van 20 vragen. Het antwoord en de uitleg zie je meteen.',
            'learn_quiz' => 'Uitleg + 100 vragen', 'print' => 'Printen', 'pdf' => 'PDF',
            'your_score' => 'Jouw score', 'clear_grade' => 'Scores van deze groep wissen',
            'hook_title' => '100 oefenvragen', 'hook_sub' => '10 rondes × 10 vragen · meteen nagekeken',
            'hook_go' => 'Begin met oefenen', 'faq' => 'Veelgestelde vragen',
            'related' => 'Verder oefenen', 'prev' => 'Vorige', 'next_u' => 'Volgende',
            'all_units' => 'Alle onderwerpen:', 'printable_of' => 'Werkbladen met antwoorden',
            'standard' => 'Kerndoelen', 'updated' => 'Bijgewerkt', 'by' => 'Door',
            'pick_grade' => 'Kies een groep', 'pick_subject' => 'Kies een vak',
            'print_sheets' => 'Werkbladen om te printen',
            'print_note' => '4 pagina’s: Opwarmen, Oefenen 1, Oefenen 2, Antwoorden',
            'print_btn' => 'Printen / opslaan als PDF', 'pdf_btn' => 'PDF downloaden',
            'lesson_link' => 'Uitleg en online oefenen',
            'p_warmup' => 'Opwarmen', 'p_prac1' => 'Oefenen 1', 'p_prac2' => 'Oefenen 2',
            'p_key' => 'Antwoorden', 'name' => 'Naam', 'date' => 'Datum', 'score' => 'Score',
            'circle' => 'Omcirkel het goede antwoord.', 'total_q' => '%d vragen',
            'for_check' => 'Om na te kijken',
            'license' => 'Gratis te printen en te kopiëren voor thuis en op school.',
            'worksheets' => 'Werkbladen', 'grade_ws' => '%2$s %1$s – werkbladen',
            'notfound' => 'Pagina niet gevonden', 'back_home' => 'Terug naar alle werkbladen',
            'skills_count' => '%d onderwerpen', 'free' => 'Gratis · zonder inloggen',
            'by_grade' => 'per groep', 'pin_save' => 'Bewaren op Pinterest',
            'grade_title_sfx' => ' met antwoorden en online oefenen',
            'grade_desc' => '%1$s – gratis werkbladen %2$s volgens de %3$s: %4$s. Bij elk onderwerp 100 oefenvragen en antwoorden om te printen.',
            'list_sep' => ', ', 'paren' => ' (%s)', 'topics_all' => 'Onderwerpen voor alle %s', 'pages4' => '4 pagina’s',
            'subj_title' => '%1$s: gratis werkbladen %2$s (%3$s)', 'subj_h1' => '%s – werkbladen', 'browse_topic' => 'Zoeken op thema',
            'country_title' => '%1$s: gratis werkbladen (%2$s)', 'country_h1' => 'Werkbladen voor %s',
            'topic_ws' => '%1$s – werkbladen (%2$s)', 'topic_h1' => '%s – werkbladen',
            'pin_unit' => 'Gratis werkbladen %2$s (%1$s): %3$s. Korte uitleg, 100 vragen en antwoorden.',
            'date_fmt' => 'd-m-Y',
            'pr_title' => 'Werkblad %2$s, %1$s, met antwoorden (om te printen, %3$s)',
            'pr_desc' => 'Gratis werkblad om te printen: %2$s, %1$s%3$s. %4$d vragen op 3 pagina’s en 1 pagina met antwoorden. Meteen printen of opslaan als PDF.',
            'pr_h' => 'Werkblad: %1$s (%2$s)', 'pr_pin' => 'Gratis werkblad om te printen: %2$s, %1$s, met antwoorden.',
            'pv_brand' => 'Werkbladen · %s', 'pv_cta_unit' => 'GRATIS · Uitleg + 100 vragen + antwoorden',
            'pv_cta_grade' => 'GRATIS · %d werkbladen om te printen', 'pv_cta_topic' => 'GRATIS · %d onderwerpen met antwoorden',
            'pv_skills' => '%d onderwerpen', 'pv_100each' => '100 vragen per onderwerp', 'pv_keys' => 'Antwoorden',
            'pv_lesson' => 'Uitleg', 'pv_lessons' => 'Uitleg', 'pv_100' => '100 vragen', 'pv_print' => 'Printen %s',
            'pv_key' => 'Antwoorden', 'pv_practice' => 'Oefenen · %s',
            'pv_name1' => 'Naam ______________   Datum ________', 'pv_name2' => 'Naam ____________________    Datum __________',
            'pv_foot' => 'Gratis · apu2.com/worksheets',
            'gs' => '%2$s %1$s', 'lc' => 'mb', 'range' => '%1$s–%2$s',
        ),
        // Polska: Polish (podstawa programowa)
        'pl' => array(
            'home' => 'Karty pracy', 'grades' => 'Klasy', 'units' => 'tematy',
            'questions' => 'pytań', 'points' => 'Najważniejsze', 'quiz100' => '100 pytań do ćwiczeń',
            'quiz_lead' => '5 serii po 20 pytań. Odpowiedź i wyjaśnienie widzisz od razu.',
            'learn_quiz' => 'Wyjaśnienie + 100 pytań', 'print' => 'Drukuj', 'pdf' => 'PDF',
            'your_score' => 'Twój wynik', 'clear_grade' => 'Usuń wyniki tej klasy',
            'hook_title' => '100 pytań do ćwiczeń', 'hook_sub' => '10 serii × 10 pytań · sprawdzane od razu',
            'hook_go' => 'Zacznij ćwiczyć', 'faq' => 'Często zadawane pytania',
            'related' => 'Ćwicz dalej', 'prev' => 'Poprzedni', 'next_u' => 'Następny',
            'all_units' => 'Wszystkie tematy:', 'printable_of' => 'Karty pracy z odpowiedziami',
            'standard' => 'Podstawa programowa', 'updated' => 'Aktualizacja', 'by' => 'Autor',
            'pick_grade' => 'Wybierz klasę', 'pick_subject' => 'Wybierz przedmiot',
            'print_sheets' => 'Karty pracy do druku',
            'print_note' => '4 strony: Rozgrzewka, Ćwiczenia 1, Ćwiczenia 2, Odpowiedzi',
            'print_btn' => 'Drukuj / zapisz jako PDF', 'pdf_btn' => 'Pobierz PDF',
            'lesson_link' => 'Wyjaśnienie i ćwiczenia online',
            'p_warmup' => 'Rozgrzewka', 'p_prac1' => 'Ćwiczenia 1', 'p_prac2' => 'Ćwiczenia 2',
            'p_key' => 'Odpowiedzi', 'name' => 'Imię i nazwisko', 'date' => 'Data', 'score' => 'Wynik',
            'circle' => 'Zakreśl dobrą odpowiedź.', 'total_q' => '%d pytań',
            'for_check' => 'Do sprawdzenia',
            'license' => 'Bezpłatnie do drukowania i kopiowania w domu i w szkole.',
            'worksheets' => 'Karty pracy', 'grade_ws' => '%2$s. %1$s – karty pracy',
            'notfound' => 'Nie znaleziono strony', 'back_home' => 'Wróć do wszystkich kart pracy',
            'skills_count' => 'Tematów: %d', 'free' => 'Bezpłatnie · bez logowania',
            'by_grade' => 'według klas', 'pin_save' => 'Zapisz na Pintereście',
            'grade_title_sfx' => ' z odpowiedziami i ćwiczeniami online',
            'grade_desc' => '%1$s – bezpłatne karty pracy: %2$s zgodnie z dokumentem %3$s: %4$s. Przy każdym temacie 100 pytań i odpowiedzi do druku.',
            'list_sep' => ', ', 'paren' => ' (%s)', 'topics_all' => 'Tematy we wszystkich klasach', 'pages4' => '4 strony',
            'subj_title' => '%1$s: bezpłatne karty pracy, %2$s (%3$s)', 'subj_h1' => '%s – karty pracy', 'browse_topic' => 'Szukaj według tematu',
            'country_title' => '%1$s: bezpłatne karty pracy (%2$s)', 'country_h1' => 'Karty pracy – %s',
            'topic_ws' => '%1$s – karty pracy (%2$s)', 'topic_h1' => '%s – karty pracy',
            'pin_unit' => 'Bezpłatne karty pracy: %2$s (%1$s): %3$s. Krótkie wyjaśnienie, 100 pytań i odpowiedzi.',
            'date_fmt' => 'd.m.Y',
            'pr_title' => 'Karta pracy: %2$s, %1$s, z odpowiedziami (do druku, %3$s)',
            'pr_desc' => 'Bezpłatna karta pracy do druku: %2$s, %1$s%3$s. %4$d pytań na 3 stronach i 1 strona z odpowiedziami. Wydrukuj od razu lub zapisz jako PDF.',
            'pr_h' => 'Karta pracy: %1$s (%2$s)', 'pr_pin' => 'Bezpłatna karta pracy do druku: %2$s, %1$s, z odpowiedziami.',
            'pv_brand' => 'Karty pracy · %s', 'pv_cta_unit' => 'BEZPŁATNIE · Wyjaśnienie + 100 pytań + odpowiedzi',
            'pv_cta_grade' => 'BEZPŁATNIE · %d kart pracy do druku', 'pv_cta_topic' => 'BEZPŁATNIE · %d tematów z odpowiedziami',
            'pv_skills' => 'Tematów: %d', 'pv_100each' => '100 pytań w każdym temacie', 'pv_keys' => 'Odpowiedzi',
            'pv_lesson' => 'Wyjaśnienie', 'pv_lessons' => 'Wyjaśnienia', 'pv_100' => '100 pytań', 'pv_print' => 'Druk %s',
            'pv_key' => 'Odpowiedzi', 'pv_practice' => 'Ćwiczenia · %s',
            'pv_name1' => 'Imię ______________   Data ________', 'pv_name2' => 'Imię i nazwisko ____________________    Data __________',
            'pv_foot' => 'Bezpłatnie · apu2.com/worksheets',
            'gs' => '%2$s, %1$s', 'lc' => 'mb', 'range' => '%1$s–%2$s',
        ),
        // Sverige: Swedish (Lgr22)
        'sv' => array(
            'home' => 'Arbetsblad', 'grades' => 'Årskurser', 'units' => 'områden',
            'questions' => 'uppgifter', 'points' => 'Det viktigaste', 'quiz100' => '100 övningsuppgifter',
            'quiz_lead' => '5 omgångar med 20 uppgifter. Svar och förklaring visas direkt.',
            'learn_quiz' => 'Genomgång + 100 uppgifter', 'print' => 'Skriv ut', 'pdf' => 'PDF',
            'your_score' => 'Ditt resultat', 'clear_grade' => 'Radera resultaten för den här årskursen',
            'hook_title' => '100 övningsuppgifter', 'hook_sub' => '10 omgångar × 10 uppgifter · rättas direkt',
            'hook_go' => 'Börja öva', 'faq' => 'Vanliga frågor',
            'related' => 'Fortsätt öva', 'prev' => 'Föregående', 'next_u' => 'Nästa',
            'all_units' => 'Alla områden:', 'printable_of' => 'Arbetsblad med facit',
            'standard' => 'Läroplan', 'updated' => 'Uppdaterad', 'by' => 'Av',
            'pick_grade' => 'Välj årskurs', 'pick_subject' => 'Välj ämne',
            'print_sheets' => 'Arbetsblad att skriva ut',
            'print_note' => '4 sidor: Uppvärmning, Övning 1, Övning 2, Facit',
            'print_btn' => 'Skriv ut / spara som PDF', 'pdf_btn' => 'Ladda ner PDF',
            'lesson_link' => 'Genomgång och övning på nätet',
            'p_warmup' => 'Uppvärmning', 'p_prac1' => 'Övning 1', 'p_prac2' => 'Övning 2',
            'p_key' => 'Facit', 'name' => 'Namn', 'date' => 'Datum', 'score' => 'Poäng',
            'circle' => 'Ringa in rätt svar.', 'total_q' => '%d uppgifter',
            'for_check' => 'För rättning',
            'license' => 'Fritt att skriva ut och kopiera hemma och i skolan.',
            'worksheets' => 'Arbetsblad', 'grade_ws' => '%2$s %1$s – arbetsblad',
            'notfound' => 'Sidan hittades inte', 'back_home' => 'Tillbaka till alla arbetsblad',
            'skills_count' => '%d områden', 'free' => 'Gratis · ingen inloggning',
            'by_grade' => 'per årskurs', 'pin_save' => 'Spara på Pinterest',
            'grade_title_sfx' => ' med facit och övning på nätet',
            'grade_desc' => '%1$s – gratis arbetsblad i %2$s enligt %3$s: %4$s. Varje område har 100 övningsuppgifter och facit att skriva ut.',
            'list_sep' => ', ', 'paren' => ' (%s)', 'topics_all' => 'Områden för alla %s', 'pages4' => '4 sidor',
            'subj_title' => '%1$s: gratis arbetsblad %2$s (%3$s)', 'subj_h1' => '%s – arbetsblad', 'browse_topic' => 'Sök efter område',
            'country_title' => '%1$s: gratis arbetsblad (%2$s)', 'country_h1' => 'Arbetsblad för %s',
            'topic_ws' => '%1$s – arbetsblad (%2$s)', 'topic_h1' => '%s – arbetsblad',
            'pin_unit' => 'Gratis arbetsblad i %2$s (%1$s): %3$s. Kort genomgång, 100 uppgifter och facit.',
            'date_fmt' => 'Y-m-d',
            'pr_title' => 'Arbetsblad %2$s, %1$s, med facit (att skriva ut, %3$s)',
            'pr_desc' => 'Gratis arbetsblad att skriva ut: %2$s, %1$s%3$s. %4$d uppgifter på 3 sidor och 1 sida facit. Skriv ut direkt eller spara som PDF.',
            'pr_h' => 'Arbetsblad: %1$s (%2$s)', 'pr_pin' => 'Gratis arbetsblad att skriva ut: %2$s, %1$s, med facit.',
            'pv_brand' => 'Arbetsblad · %s', 'pv_cta_unit' => 'GRATIS · Genomgång + 100 uppgifter + facit',
            'pv_cta_grade' => 'GRATIS · %d arbetsblad att skriva ut', 'pv_cta_topic' => 'GRATIS · %d områden med facit',
            'pv_skills' => '%d områden', 'pv_100each' => '100 uppgifter per område', 'pv_keys' => 'Facit',
            'pv_lesson' => 'Genomgång', 'pv_lessons' => 'Genomgångar', 'pv_100' => '100 uppgifter', 'pv_print' => 'Utskrift %s',
            'pv_key' => 'Facit', 'pv_practice' => 'Övning · %s',
            'pv_name1' => 'Namn ______________   Datum ________', 'pv_name2' => 'Namn ____________________    Datum __________',
            'pv_foot' => 'Gratis · apu2.com/worksheets',
            'gs' => '%2$s %1$s', 'lc' => 'mb', 'range' => '%1$s–%2$s',
        ),
        // Norge: Norwegian bokmål (LK20)
        'nb' => array(
            'home' => 'Arbeidsark', 'grades' => 'Trinn', 'units' => 'emner',
            'questions' => 'oppgaver', 'points' => 'Det viktigste', 'quiz100' => '100 øvingsoppgaver',
            'quiz_lead' => '5 runder med 20 oppgaver. Svar og forklaring vises med en gang.',
            'learn_quiz' => 'Gjennomgang + 100 oppgaver', 'print' => 'Skriv ut', 'pdf' => 'PDF',
            'your_score' => 'Ditt resultat', 'clear_grade' => 'Slett resultatene for dette trinnet',
            'hook_title' => '100 øvingsoppgaver', 'hook_sub' => '10 runder × 10 oppgaver · rettes med en gang',
            'hook_go' => 'Begynn å øve', 'faq' => 'Vanlige spørsmål',
            'related' => 'Øv videre', 'prev' => 'Forrige', 'next_u' => 'Neste',
            'all_units' => 'Alle emner:', 'printable_of' => 'Arbeidsark med fasit',
            'standard' => 'Læreplan', 'updated' => 'Oppdatert', 'by' => 'Av',
            'pick_grade' => 'Velg trinn', 'pick_subject' => 'Velg fag',
            'print_sheets' => 'Arbeidsark til utskrift',
            'print_note' => '4 sider: Oppvarming, Øving 1, Øving 2, Fasit',
            'print_btn' => 'Skriv ut / lagre som PDF', 'pdf_btn' => 'Last ned PDF',
            'lesson_link' => 'Gjennomgang og øving på nett',
            'p_warmup' => 'Oppvarming', 'p_prac1' => 'Øving 1', 'p_prac2' => 'Øving 2',
            'p_key' => 'Fasit', 'name' => 'Navn', 'date' => 'Dato', 'score' => 'Poeng',
            'circle' => 'Sett ring rundt riktig svar.', 'total_q' => '%d oppgaver',
            'for_check' => 'Til retting',
            'license' => 'Fritt å skrive ut og kopiere hjemme og på skolen.',
            'worksheets' => 'Arbeidsark', 'grade_ws' => '%2$s %1$s – arbeidsark',
            'notfound' => 'Fant ikke siden', 'back_home' => 'Tilbake til alle arbeidsark',
            'skills_count' => '%d emner', 'free' => 'Gratis · ingen innlogging',
            'by_grade' => 'per trinn', 'pin_save' => 'Lagre på Pinterest',
            'grade_title_sfx' => ' med fasit og øving på nett',
            'grade_desc' => '%1$s – gratis arbeidsark i %2$s etter %3$s: %4$s. Hvert emne har 100 øvingsoppgaver og fasit til utskrift.',
            'list_sep' => ', ', 'paren' => ' (%s)', 'topics_all' => 'Emner for alle %s', 'pages4' => '4 sider',
            'subj_title' => '%1$s: gratis arbeidsark %2$s (%3$s)', 'subj_h1' => '%s – arbeidsark', 'browse_topic' => 'Søk etter emne',
            'country_title' => '%1$s: gratis arbeidsark (%2$s)', 'country_h1' => 'Arbeidsark for %s',
            'topic_ws' => '%1$s – arbeidsark (%2$s)', 'topic_h1' => '%s – arbeidsark',
            'pin_unit' => 'Gratis arbeidsark i %2$s (%1$s): %3$s. Kort gjennomgang, 100 oppgaver og fasit.',
            'date_fmt' => 'd.m.Y',
            'pr_title' => 'Arbeidsark %2$s, %1$s, med fasit (til utskrift, %3$s)',
            'pr_desc' => 'Gratis arbeidsark til utskrift: %2$s, %1$s%3$s. %4$d oppgaver på 3 sider og 1 side fasit. Skriv ut med en gang eller lagre som PDF.',
            'pr_h' => 'Arbeidsark: %1$s (%2$s)', 'pr_pin' => 'Gratis arbeidsark til utskrift: %2$s, %1$s, med fasit.',
            'pv_brand' => 'Arbeidsark · %s', 'pv_cta_unit' => 'GRATIS · Gjennomgang + 100 oppgaver + fasit',
            'pv_cta_grade' => 'GRATIS · %d arbeidsark til utskrift', 'pv_cta_topic' => 'GRATIS · %d emner med fasit',
            'pv_skills' => '%d emner', 'pv_100each' => '100 oppgaver per emne', 'pv_keys' => 'Fasit',
            'pv_lesson' => 'Gjennomgang', 'pv_lessons' => 'Gjennomganger', 'pv_100' => '100 oppgaver', 'pv_print' => 'Utskrift %s',
            'pv_key' => 'Fasit', 'pv_practice' => 'Øving · %s',
            'pv_name1' => 'Navn ______________   Dato ________', 'pv_name2' => 'Navn ____________________    Dato __________',
            'pv_foot' => 'Gratis · apu2.com/worksheets',
            'gs' => '%2$s %1$s', 'lc' => 'mb', 'range' => '%1$s–%2$s',
        ),
        'da' => array(
            'home' => 'Arbejdsark', 'grades' => 'Klasser', 'units' => 'emner',
            'questions' => 'opgaver', 'points' => 'Det vigtigste', 'quiz100' => '100 øvelsesopgaver',
            'quiz_lead' => '5 runder med 20 opgaver. Svar og forklaring vises med det samme.',
            'learn_quiz' => 'Gennemgang + 100 opgaver', 'print' => 'Udskriv', 'pdf' => 'PDF',
            'your_score' => 'Dit resultat', 'clear_grade' => 'Slet resultaterne for denne klasse',
            'hook_title' => '100 øvelsesopgaver', 'hook_sub' => '10 runder × 10 opgaver · rettes med det samme',
            'hook_go' => 'Begynd at øve', 'faq' => 'Ofte stillede spørgsmål',
            'related' => 'Øv videre', 'prev' => 'Foregående', 'next_u' => 'Næste',
            'all_units' => 'Alle emner:', 'printable_of' => 'Arbejdsark med facit',
            'standard' => 'Læreplan', 'updated' => 'Opdateret', 'by' => 'Af',
            'pick_grade' => 'Vælg klasse', 'pick_subject' => 'Vælg fag',
            'print_sheets' => 'Arbejdsark til udskrift',
            'print_note' => '4 sider: Opvarmning, Øvelse 1, Øvelse 2, Fasit',
            'print_btn' => 'Udskriv / gem som PDF', 'pdf_btn' => 'Download PDF',
            'lesson_link' => 'Gennemgang og øvelse online',
            'p_warmup' => 'Opvarmning', 'p_prac1' => 'Øvelse 1', 'p_prac2' => 'Øvelse 2',
            'p_key' => 'Facit', 'name' => 'Navn', 'date' => 'Dato', 'score' => 'Point',
            'circle' => 'Sæt ring rundt rigtigt svar.', 'total_q' => '%d opgaver',
            'for_check' => 'Til rettelse',
            'license' => 'Frit at udskrive og kopiere hjemme og på skolen.',
            'worksheets' => 'Arbejdsark', 'grade_ws' => '%2$s %1$s – arbejdsark',
            'notfound' => 'Fandt ikke siden', 'back_home' => 'Tilbage til alle arbejdsark',
            'skills_count' => '%d emner', 'free' => 'Gratis · ingen login',
            'by_grade' => 'pr. klasse', 'pin_save' => 'Gem på Pinterest',
            'grade_title_sfx' => ' med facit og øvelse online',
            'grade_desc' => '%1$s – gratis arbejdsark i %2$s efter %3$s: %4$s. Hvert emne har 100 øvelsesopgaver og facit til udskrift.',
            'list_sep' => ', ', 'paren' => ' (%s)', 'topics_all' => 'Emner for alle %s', 'pages4' => '4 sider',
            'subj_title' => '%1$s: gratis arbejdsark %2$s (%3$s)', 'subj_h1' => '%s – arbejdsark', 'browse_topic' => 'Find efter emne',
            'country_title' => '%1$s: gratis arbejdsark (%2$s)', 'country_h1' => 'Arbejdsark for %s',
            'topic_ws' => '%1$s – arbejdsark (%2$s)', 'topic_h1' => '%s – arbejdsark',
            'pin_unit' => 'Gratis arbejdsark i %2$s (%1$s): %3$s. Kort gennemgang, 100 opgaver og facit.',
            'date_fmt' => 'd.m.Y',
            'pr_title' => 'Arbejdsark %2$s, %1$s, med facit (til udskrift, %3$s)',
            'pr_desc' => 'Gratis arbejdsark til udskrift: %2$s, %1$s%3$s. %4$d opgaver på 3 sider og 1 side facit. Udskriv med det samme eller gem som PDF.',
            'pr_h' => 'Arbejdsark: %1$s (%2$s)', 'pr_pin' => 'Gratis arbejdsark til udskrift: %2$s, %1$s, med facit.',
            'pv_brand' => 'Arbejdsark · %s', 'pv_cta_unit' => 'GRATIS · Gennemgang + 100 opgaver + facit',
            'pv_cta_grade' => 'GRATIS · %d arbejdsark til udskrift', 'pv_cta_topic' => 'GRATIS · %d emner med facit',
            'pv_skills' => '%d emner', 'pv_100each' => '100 opgaver per emne', 'pv_keys' => 'Facit',
            'pv_lesson' => 'Gennemgang', 'pv_lessons' => 'Gennemgange', 'pv_100' => '100 opgaver', 'pv_print' => 'Udskrift %s',
            'pv_key' => 'Facit', 'pv_practice' => 'Øvelse · %s',
            'pv_name1' => 'Navn ______________   Dato. ________', 'pv_name2' => 'Navn ____________________    Dato. __________',
            'pv_foot' => 'Gratis · apu2.com/worksheets',
            'gs' => '%2$s %1$s', 'lc' => 'mb', 'range' => '%1$s–%2$s',
        ),
        // Việt Nam: Vietnamese (Chương trình GDPT 2018)
        'vi' => array(
            'home' => 'Phiếu bài tập', 'grades' => 'Các lớp', 'units' => 'bài',
            'questions' => 'câu', 'points' => 'Ghi nhớ', 'quiz100' => 'Luyện tập 100 câu',
            'quiz_lead' => '5 lượt, mỗi lượt 20 câu. Đáp án và lời giải hiện ngay.',
            'learn_quiz' => 'Bài học + 100 câu', 'print' => 'In', 'pdf' => 'PDF',
            'your_score' => 'Điểm của em', 'clear_grade' => 'Xóa điểm của lớp này',
            'hook_title' => 'Luyện tập 100 câu', 'hook_sub' => '10 lượt × 10 câu · chấm ngay',
            'hook_go' => 'Bắt đầu luyện tập', 'faq' => 'Câu hỏi thường gặp',
            'related' => 'Học tiếp', 'prev' => 'Bài trước', 'next_u' => 'Bài sau',
            'all_units' => 'Tất cả các bài:', 'printable_of' => 'Phiếu bài tập có đáp án',
            'standard' => 'Chương trình', 'updated' => 'Cập nhật', 'by' => 'Biên soạn',
            'pick_grade' => 'Chọn lớp', 'pick_subject' => 'Chọn môn',
            'print_sheets' => 'Phiếu bài tập để in',
            'print_note' => '4 trang: Khởi động, Luyện tập 1, Luyện tập 2, Đáp án',
            'print_btn' => 'In / lưu thành PDF', 'pdf_btn' => 'Tải PDF',
            'lesson_link' => 'Bài học và luyện tập trực tuyến',
            'p_warmup' => 'Khởi động', 'p_prac1' => 'Luyện tập 1', 'p_prac2' => 'Luyện tập 2',
            'p_key' => 'Đáp án', 'name' => 'Họ và tên', 'date' => 'Ngày', 'score' => 'Điểm',
            'circle' => 'Khoanh vào số đặt trước câu trả lời đúng.', 'total_q' => '%d câu',
            'for_check' => 'Để kiểm tra',
            'license' => 'Được in và sao chép miễn phí để dùng ở nhà và ở trường.',
            'worksheets' => 'Phiếu bài tập', 'grade_ws' => 'Phiếu bài tập %2$s %1$s',
            'notfound' => 'Không tìm thấy trang', 'back_home' => 'Quay lại tất cả phiếu bài tập',
            'skills_count' => '%d bài', 'free' => 'Miễn phí · không cần đăng ký',
            'by_grade' => 'theo lớp', 'pin_save' => 'Lưu lên Pinterest',
            'grade_title_sfx' => ': phiếu bài tập miễn phí có đáp án',
            'grade_desc' => 'Phiếu bài tập %2$s %1$s miễn phí theo %3$s: %4$s. Mỗi bài có 100 câu luyện tập và đáp án để in.',
            'list_sep' => ', ', 'paren' => ' (%s)', 'topics_all' => 'Các chủ đề %s', 'pages4' => '4 trang',
            'subj_title' => 'Phiếu bài tập %1$s miễn phí, %2$s (%3$s)', 'subj_h1' => 'Phiếu bài tập %s', 'browse_topic' => 'Tìm theo chủ đề',
            'country_title' => 'Phiếu bài tập miễn phí cho %1$s (%2$s)', 'country_h1' => 'Phiếu bài tập %s',
            'topic_ws' => 'Phiếu bài tập %1$s: %2$s', 'topic_h1' => 'Phiếu bài tập %s',
            'pin_unit' => 'Phiếu bài tập %2$s %1$s miễn phí: %3$s. Bài học ngắn, 100 câu và đáp án.',
            'date_fmt' => 'd/m/Y',
            'pr_title' => 'Phiếu bài tập %2$s %1$s có đáp án (để in, %3$s)',
            'pr_desc' => 'Phiếu bài tập miễn phí để in: %2$s, %1$s%3$s. %4$d câu trong 3 trang và 1 trang đáp án. In ngay hoặc lưu thành PDF.',
            'pr_h' => 'Phiếu bài tập: %1$s (%2$s)', 'pr_pin' => 'Phiếu bài tập miễn phí để in: %2$s, %1$s, có đáp án.',
            'pv_brand' => 'Phiếu bài tập · %s', 'pv_cta_unit' => 'MIỄN PHÍ · Bài học + 100 câu + đáp án',
            'pv_cta_grade' => 'MIỄN PHÍ · %d phiếu bài tập để in', 'pv_cta_topic' => 'MIỄN PHÍ · %d bài có đáp án',
            'pv_skills' => '%d bài', 'pv_100each' => 'Mỗi bài 100 câu', 'pv_keys' => 'Đáp án',
            'pv_lesson' => 'Bài học', 'pv_lessons' => 'Bài học', 'pv_100' => '100 câu', 'pv_print' => 'In %s',
            'pv_key' => 'Đáp án', 'pv_practice' => 'Luyện tập · %s',
            'pv_name1' => 'Họ và tên ______________   Ngày ________', 'pv_name2' => 'Họ và tên ____________________    Ngày __________',
            'pv_foot' => 'Miễn phí · apu2.com/worksheets',
            'gs' => '%2$s %1$s', 'lc' => 'mb', 'range' => '%1$s – %2$s',
        ),
        // Thailand: Thai (หลักสูตรแกนกลางการศึกษาขั้นพื้นฐาน พ.ศ. 2551 ฉบับปรับปรุง พ.ศ. 2560)
        'th' => array(
            'home' => 'แบบฝึกหัด', 'grades' => 'ระดับชั้น', 'units' => 'เรื่อง',
            'questions' => 'ข้อ', 'points' => 'สรุปสั้น ๆ', 'quiz100' => 'แบบฝึกหัด 100 ข้อ',
            'quiz_lead' => '5 ชุด ชุดละ 20 ข้อ ตอบแล้วเห็นเฉลยและคำอธิบายทันที',
            'learn_quiz' => 'บทเรียน + 100 ข้อ', 'print' => 'พิมพ์', 'pdf' => 'PDF',
            'your_score' => 'คะแนนของฉัน', 'clear_grade' => 'ลบคะแนนของชั้นนี้',
            'hook_title' => 'แบบฝึกหัด 100 ข้อ', 'hook_sub' => '10 ชุด × 10 ข้อ · ตรวจทันที',
            'hook_go' => 'เริ่มทำแบบฝึกหัด', 'faq' => 'คำถามที่พบบ่อย',
            'related' => 'เรียนต่อ', 'prev' => 'เรื่องก่อนหน้า', 'next_u' => 'เรื่องถัดไป',
            'all_units' => 'ทุกเรื่อง:', 'printable_of' => 'ใบงานพร้อมเฉลย',
            'standard' => 'หลักสูตร', 'updated' => 'ปรับปรุงเมื่อ', 'by' => 'จัดทำโดย',
            'pick_grade' => 'เลือกระดับชั้น', 'pick_subject' => 'เลือกวิชา',
            'print_sheets' => 'ใบงานสำหรับพิมพ์',
            'print_note' => '4 หน้า: อุ่นเครื่อง แบบฝึกหัด 1 แบบฝึกหัด 2 เฉลย',
            'print_btn' => 'พิมพ์ / บันทึกเป็น PDF', 'pdf_btn' => 'ดาวน์โหลด PDF',
            'lesson_link' => 'บทเรียนและแบบฝึกหัดออนไลน์',
            'p_warmup' => 'อุ่นเครื่อง', 'p_prac1' => 'แบบฝึกหัด 1', 'p_prac2' => 'แบบฝึกหัด 2',
            'p_key' => 'เฉลย', 'name' => 'ชื่อ', 'date' => 'วันที่', 'score' => 'คะแนน',
            'circle' => 'วงกลมหมายเลขหน้าคำตอบที่ถูกต้อง', 'total_q' => '%d ข้อ',
            'for_check' => 'สำหรับตรวจคำตอบ',
            'license' => 'พิมพ์และถ่ายเอกสารได้ฟรี ทั้งที่บ้านและที่โรงเรียน',
            'worksheets' => 'แบบฝึกหัด', 'grade_ws' => 'แบบฝึกหัด%2$s %1$s',
            'notfound' => 'ไม่พบหน้านี้', 'back_home' => 'กลับไปยังแบบฝึกหัดทั้งหมด',
            'skills_count' => '%d เรื่อง', 'free' => 'ฟรี · ไม่ต้องสมัครสมาชิก',
            'by_grade' => 'ตามระดับชั้น', 'pin_save' => 'บันทึกใน Pinterest',
            'grade_title_sfx' => ': แบบฝึกหัดฟรีพร้อมเฉลย',
            'grade_desc' => 'แบบฝึกหัด%2$s %1$s ฟรี ตาม%3$s: %4$s ทุกเรื่องมี 100 ข้อและใบงานพร้อมเฉลยสำหรับพิมพ์',
            'list_sep' => ' ', 'paren' => ' (%s)', 'topics_all' => 'หัวข้อทั้งหมด %s', 'pages4' => '4 หน้า',
            'subj_title' => 'แบบฝึกหัด%1$sฟรี %2$s (%3$s)', 'subj_h1' => 'แบบฝึกหัด%s', 'browse_topic' => 'เลือกตามหัวข้อ',
            'country_title' => 'แบบฝึกหัดฟรีสำหรับ%1$s (%2$s)', 'country_h1' => 'แบบฝึกหัด%s',
            'topic_ws' => 'แบบฝึกหัด%1$s: %2$s', 'topic_h1' => 'แบบฝึกหัด%s',
            'pin_unit' => 'แบบฝึกหัด%2$s %1$s ฟรี: %3$s บทเรียนสั้น 100 ข้อ และเฉลย',
            'date_fmt' => 'd/m/Y',
            'pr_title' => 'ใบงาน%2$s %1$s พร้อมเฉลย (สำหรับพิมพ์ %3$s)',
            'pr_desc' => 'ใบงานฟรีสำหรับพิมพ์: %2$s %1$s%3$s %4$d ข้อ 3 หน้า และเฉลย 1 หน้า พิมพ์ได้ทันทีหรือบันทึกเป็น PDF',
            'pr_h' => 'ใบงาน: %1$s (%2$s)', 'pr_pin' => 'ใบงานฟรีสำหรับพิมพ์: %2$s %1$s พร้อมเฉลย',
            'pv_brand' => 'แบบฝึกหัด · %s', 'pv_cta_unit' => 'ฟรี · บทเรียน + 100 ข้อ + เฉลย',
            'pv_cta_grade' => 'ฟรี · ใบงาน %d เรื่อง', 'pv_cta_topic' => 'ฟรี · %d เรื่องพร้อมเฉลย',
            'pv_skills' => '%d เรื่อง', 'pv_100each' => 'เรื่องละ 100 ข้อ', 'pv_keys' => 'เฉลย',
            'pv_lesson' => 'บทเรียน', 'pv_lessons' => 'บทเรียน', 'pv_100' => '100 ข้อ', 'pv_print' => 'ใบงาน %s',
            'pv_key' => 'เฉลย', 'pv_practice' => 'แบบฝึกหัด · %s',
            'pv_name1' => 'ชื่อ ______________   วันที่ ________', 'pv_name2' => 'ชื่อ ____________________    วันที่ __________',
            'pv_foot' => 'ฟรี · apu2.com/worksheets',
            'gs' => '%2$s %1$s', 'lc' => 'mb', 'range' => '%1$s – %2$s',
        ),
        // Indonesia: Bahasa Indonesia (Kurikulum Merdeka, CP 2025)
        'id' => array(
            'home' => 'Lembar Kerja', 'grades' => 'Kelas', 'units' => 'materi',
            'questions' => 'soal', 'points' => 'Inti materi', 'quiz100' => 'Latihan 100 Soal',
            'quiz_lead' => '5 set, masing-masing 20 soal. Jawaban dan pembahasan langsung muncul.',
            'learn_quiz' => 'Materi + 100 soal', 'print' => 'Cetak', 'pdf' => 'PDF',
            'your_score' => 'Nilaimu', 'clear_grade' => 'Hapus nilai kelas ini',
            'hook_title' => 'Latihan 100 soal', 'hook_sub' => '10 set × 10 soal · langsung dinilai',
            'hook_go' => 'Mulai latihan', 'faq' => 'Pertanyaan yang sering diajukan',
            'related' => 'Lanjut belajar', 'prev' => 'Sebelumnya', 'next_u' => 'Berikutnya',
            'all_units' => 'Semua materi:', 'printable_of' => 'Lembar kerja cetak dengan kunci jawaban',
            'standard' => 'Kurikulum', 'updated' => 'Diperbarui', 'by' => 'Oleh',
            'pick_grade' => 'Pilih kelas', 'pick_subject' => 'Pilih mata pelajaran',
            'print_sheets' => 'Lembar kerja untuk dicetak',
            'print_note' => '4 halaman: Pemanasan, Latihan 1, Latihan 2, Kunci jawaban',
            'print_btn' => 'Cetak / Simpan PDF', 'pdf_btn' => 'Unduh PDF',
            'lesson_link' => 'Materi dan latihan online',
            'p_warmup' => 'Pemanasan', 'p_prac1' => 'Latihan 1', 'p_prac2' => 'Latihan 2',
            'p_key' => 'Kunci jawaban', 'name' => 'Nama', 'date' => 'Tanggal', 'score' => 'Nilai',
            'circle' => 'Lingkari nomor jawaban yang benar.', 'total_q' => '%d soal',
            'for_check' => 'Untuk memeriksa',
            'license' => 'Gratis dicetak dan diperbanyak untuk di rumah dan di kelas.',
            'worksheets' => 'Lembar Kerja', 'grade_ws' => 'Lembar Kerja %2$s %1$s',
            'notfound' => 'Halaman tidak ditemukan', 'back_home' => 'Kembali ke semua lembar kerja',
            'skills_count' => '%d materi', 'free' => 'Gratis · tanpa daftar',
            'by_grade' => 'per kelas', 'pin_save' => 'Simpan ke Pinterest',
            'grade_title_sfx' => ': Lembar Kerja Gratis + Latihan Online',
            'grade_desc' => 'Lembar kerja %2$s %1$s gratis sesuai %3$s: %4$s. Setiap materi berisi 100 soal latihan dan kunci jawaban untuk dicetak.',
            'list_sep' => ', ', 'paren' => ' (%s)', 'topics_all' => 'Topik untuk semua %s', 'pages4' => '4 halaman',
            'subj_title' => 'Lembar Kerja %1$s Gratis %2$s (%3$s)', 'subj_h1' => 'Lembar Kerja %s', 'browse_topic' => 'Cari per topik',
            'country_title' => 'Lembar Kerja Gratis untuk %1$s (%2$s)', 'country_h1' => 'Lembar Kerja %s',
            'topic_ws' => 'Lembar Kerja %1$s: %2$s', 'topic_h1' => 'Lembar Kerja %s',
            'pin_unit' => 'Lembar kerja %2$s %1$s gratis: %3$s. Materi singkat, 100 soal, dan kunci jawaban.',
            'date_fmt' => 'd/m/Y',
            'pr_title' => 'Lembar Kerja %2$s %1$s dengan Kunci Jawaban (Siap Cetak, %3$s)',
            'pr_desc' => 'Lembar kerja gratis untuk dicetak: %2$s, %1$s%3$s. %4$d soal di 3 halaman dan 1 halaman kunci jawaban. Langsung cetak atau simpan sebagai PDF.',
            'pr_h' => 'Lembar kerja: %1$s (%2$s)', 'pr_pin' => 'Lembar kerja gratis siap cetak: %2$s, %1$s, dengan kunci jawaban.',
            'pv_brand' => 'Lembar Kerja %s', 'pv_cta_unit' => 'GRATIS · Materi + 100 soal + kunci jawaban',
            'pv_cta_grade' => 'GRATIS · %d lembar kerja siap cetak', 'pv_cta_topic' => 'GRATIS · %d materi dengan kunci jawaban',
            'pv_skills' => '%d materi', 'pv_100each' => '100 soal per materi', 'pv_keys' => 'Kunci jawaban',
            'pv_lesson' => 'Materi', 'pv_lessons' => 'Materi', 'pv_100' => '100 soal', 'pv_print' => 'Cetak %s',
            'pv_key' => 'Kunci jawaban', 'pv_practice' => 'Latihan · %s',
            'pv_name1' => 'Nama ______________   Tanggal ________', 'pv_name2' => 'Nama ____________________    Tanggal __________',
            'pv_foot' => 'Gratis · apu2.com/worksheets',
            'gs' => '%2$s %1$s', 'lc' => 'keep', 'range' => '%1$s sampai %2$s',
        ),
        // France: French (école élémentaire)
        'fr' => array(
            'home' => 'Fiches', 'grades' => 'Classes', 'units' => 'Notions',
            'questions' => 'exercices', 'points' => 'L’essentiel', 'quiz100' => '100 exercices',
            'quiz_lead' => '5 séries de 20 exercices. Tu vois tout de suite la réponse et une explication.',
            'learn_quiz' => 'Leçon + 100 exercices', 'print' => 'Imprimer', 'pdf' => 'PDF',
            'your_score' => 'Ton score', 'clear_grade' => 'Effacer les scores de cette classe',
            'hook_title' => '100 exercices', 'hook_sub' => '10 séries de 10 · correction immédiate',
            'hook_go' => 'Commencer', 'faq' => 'Questions fréquentes',
            'related' => 'Pour continuer', 'prev' => 'Précédent', 'next_u' => 'Suivant',
            'all_units' => 'Toutes les notions :', 'printable_of' => 'Fiche à imprimer avec corrigé',
            'standard' => 'Programme', 'updated' => 'Mis à jour le', 'by' => 'Par',
            'pick_grade' => 'Choisir une classe', 'pick_subject' => 'Choisir une matière',
            'print_sheets' => 'Fiches à imprimer',
            'print_note' => '4 pages : échauffement, exercices 1, exercices 2, corrigé',
            'print_btn' => 'Imprimer / enregistrer en PDF', 'pdf_btn' => 'Télécharger le PDF',
            'lesson_link' => 'Leçon et exercices en ligne', 'colon' => '&nbsp;:',
            'p_warmup' => 'Échauffement', 'p_prac1' => 'Exercices 1', 'p_prac2' => 'Exercices 2',
            'p_key' => 'Corrigé', 'name' => 'Prénom', 'date' => 'Date', 'score' => 'Score',
            'circle' => 'Entoure le numéro de la bonne réponse.', 'total_q' => '%d exercices',
            'for_check' => 'Pour corriger',
            'license' => 'Gratuit à imprimer et à photocopier pour la maison et la classe.',
            'worksheets' => 'Fiches', 'grade_ws' => 'Fiches de %2$s %1$s',
            'notfound' => 'Page introuvable', 'back_home' => 'Retour à toutes les fiches',
            'skills_count' => '%d notions', 'free' => 'Gratuit · sans inscription',
            'by_grade' => 'par classe', 'pin_save' => 'Enregistrer sur Pinterest',
            'grade_title_sfx' => ' : fiches gratuites à imprimer + exercices en ligne',
            'grade_desc' => 'Fiches de %2$s gratuites pour le %1$s, conformes aux %3$s : %4$s. 100 exercices par notion et un corrigé à imprimer.',
            'list_sep' => ', ', 'paren' => ' (%s)', 'topics_all' => 'Thèmes sur toutes les %s', 'pages4' => '4 pages',
            'subj_title' => 'Fiches de %1$s gratuites %2$s (%3$s)', 'subj_h1' => 'Fiches de %s', 'browse_topic' => 'Chercher par thème',
            'country_title' => 'Fiches gratuites pour la %1$s (%2$s)', 'country_h1' => 'Fiches pour la %s',
            'topic_ws' => '%1$s : fiches (%2$s)', 'topic_h1' => '%s : fiches et exercices',
            'pin_unit' => 'Fiche gratuite de %2$s %1$s, %3$s : leçon courte, 100 exercices et corrigé.',
            'date_fmt' => 'd/m/Y',
            'pr_title' => 'Fiche %1$s, %2$s : exercices avec corrigé (à imprimer, %3$s)',
            'pr_desc' => 'Fiche gratuite à imprimer : %2$s, %1$s%3$s. %4$d exercices sur 3 pages et une page de corrigé. À imprimer directement ou à enregistrer en PDF.',
            'pr_h' => 'Fiche : %1$s (%2$s)', 'pr_pin' => 'Fiche gratuite à imprimer : %2$s, %1$s, avec corrigé.',
            'pv_brand' => 'Fiches %s', 'pv_cta_unit' => 'GRATUIT · leçon + 100 exercices + corrigé',
            'pv_cta_grade' => 'GRATUIT · %d fiches à imprimer', 'pv_cta_topic' => 'GRATUIT · %d notions avec corrigé',
            'pv_skills' => '%d notions', 'pv_100each' => '100 exercices chacune', 'pv_keys' => 'corrigés',
            'pv_lesson' => 'Leçon', 'pv_lessons' => 'Leçons', 'pv_100' => '100 exercices', 'pv_print' => 'Fiche %s',
            'pv_key' => 'Corrigé', 'pv_practice' => 'Exercices · %s',
            'pv_name1' => 'Prénom ______________   Date ________', 'pv_name2' => 'Prénom ____________________    Date __________',
            'pv_foot' => 'Gratuit · apu2.com/worksheets',
            'gs' => '%2$s %1$s', 'range' => 'du %1$s au %2$s',
        ),
        // Brazil: Brazilian Portuguese (Ensino Fundamental, BNCC)
        'pt-BR' => array(
            'home' => 'Atividades', 'grades' => 'Anos', 'units' => 'Conteúdos',
            'questions' => 'exercícios', 'points' => 'Resumo', 'quiz100' => '100 exercícios',
            'quiz_lead' => '5 séries de 20 exercícios. Você vê na hora a resposta certa e a explicação.',
            'learn_quiz' => 'Aula + 100 exercícios', 'print' => 'Imprimir', 'pdf' => 'PDF',
            'your_score' => 'Sua pontuação', 'clear_grade' => 'Apagar as pontuações deste ano',
            'hook_title' => '100 exercícios', 'hook_sub' => '10 séries de 10 · correção na hora',
            'hook_go' => 'Começar', 'faq' => 'Perguntas frequentes',
            'related' => 'Para continuar', 'prev' => 'Anterior', 'next_u' => 'Próximo',
            'all_units' => 'Todos os conteúdos:', 'printable_of' => 'Atividade para imprimir com gabarito',
            'standard' => 'BNCC', 'updated' => 'Atualizado em', 'by' => 'Por',
            'pick_grade' => 'Escolha o ano', 'pick_subject' => 'Escolha a matéria',
            'print_sheets' => 'Atividades para imprimir',
            'print_note' => '4 páginas: aquecimento, exercícios 1, exercícios 2, gabarito',
            'print_btn' => 'Imprimir / salvar em PDF', 'pdf_btn' => 'Baixar o PDF',
            'lesson_link' => 'Aula e exercícios on-line',
            'p_warmup' => 'Aquecimento', 'p_prac1' => 'Exercícios 1', 'p_prac2' => 'Exercícios 2',
            'p_key' => 'Gabarito', 'name' => 'Nome', 'date' => 'Data', 'score' => 'Acertos',
            'circle' => 'Circule o número da resposta certa.', 'total_q' => '%d exercícios',
            'for_check' => 'Para corrigir',
            'license' => 'Grátis para imprimir e copiar para uso em casa e na escola.',
            'worksheets' => 'Atividades', 'grade_ws' => '%2$s – %1$s',
            'notfound' => 'Página não encontrada', 'back_home' => 'Voltar para todas as atividades',
            'skills_count' => '%d conteúdos', 'free' => 'Grátis · sem cadastro',
            'by_grade' => 'por ano', 'pin_save' => 'Salvar no Pinterest',
            'grade_title_sfx' => ': atividades grátis para imprimir + exercícios on-line',
            'grade_desc' => 'Atividades de %2$s grátis para o %1$s, de acordo com a %3$s: %4$s. 100 exercícios por conteúdo e gabarito para imprimir.',
            'list_sep' => ', ', 'paren' => ' (%s)', 'topics_all' => 'Temas em todos os %s', 'pages4' => '4 páginas',
            'subj_title' => 'Atividades de %1$s grátis %2$s (%3$s)', 'subj_h1' => 'Atividades de %s', 'browse_topic' => 'Procurar por tema',
            'country_title' => 'Atividades grátis para o %1$s (%2$s)', 'country_h1' => 'Atividades para o %s',
            'topic_ws' => '%1$s: atividades (%2$s)', 'topic_h1' => '%s: atividades e exercícios',
            'pin_unit' => 'Atividade grátis de %2$s, %1$s, %3$s: aula curta, 100 exercícios e gabarito.',
            'date_fmt' => 'd/m/Y',
            'pr_title' => 'Atividade %1$s, %2$s: exercícios com gabarito (para imprimir, %3$s)',
            'pr_desc' => 'Atividade grátis para imprimir: %2$s, %1$s%3$s. %4$d exercícios em 3 páginas e uma página de gabarito. Imprima direto ou salve em PDF.',
            'pr_h' => 'Atividade: %1$s (%2$s)', 'pr_pin' => 'Atividade grátis para imprimir: %2$s, %1$s, com gabarito.',
            'pv_brand' => 'Atividades %s', 'pv_cta_unit' => 'GRÁTIS · aula + 100 exercícios + gabarito',
            'pv_cta_grade' => 'GRÁTIS · %d atividades para imprimir', 'pv_cta_topic' => 'GRÁTIS · %d conteúdos com gabarito',
            'pv_skills' => '%d conteúdos', 'pv_100each' => '100 exercícios cada', 'pv_keys' => 'gabaritos',
            'pv_lesson' => 'Aula', 'pv_lessons' => 'Aulas', 'pv_100' => '100 exercícios', 'pv_print' => 'Atividade %s',
            'pv_key' => 'Gabarito', 'pv_practice' => 'Exercícios · %s',
            'pv_name1' => 'Nome ______________   Data ________', 'pv_name2' => 'Nome ____________________    Data __________',
            'pv_foot' => 'Grátis · apu2.com/worksheets',
            'gs' => '%2$s %1$s', 'range' => 'do %1$s ao %2$s',
        ),
        // Italy: Italian (scuola primaria)
        'it' => array(
            'home' => 'Schede', 'grades' => 'Classi', 'units' => 'Argomenti',
            'questions' => 'esercizi', 'points' => 'In breve', 'quiz100' => '100 esercizi',
            'quiz_lead' => '5 serie da 20 esercizi. Vedi subito la risposta giusta e la spiegazione.',
            'learn_quiz' => 'Lezione + 100 esercizi', 'print' => 'Stampa', 'pdf' => 'PDF',
            'your_score' => 'Il tuo punteggio', 'clear_grade' => 'Cancella i punteggi di questa classe',
            'hook_title' => '100 esercizi', 'hook_sub' => '10 serie da 10 · correzione immediata',
            'hook_go' => 'Inizia', 'faq' => 'Domande frequenti',
            'related' => 'Per continuare', 'prev' => 'Precedente', 'next_u' => 'Successivo',
            'all_units' => 'Tutti gli argomenti:', 'printable_of' => 'Scheda da stampare con soluzioni',
            'standard' => 'Indicazioni nazionali', 'updated' => 'Aggiornato il', 'by' => 'Di',
            'pick_grade' => 'Scegli una classe', 'pick_subject' => 'Scegli una materia',
            'print_sheets' => 'Schede da stampare',
            'print_note' => '4 pagine: riscaldamento, esercizi 1, esercizi 2, soluzioni',
            'print_btn' => 'Stampa / salva in PDF', 'pdf_btn' => 'Scarica il PDF',
            'lesson_link' => 'Lezione ed esercizi online',
            'p_warmup' => 'Riscaldamento', 'p_prac1' => 'Esercizi 1', 'p_prac2' => 'Esercizi 2',
            'p_key' => 'Soluzioni', 'name' => 'Nome', 'date' => 'Data', 'score' => 'Punteggio',
            'circle' => 'Cerchia il numero della risposta giusta.', 'total_q' => '%d esercizi',
            'for_check' => 'Per correggere',
            'license' => 'Gratis da stampare e fotocopiare per la casa e la classe.',
            'worksheets' => 'Schede', 'grade_ws' => 'Schede di %2$s %1$s',
            'notfound' => 'Pagina non trovata', 'back_home' => 'Torna a tutte le schede',
            'skills_count' => '%d argomenti', 'free' => 'Gratis · senza registrazione',
            'by_grade' => 'per classe', 'pin_save' => 'Salva su Pinterest',
            'grade_title_sfx' => ': schede gratis da stampare + esercizi online',
            'grade_desc' => 'Schede di %2$s gratis per la %1$s, secondo le %3$s: %4$s. 100 esercizi per argomento e le soluzioni da stampare.',
            'list_sep' => ', ', 'paren' => ' (%s)', 'topics_all' => 'Argomenti di tutte le %s', 'pages4' => '4 pagine',
            'subj_title' => 'Schede di %1$s gratis %2$s (%3$s)', 'subj_h1' => 'Schede di %s', 'browse_topic' => 'Cerca per argomento',
            'country_title' => 'Schede gratis per l’%1$s (%2$s)', 'country_h1' => 'Schede per l’%s',
            'topic_ws' => '%1$s: schede (%2$s)', 'topic_h1' => '%s: schede ed esercizi',
            'pin_unit' => 'Scheda gratis di %2$s %1$s, %3$s: lezione breve, 100 esercizi e soluzioni.',
            'date_fmt' => 'd/m/Y',
            'pr_title' => 'Scheda %1$s, %2$s: esercizi con soluzioni (da stampare, %3$s)',
            'pr_desc' => 'Scheda gratis da stampare: %2$s, %1$s%3$s. %4$d esercizi su 3 pagine e una pagina di soluzioni. Da stampare subito o salvare in PDF.',
            'pr_h' => 'Scheda: %1$s (%2$s)', 'pr_pin' => 'Scheda gratis da stampare: %2$s, %1$s, con soluzioni.',
            'pv_brand' => 'Schede %s', 'pv_cta_unit' => 'GRATIS · lezione + 100 esercizi + soluzioni',
            'pv_cta_grade' => 'GRATIS · %d schede da stampare', 'pv_cta_topic' => 'GRATIS · %d argomenti con soluzioni',
            'pv_skills' => '%d argomenti', 'pv_100each' => '100 esercizi ciascuno', 'pv_keys' => 'soluzioni',
            'pv_lesson' => 'Lezione', 'pv_lessons' => 'Lezioni', 'pv_100' => '100 esercizi', 'pv_print' => 'Scheda %s',
            'pv_key' => 'Soluzioni', 'pv_practice' => 'Esercizi · %s',
            'pv_name1' => 'Nome ______________   Data ________', 'pv_name2' => 'Nome ____________________    Data __________',
            'pv_foot' => 'Gratis · apu2.com/worksheets',
            'gs' => '%2$s %1$s', 'range' => 'dalla %1$s alla %2$s',
        ),
        // Spain: Spanish (Educación Primaria, LOMLOE)
        'es' => array(
            'home' => 'Fichas', 'grades' => 'Cursos', 'units' => 'Temas',
            'questions' => 'ejercicios', 'points' => 'En resumen', 'quiz100' => '100 ejercicios',
            'quiz_lead' => '5 series de 20 ejercicios. Ves al momento la respuesta correcta y la explicación.',
            'learn_quiz' => 'Lección + 100 ejercicios', 'print' => 'Imprimir', 'pdf' => 'PDF',
            'your_score' => 'Tu puntuación', 'clear_grade' => 'Borrar las puntuaciones de este curso',
            'hook_title' => '100 ejercicios', 'hook_sub' => '10 series de 10 · corrección al momento',
            'hook_go' => 'Empezar', 'faq' => 'Preguntas frecuentes',
            'related' => 'Para seguir', 'prev' => 'Anterior', 'next_u' => 'Siguiente',
            'all_units' => 'Todos los temas:', 'printable_of' => 'Ficha para imprimir con soluciones',
            'standard' => 'LOMLOE', 'updated' => 'Actualizado el', 'by' => 'Por',
            'pick_grade' => 'Elige un curso', 'pick_subject' => 'Elige una asignatura',
            'print_sheets' => 'Fichas para imprimir',
            'print_note' => '4 páginas: calentamiento, ejercicios 1, ejercicios 2, soluciones',
            'print_btn' => 'Imprimir / guardar en PDF', 'pdf_btn' => 'Descargar el PDF',
            'lesson_link' => 'Lección y ejercicios en línea',
            'p_warmup' => 'Calentamiento', 'p_prac1' => 'Ejercicios 1', 'p_prac2' => 'Ejercicios 2',
            'p_key' => 'Soluciones', 'name' => 'Nombre', 'date' => 'Fecha', 'score' => 'Aciertos',
            'circle' => 'Rodea el número de la respuesta correcta.', 'total_q' => '%d ejercicios',
            'for_check' => 'Para corregir',
            'license' => 'Gratis para imprimir y fotocopiar en casa y en el aula.',
            'worksheets' => 'Fichas', 'grade_ws' => 'Fichas de %2$s de %1$s',
            'notfound' => 'Página no encontrada', 'back_home' => 'Volver a todas las fichas',
            'skills_count' => '%d temas', 'free' => 'Gratis · sin registro',
            'by_grade' => 'por curso', 'pin_save' => 'Guardar en Pinterest',
            'grade_title_sfx' => ': fichas gratis para imprimir + ejercicios en línea',
            'grade_desc' => 'Fichas de %2$s gratis para %1$s, según la %3$s: %4$s. 100 ejercicios por tema y soluciones para imprimir.',
            'list_sep' => ', ', 'paren' => ' (%s)', 'topics_all' => 'Temas de todos los %s', 'pages4' => '4 páginas',
            'subj_title' => 'Fichas de %1$s gratis %2$s (%3$s)', 'subj_h1' => 'Fichas de %s', 'browse_topic' => 'Buscar por tema',
            'country_title' => 'Fichas gratis para %1$s (%2$s)', 'country_h1' => 'Fichas para %s',
            'topic_ws' => '%1$s: fichas (%2$s)', 'topic_h1' => '%s: fichas y ejercicios',
            'pin_unit' => 'Ficha gratis de %2$s de %1$s, %3$s: lección breve, 100 ejercicios y soluciones.',
            'date_fmt' => 'd/m/Y',
            'pr_title' => 'Ficha de %2$s, %1$s: ejercicios con soluciones (para imprimir, %3$s)',
            'pr_desc' => 'Ficha gratis para imprimir: %2$s, %1$s%3$s. %4$d ejercicios en 3 páginas y una página de soluciones. Imprímela directamente o guárdala en PDF.',
            'pr_h' => 'Ficha: %1$s (%2$s)', 'pr_pin' => 'Ficha gratis para imprimir: %2$s, %1$s, con soluciones.',
            'pv_brand' => 'Fichas %s', 'pv_cta_unit' => 'GRATIS · lección + 100 ejercicios + soluciones',
            'pv_cta_grade' => 'GRATIS · %d fichas para imprimir', 'pv_cta_topic' => 'GRATIS · %d temas con soluciones',
            'pv_skills' => '%d temas', 'pv_100each' => '100 ejercicios cada uno', 'pv_keys' => 'soluciones',
            'pv_lesson' => 'Lección', 'pv_lessons' => 'Lecciones', 'pv_100' => '100 ejercicios', 'pv_print' => 'Ficha %s',
            'pv_key' => 'Soluciones', 'pv_practice' => 'Ejercicios · %s',
            'pv_name1' => 'Nombre ______________   Fecha ________', 'pv_name2' => 'Nombre ____________________    Fecha __________',
            'pv_foot' => 'Gratis · apu2.com/worksheets',
            'gs' => '%2$s de %1$s', 'range' => 'de %1$s a %2$s',
        ),
        // Korea: Korean (2022 개정 교육과정)
        'ja' => array(
            'home' => 'プリント', 'grades' => '学年', 'units' => '単元',
            'questions' => '問', 'points' => 'ポイント', 'quiz100' => '100問で練習',
            'quiz_lead' => '20問×5セット。答えると、すぐに正解と解説が出ます。',
            'learn_quiz' => 'ポイント＋100問', 'print' => '印刷', 'pdf' => 'PDF',
            'your_score' => 'あなたの成績', 'clear_grade' => 'この学年の成績を消す',
            'hook_title' => '100問で練習', 'hook_sub' => '10問×10セット・すぐに答え合わせ',
            'hook_go' => '練習をはじめる', 'faq' => 'よくある質問',
            'related' => 'つづけて学ぶ', 'prev' => 'まえへ', 'next_u' => 'つぎへ',
            'all_units' => 'すべての単元：', 'printable_of' => '印刷プリント（答えつき）',
            'standard' => '学習指導要領', 'updated' => '更新', 'by' => '作成',
            'pick_grade' => '学年をえらぶ', 'pick_subject' => '教科をえらぶ',
            'print_sheets' => '印刷プリント',
            'print_note' => '全4ページ：ウォームアップ、練習1、練習2、答え',
            'print_btn' => '印刷／PDFに保存', 'pdf_btn' => 'PDFをダウンロード',
            'lesson_link' => 'ポイントの説明とオンライン練習',
            'p_warmup' => 'ウォームアップ', 'p_prac1' => '練習1', 'p_prac2' => '練習2',
            'p_key' => '答え', 'name' => 'なまえ', 'date' => '日づけ', 'score' => '点数',
            'circle' => '正しい答えの番号を○でかこみましょう。', 'total_q' => '全%d問',
            'for_check' => '答え合わせ用',
            'license' => '家庭や教室で、無料で印刷・コピーして使えます。',
            'worksheets' => 'プリント', 'grade_ws' => '%s %sプリント',
            'notfound' => 'ページが見つかりません', 'back_home' => 'プリントのトップへ',
            'skills_count' => '%d単元', 'free' => '無料・登録なし',
            'by_grade' => '学年別', 'pin_save' => 'Pinterestに保存',
            'grade_title_sfx' => '｜無料の印刷プリント＋オンライン練習',
            'grade_desc' => '%1$s%2$sの無料プリント。%3$sにそった単元：%4$s。単元ごとに100問と答えつきの印刷プリントがあります。',
            'list_sep' => '、', 'paren' => '（%s）', 'topics_all' => '%sのテーマ', 'pages4' => '4ページ',
            'subj_title' => '%1$sプリント｜%2$s 無料（%3$s）', 'subj_h1' => '%sプリント', 'browse_topic' => 'テーマから探す',
            'country_title' => '%1$s 無料プリント（%2$s）', 'country_h1' => '%sプリント',
            'topic_ws' => '%1$sプリント：%2$s', 'topic_h1' => '%sプリント',
            'pin_unit' => '無料の%1$s%2$s「%3$s」プリント：ポイントの説明、100問、答えつき。',
            'date_fmt' => 'Y年n月j日',
            'pr_title' => '%1$s「%2$s」プリント（答えつき・%3$s印刷）',
            'pr_desc' => '無料で印刷できる%1$s「%2$s」のプリント%3$s：3ページで%4$d問、最後のページが答えです。そのまま印刷するか、PDFに保存できます。',
            'pr_h' => '%1$sプリント（%2$s）', 'pr_pin' => '無料で印刷できる%1$s「%2$s」プリント（答えつき）',
            'pv_brand' => '%s プリント', 'pv_cta_unit' => '無料・ポイント＋100問＋答え',
            'pv_cta_grade' => '無料・印刷プリント %d単元', 'pv_cta_topic' => '無料・%d単元（答えつき）',
            'pv_skills' => '%d単元', 'pv_100each' => '単元ごとに100問', 'pv_keys' => '答えつき',
            'pv_lesson' => 'ポイント', 'pv_lessons' => 'ポイント', 'pv_100' => '100問', 'pv_print' => '%s印刷',
            'pv_key' => '答えつき', 'pv_practice' => '練習・%s',
            'pv_name1' => 'なまえ ______________   日づけ ________', 'pv_name2' => 'なまえ ____________________    日づけ __________',
            'pv_foot' => '無料・apu2.com/worksheets',
            'gs' => '%1$sの%2$s', 'lc' => 'keep', 'range' => '%1$s〜%2$s',
        ),
        'ko' => array(
            'home' => '학습지', 'grades' => '학년', 'units' => '단원',
            'questions' => '문제', 'points' => '핵심 정리', 'quiz100' => '100문제 연습',
            'quiz_lead' => '5회, 회마다 20문제. 답을 고르면 바로 정답과 풀이를 볼 수 있어요.',
            'learn_quiz' => '개념 + 100문제', 'print' => '인쇄', 'pdf' => 'PDF',
            'your_score' => '내 점수', 'clear_grade' => '이 학년의 점수 지우기',
            'hook_title' => '100문제 연습', 'hook_sub' => '10문제 × 10회 · 바로 채점',
            'hook_go' => '연습 시작', 'faq' => '자주 묻는 질문',
            'related' => '이어서 공부하기', 'prev' => '이전', 'next_u' => '다음',
            'all_units' => '전체 단원:', 'printable_of' => '인쇄용 학습지(정답 포함)',
            'standard' => '교육과정', 'updated' => '업데이트', 'by' => '만든 곳',
            'pick_grade' => '학년 선택', 'pick_subject' => '과목 선택',
            'print_sheets' => '인쇄용 학습지',
            'print_note' => '4쪽: 준비 문제, 연습 1, 연습 2, 정답',
            'print_btn' => '인쇄 / PDF로 저장', 'pdf_btn' => 'PDF 내려받기',
            'lesson_link' => '개념 정리와 온라인 연습',
            'p_warmup' => '준비 문제', 'p_prac1' => '연습 1', 'p_prac2' => '연습 2',
            'p_key' => '정답', 'name' => '이름', 'date' => '날짜', 'score' => '점수',
            'circle' => '알맞은 답의 번호에 ○표 하세요.', 'total_q' => '%d문제',
            'for_check' => '채점용',
            'license' => '가정과 교실에서 무료로 인쇄하고 복사할 수 있습니다.',
            'worksheets' => '학습지', 'grade_ws' => '%s %s 학습지',
            'notfound' => '페이지를 찾을 수 없습니다', 'back_home' => '전체 학습지로 돌아가기',
            'skills_count' => '%d개 단원', 'free' => '무료 · 회원 가입 없음',
            'by_grade' => '학년별', 'pin_save' => 'Pinterest에 저장',
            'grade_title_sfx' => ' | 무료 인쇄 학습지 + 온라인 연습',
            'grade_desc' => '%1$s %2$s 무료 학습지. %3$s에 맞춘 단원: %4$s. 단원마다 100문제와 인쇄용 정답이 있습니다.',
            'list_sep' => ', ', 'paren' => ' (%s)', 'topics_all' => '모든 %s의 주제', 'pages4' => '4쪽',
            'subj_title' => '%1$s 학습지 | %2$s 무료 (%3$s)', 'subj_h1' => '%s 학습지', 'browse_topic' => '주제별로 찾기',
            'country_title' => '%1$s 무료 학습지 (%2$s)', 'country_h1' => '%s 학습지',
            'topic_ws' => '%1$s 학습지: %2$s', 'topic_h1' => '%s 학습지',
            'pin_unit' => '무료 %1$s %2$s 「%3$s」 학습지: 개념 정리, 100문제, 인쇄용 정답.',
            'date_fmt' => 'Y년 n월 j일',
            'pr_title' => '%1$s 「%2$s」 학습지 (정답 포함 · %3$s 인쇄)',
            'pr_desc' => '무료로 인쇄하는 %1$s 「%2$s」 학습지%3$s: 3쪽 %4$d문제와 정답 1쪽. 바로 인쇄하거나 PDF로 저장할 수 있습니다.',
            'pr_h' => '%1$s 학습지 (%2$s)', 'pr_pin' => '무료 인쇄 %1$s 「%2$s」 학습지 (정답 포함)',
            'pv_brand' => '%s 학습지', 'pv_cta_unit' => '무료 · 개념 정리 + 100문제 + 정답',
            'pv_cta_grade' => '무료 · 인쇄용 학습지 %d개', 'pv_cta_topic' => '무료 · %d개 단원 (정답 포함)',
            'pv_skills' => '%d개 단원', 'pv_100each' => '단원마다 100문제', 'pv_keys' => '정답 포함',
            'pv_lesson' => '개념 정리', 'pv_lessons' => '개념 정리', 'pv_100' => '100문제', 'pv_print' => '%s 인쇄',
            'pv_key' => '정답 포함', 'pv_practice' => '연습 · %s',
            'pv_name1' => '이름 ______________   날짜 ________', 'pv_name2' => '이름 ____________________    날짜 __________',
            'pv_foot' => '무료 · apu2.com/worksheets',
            'lc' => 'keep', 'range' => '%1$s ~ %2$s',
        ),
    );
    if (!isset($T['en']['mix_title'])) {               // words of the 10-question round (inc/mix_text.php)
        foreach (mix_texts_php() as $l => $a) if (isset($T[$l])) $T[$l] = array_merge($T[$l], $a);
        foreach (review_texts_php() as $l => $a) if (isset($T[$l])) $T[$l] = array_merge($T[$l], $a);   // inc/review_text.php
    }
    // British English (UK pages): same as 'en' except these words
    if (!isset($T['en-GB'])) {
        $T['en-GB'] = array_merge($T['en'], array(
            'grades' => 'Years', 'pick_grade' => 'Choose a year', 'clear_grade' => 'Clear scores for this year',
            'hook_go' => 'Start practising', 'by_grade' => 'by Year',
        ));
    }
    if (!isset($T['en-AU'])) $T['en-AU'] = $T['en-GB'];   // Australian English: same words as British
    if (!isset($T['en-SG'])) $T['en-SG'] = array_merge($T['en-GB'], array(   // Singapore: British spelling, Primary 1-6 levels
        'grades' => 'Levels', 'pick_grade' => 'Choose a level', 'clear_grade' => 'Clear scores for this level', 'by_grade' => 'by Level',
    ));
    if (!isset($T['es-AR'])) $T['es-AR'] = array_merge($T['es'], array(   // Argentina: voseo, grados y años, NAP
        'grades' => 'Grados y años', 'pick_grade' => 'Elegí un grado o un año', 'pick_subject' => 'Elegí una materia', 'clear_grade' => 'Borrar los puntajes de este grado', 'by_grade' => 'por grado y año',
        'your_score' => 'Tu puntaje', 'standard' => 'NAP', 'p_key' => 'Respuestas', 'pv_key' => 'Respuestas', 'pv_keys' => 'respuestas',
        'circle' => 'Encerrá en un círculo el número de la respuesta correcta.', 'printable_of' => 'Ficha para imprimir con respuestas',
        'grade_desc' => 'Fichas de %2$s gratis para %1$s, según los %3$s: %4$s. 100 ejercicios por tema y respuestas para imprimir.',
        'pin_unit' => 'Ficha gratis de %2$s de %1$s, %3$s: lección breve, 100 ejercicios y respuestas.',
        'pr_title' => 'Ficha de %2$s, %1$s: ejercicios con respuestas (para imprimir, %3$s)',
        'pr_pin' => 'Ficha gratis para imprimir: %2$s, %1$s, con respuestas.',
        'pv_cta_unit' => 'GRATIS · lección + 100 ejercicios + respuestas', 'pv_cta_topic' => 'GRATIS · %d temas con respuestas',
        'pr_desc' => 'Ficha gratis para imprimir: %2$s, %1$s%3$s. %4$d ejercicios en 3 páginas y una página de respuestas. Imprimila directamente o guardala en PDF.',
    ));
    if (!isset($T['es-MX'])) $T['es-MX'] = array_merge($T['es'], array(   // México: grados, respuestas, programa de la SEP
        'grades' => 'Grados', 'pick_grade' => 'Elige un grado', 'clear_grade' => 'Borrar las puntuaciones de este grado', 'by_grade' => 'por grado',
        'standard' => 'Programa SEP', 'p_key' => 'Respuestas', 'pv_key' => 'Respuestas', 'pv_keys' => 'respuestas',
        'circle' => 'Encierra en un círculo el número de la respuesta correcta.', 'printable_of' => 'Ficha para imprimir con respuestas',
        'license' => 'Gratis para imprimir y fotocopiar en casa y en el salón de clases.',
        'grade_desc' => 'Fichas de %2$s gratis para %1$s, según la %3$s: %4$s. 100 ejercicios por tema y respuestas para imprimir.',
        'pin_unit' => 'Ficha gratis de %2$s de %1$s, %3$s: lección breve, 100 ejercicios y respuestas.',
        'pr_title' => 'Ficha de %2$s, %1$s: ejercicios con respuestas (para imprimir, %3$s)',
        'pr_pin' => 'Ficha gratis para imprimir: %2$s, %1$s, con respuestas.',
        'pv_cta_unit' => 'GRATIS · lección + 100 ejercicios + respuestas', 'pv_cta_topic' => 'GRATIS · %d temas con respuestas',
        'pr_desc' => 'Ficha gratis para imprimir: %2$s, %1$s%3$s. %4$d ejercicios en 3 páginas y una página de respuestas. Imprímela directamente o guárdala en PDF.',
        'date_fmt' => 'd/m/Y',
    ));
    if (!isset($T['en-CA'])) $T['en-CA'] = array_merge($T['en'], array('hook_go' => 'Start practising'));   // Canada: grades like the US, British -ise verbs
    if ($T['en-CA']['mix_go'] === $T['en']['mix_go']) foreach (mix_texts_php_extra() as $l => $a) if (isset($T[$l])) $T[$l] = array_merge($T[$l], $a);
    if ($T['es-AR']['pr_quiz'] === $T['es']['pr_quiz']) foreach (review_texts_php_extra() as $l => $a) if (isset($T[$l])) $T[$l] = array_merge($T[$l], $a);
    if (empty($T['en']['_qb'])) {   // the name of the site's pages: quizzes and worksheets in every language
        foreach ($T as $l => $a) foreach (array('home', 'worksheets', 'grade_ws', 'subj_title', 'subj_h1', 'country_title', 'country_h1',
                                                  'topic_ws', 'topic_h1', 'pv_brand', 'back_home') as $k)
            if (isset($a[$k])) $T[$l][$k] = quiz_brand($a[$k], $l);
        $T['en']['_qb'] = 1;
    }
    static $lang = 'en';
    if (is_array($key)) { $lang = isset($T[$key[0]]) ? $key[0] : 'en'; $GLOBALS['ZH_CN'] = ($lang === 'zh-CN'); $GLOBALS['UI_LANG'] = $lang; return null; } // set language
    if ($key === null) return $T[$lang];
    return isset($T[$lang][$key]) ? $T[$lang][$key] : $key;
}

/* Korean particle after a word: ko_josa('분수', '은', '는') -> '분수는' (batchim decides) */
function ko_josa($w, $with, $without) {
    $c = mb_substr(preg_replace('/[^\x{AC00}-\x{D7A3}0-9A-Za-z]+$/u', '', $w), -1);
    if ($c === '') return $w . $without;
    $o = mb_ord($c);
    if ($o >= 0xAC00 && $o <= 0xD7A3) $has = (($o - 0xAC00) % 28) !== 0;
    else $has = strpos('013678LMNlmn', $c) !== false;   // 영, 일, 삼, 육, 칠, 팔 / -l, -m, -n
    return $w . ($has ? $with : $without);
}

/* zh-CN pages reuse the Traditional Chinese text of the topic pages: convert it (words first, then characters) */
function zt($s) {
    static $m = array('線上練習' => '在线练习', '「' => '“', '」' => '”', '學習單' => '练习题', '列印' => '打印', '解答' => '答案', '依照' => '依据', '依主題找' => '按主题找', '註冊' => '注册', '個' => '个', '冊' => '册', '單' => '单', '嗎' => '吗', '學' => '学', '對' => '对', '幾' => '几', '後' => '后', '從' => '从', '擇' => '择', '簡' => '简', '級' => '级', '組' => '组', '線' => '线', '練' => '练', '習' => '习', '裡' => '里', '註' => '注', '說' => '说', '讀' => '读', '費' => '费', '這' => '这', '選' => '选', '錄' => '录', '錯' => '错', '開' => '开', '頁' => '页', '題' => '题', '麼' => '么');
    return $GLOBALS['ZH_CN'] ? strtr($s, $m) : $s;
}

/* "Grade 3 Math" / "Mathe Klasse 3": grade and subject in the order of the page language */
function gs($grade, $subject) {
    // a high school science course is already a subject name ("Biology", not "Biology Science")
    if ($subject === 'Science' && in_array($grade, array('Biology', 'Chemistry', 'Physics', 'Earth and Space Science'), true)) return $grade;
    if ($subject === 'Computer Science' && strpos($grade, 'Computer Science') !== false) return $grade;
    if ($subject === 'English Language Arts and Reading' && strpos($grade, 'English ') === 0) return $grade;   // Texas English I–IV
    if ($subject === 'Cultura Digital' && strpos($grade, 'Cultura Digital') === 0) return $grade;
    if ($subject === 'Ciencias' && in_array($grade, array('La materia y sus interacciones', 'Conservación de la energía', 'Ecosistemas', 'Reacciones químicas', 'La energía en la vida diaria', 'Organismos, herencia y evolución'), true)) return $grade;
    if ($subject === '과학' && in_array($grade, array('통합과학1', '통합과학2', '물리학', '화학', '생명과학', '지구과학'), true)) return $grade;
    if ($subject === '정보' && in_array($grade, array('인공지능 기초', '데이터 과학'), true)) return $grade;
    if ($subject === 'NO' && strpos($grade, ' nivå ') !== false) return $grade;
    if ($subject === '11+') return '11+ ' . $grade;                     // 11+ Verbal Reasoning
    if ($subject === 'KS2 SATs') return 'KS2 SATs ' . $grade;           // KS2 SATs Arithmetic
    if ($subject === 'SAT') return 'SAT ' . $grade;                     // SAT Math
    if (in_array($subject, array('MAP Growth', 'i-Ready', 'PSAT/NMSQT', 'ISEE', 'SSAT', 'HSPT', 'ACT', 'GCSE', 'A level', 'HSC', 'VCE', 'QCE', 'WACE', 'EQAO', 'FSA', 'PAT', 'STAAR', 'Regents', 'FAST', 'Florida EOC', 'CAASPP', 'PSSA', 'Keystone Exams', 'Georgia Milestones', 'NC EOG / EOC', 'Ohio State Tests', 'Virginia SOL', 'M-STEP', 'NJSLA', 'IAR / ISA', 'MCAS', 'TCAP', 'ILEARN', 'AASA / AzSCI', 'CMAS', 'SBA / WCAS', 'MCAP', 'Missouri MAP', 'Wisconsin Forward', 'MCA', 'SC READY', 'ACAP', 'LEAP 2025', 'KSA', 'OSTP', 'OSAS', 'RISE', 'ISASP', 'KAP', 'Nevada SBAC', 'ATLAS', 'MAAP', 'Connecticut SBAC', 'NSCAS', 'NM-MSSA', 'ISAT', 'DeSSA', 'Hawaii HSA', 'WVGSA', 'NH SAS', 'MEA', 'VTCAP', 'RICAS', 'Montana MAST', 'NDSA', 'SD-SAA', 'WY-TOPP', 'AK STAR', 'DC CAPE', 'PSLE', 'O-Level', 'NAPLAN', 'JEE Main', 'NEET', 'CBSE Class 10', 'CBSE Class 12', 'WAEC', 'JAMB'), true)) return $subject . ' ' . $grade;   // GCSE Mathematics, JEE Main Physics
    if ($subject === 'AP') return 'AP ' . $grade;                       // AP Biology
    if ($subject === 'GED') return 'GED ' . $grade;                     // GED Social Studies
    if ($subject === 'ASVAB') return 'ASVAB ' . $grade;                 // ASVAB Word Knowledge
    if ($subject === 'Citizenship Test') return $grade;
    if ($subject === 'Graduation Assessments') return 'BC ' . $grade;
    if ($subject === 'Diploma Exams') return $grade . ' Diploma Exam';   // Mathematics 30-1 Diploma Exam   // BC Graduation Numeracy Assessment
    if ($subject === 'CompTIA') return 'CompTIA ' . $grade;
    if ($subject === 'DMV Permit Test') return 'DMV Permit Test: ' . $grade;
    if ($subject === 'Driving Theory Test') return 'Driving Theory Test: ' . $grade;
    if ($subject === 'Life in the UK Test') return 'Life in the UK Test: ' . $grade;
    if ($subject === 'Canadian Citizenship Test' || $subject === 'Australian Citizenship Test') return $subject . ': ' . $grade;
    if ($subject === 'Einbürgerungstest') return 'Einbürgerungstest: ' . $grade;
    if ($subject === 'DTZ (Deutsch-Test für Zuwanderer)') return 'DTZ ' . $grade;
    if ($subject === 'DTZ German Test (Deutsch-Test für Zuwanderer)') return 'DTZ German Test: ' . $grade;
    if ($subject === 'Goethe-Zertifikat B1 (German)') return 'Goethe-Zertifikat B1: ' . $grade;
    if ($subject === 'Goethe-Zertifikat B1') return 'Goethe-Zertifikat B1 ' . $grade;
    if ($subject === 'Examen civique') return 'Examen civique : ' . $grade;
    if ($subject === 'Prueba CCSE') return 'Prueba CCSE: ' . $grade;
    if ($subject === 'KNM (inburgering)') return 'KNM-examen: ' . $grade;
    if ($subject === 'Staatsbürgerschaftstest') return 'Staatsbürgerschaftstest: ' . $grade;
    if ($subject === 'Führerschein') return 'Führerschein: ' . $grade;
    if ($subject === 'Theorieprüfung') return 'Theorieprüfung: ' . $grade;
    if ($subject === 'Theorie-examen rijbewijs B') return 'Theorie-examen rijbewijs B: ' . $grade;
    if ($subject === 'Examen théorique permis B') return 'Examen théorique permis B : ' . $grade;
    if ($subject === 'Führerscheintest') return 'Führerscheintest: ' . $grade;
    if ($subject === 'Code de la route') return 'Code de la route : ' . $grade;
    if ($subject === 'Quiz patente') return 'Quiz patente B: ' . $grade;
    if ($subject === 'Test DGT') return 'Test DGT permiso B: ' . $grade;
    if ($subject === 'Simulado Detran') return 'Simulado Detran: ' . $grade;
    if ($subject === 'Prawo jazdy') return 'Prawo jazdy: ' . $grade;
    if ($subject === '운전면허 학과시험') return '운전면허 학과시험: ' . $grade;
    if ($subject === '汽車駕照筆試') return '汽車駕照筆試：' . $grade;
    if ($subject === '科目一') return '科目一：' . $grade;
    if ($subject === 'ข้อสอบใบขับขี่') return 'ข้อสอบใบขับขี่: ' . $grade;
    if ($subject === 'Examen de manejo') return 'Examen de manejo: ' . $grade;
    if ($subject === 'Thi lý thuyết lái xe') return 'Thi lý thuyết lái xe: ' . $grade;
    if ($subject === 'Ehliyet Sınavı') return 'Ehliyet Sınavı: ' . $grade;
    if ($subject === 'Ujian Teori SIM') return 'Ujian Teori SIM: ' . $grade;
    if ($subject === 'Körkortsteori') return 'Körkortsteori: ' . $grade;
    if ($subject === 'Theorie-examen auto') return 'Theorie-examen auto: ' . $grade;
    if ($subject === 'G1 Knowledge Test' || $subject === 'ICBC Knowledge Test') return $subject . ': ' . $grade;   // UK   // DMV Permit Test: Road Signs
    if (in_array($subject, array('Spanish', 'French', 'German'), true) && strpos($grade, $subject) === 0) return $grade;   // Spanish 1                 // Civics Test
    if ($subject === 'Social Studies' && strpos($grade, 'Grade ') !== 0) return $grade;   // U.S. History, Economics
    if ($subject === '수능') return '수능 ' . $grade;                     // 수능 수학
    if ($subject === 'LGS' || $subject === 'YKS') return $subject . ' ' . $grade;   // LGS Matematik, YKS Fizik
    if ($subject === 'Abitur') return 'Abitur ' . $grade;              // Abitur Mathematik
    if ($subject === 'Brevet' || $subject === 'Bac') return $subject . ' : ' . $grade;
    if ($subject === 'PAU') return 'PAU ' . $grade;                     // PAU Matemáticas II
    if ($subject === 'EXANI-II') return 'EXANI-II ' . $grade;           // EXANI-II Pensamiento matemático
    if ($subject === 'Eindexamen') return 'Eindexamen ' . $grade;       // Eindexamen biologie
    if ($subject === 'Egzamin ósmoklasisty' || $subject === 'Matura') return $subject . ': ' . mb_strtolower($grade);   // Matura: biologia
    if ($subject === 'INVALSI' || $subject === 'Maturità') return $subject . ' ' . $grade;   // INVALSI Matematica, Maturità Fisica   // Brevet : mathématiques, Bac : physique-chimie
    if ($subject === 'UTBK-SNBT' || $subject === 'TKA') return $subject . ' ' . $grade;   // UTBK-SNBT Penalaran Matematika, TKA Fisika
    if (($subject === '算数・数学' || $subject === '理科' || $subject === '社会' || $subject === '保健' || $subject === '国語' || $subject === '家庭') && strpos($grade, '年生') === false) return $grade;   // 高校の科目名（数学I・物理基礎）、中学地理
    if ($subject === '算数・数学') $subject = strpos($grade, '小学') === 0 ? '算数' : '数学';
    $f = T('gs');
    if ($f === '%2$s, %1$s') return $subject . ', ' . mb_strtolower($grade);   // Polish: "Matematyka, klasa 4"
    return sprintf($f === 'gs' ? '%1$s %2$s' : $f, $grade, $subject);
}
/* French: « de » before a vowel → « d’ » (Fiches d’Anglais) */
/* 学年ページの見出し（日本は「小学3年生の算数プリント」「中学地理プリント」） */
function gws($grade, $subject) {
    if (isset($GLOBALS['UI_LANG']) && $GLOBALS['UI_LANG'] === 'ja') return gs($grade, $subject) . 'プリント';
    if (isset($GLOBALS['UI_LANG']) && strpos($GLOBALS['UI_LANG'], 'en') === 0 && ($g = gs($grade, $subject)) !== $grade . ' ' . $subject) return $g . ' Quizzes & Worksheets';   // SAT Math, GCSE Mathematics, Biology
    return fr_elide(sprintf(T('grade_ws'), $grade, $subject));
}
function fr_elide($s) { return (isset($GLOBALS['UI_LANG']) && $GLOBALS['UI_LANG'] === 'fr') ? preg_replace('/\b([Dd])e ([AEIOUYÉÈaeiouyéè])/u', '$1’$2', $s) : $s; }
/* lower case inside an English sentence ("grade 3 math worksheets"); German nouns keep their capital */
function lc($s) { $m = T('lc'); return $m === 'keep' ? $s : ($m === 'mb' ? mb_strtolower($s) : strtolower($s)); }

/* text used by ws.js (quiz, scores, effects) */
function js_text($lang) {
    $J = array(
        'en' => array(
            'ok' => 'Correct!', 'ng' => 'Not quite', 'ans' => 'Answer:', 'next' => 'Next',
            'result' => 'See results', 'done' => 'Done', 'practice' => 'Practice',
            'score' => '<b>{o}</b> of {n} correct', 'best' => 'Your best: {o} / {t}',
            'm100' => 'All correct! You are ready for the next set.',
            'm80' => 'Almost there. Redo just the ones you missed.',
            'mlow' => 'Read the examples above, then try this set again.',
            'redoMiss' => 'Redo the {n} you missed', 'redoAll' => 'Start over',
            'soloTop' => 'Top <b>{p}%</b> of {n} students who finished this set', 'soloFew' => '{n} students have finished this set so far.', 'soloOne' => 'You are the first to finish this set!',
            'soloRR' => '{a}: rank <b>{k}</b> of {n}', 'soloRRUp' => '<b>{d}</b> points behind {b} (rank {k2}). Help {a} move up!', 'soloRRTop' => '{a} is ranked 1st right now. Help keep it on top!', 'soloC' => '{c}: top <b>{p}%</b> of {n} students', 'soloR' => '{c}: <b>#{r}</b> of {n} students', 'soloW' => 'World: top {p}% of {n}', 'soloWR' => 'World: #{r} of {n}', 'soloFast' => 'You answered too fast, so this set does not count for the ranking. Take your time on each question.', 'rankBtn' => 'Ranking', 'soloE' => '{c}: about top <b>{p}%</b> (estimate)', 'soloWE' => 'World: about top {p}% (estimate)', 'soloPick' => 'Choose', 'soloRgN' => 'Choose your area to see where you stand there.',
            'loadErr' => 'Could not load the questions.', 'notYet' => 'Not yet',
            'total' => '<b>{o}</b> / {t} correct', 'mastered' => '({c} / {u} skills mastered)',
            'confirm' => 'Clear all saved scores for this grade?',
            'hook0' => 'Not started yet. Begin with set 1 (10 questions).',
            'hookAll' => 'All sets mastered! Come back anytime to review.',
            'hookSome' => 'Mastered {d} of {n} sets. {r} more to go!',
            'okWords' => array('Correct!', 'Nice!', 'Great job!', 'You got it!', 'Well done!'),
            'ngWords' => array('Almost!', 'Try the next one!', 'Keep going!'),
            'streak' => array('3' => '3 in a row!', '5' => '5 in a row!', '10' => '10 in a row!',
                              '15' => '15 in a row!', '20' => 'Perfect set!'),
            'perfect' => 'Perfect score!', 'good' => 'Great work!',
            // ranks
            'tier' => array('above' => 'Above Average', 'sight' => 'Top in Sight', 'class' => 'Top of the Class',
                            'grade' => 'Top of the Grade', 'state' => 'Top in the State',
                            'nation' => 'Top in the Nation', 'world' => 'Top in the World'),
            'start' => 'Start', 'yourRank' => 'Your {name} rank', 'rankOf' => '{name} rank',
            'correct' => 'correct answers', 'todayPlus' => 'today +{n}',
            'more' => '<b>{n}</b> more correct answers to reach {t}',
            'toGo' => '{n} more to {t}', 'reachedBtn' => 'Reached! See your next goal',
            'allDone' => 'You reached every rank!', 'lap' => '{n} lap', 'laps' => '{n} laps',
            'ranks' => 'Ranks', 'moreAfter' => 'More ranks after {t}', 'unlocksAfter' => 'unlocks after {t}', 'reached' => 'Reached', 'toGoShort' => '{n} to go', 'you' => 'You',
            'how' => '1 lap = every {name} question answered correctly once ({n} answers). Each skill counts up to the lap you are on, so keep every skill going.',
            'levelUp' => 'Level up!', 'keepGoing' => 'Keep going to {t}', 'yay' => 'Awesome',
            'achieved' => 'Goal reached!', 'ask' => 'Go for <b>{t}</b> next ({l})?',
            'goFor' => 'Go for it', 'later' => 'Later', 'notStarted' => 'Not started',
            // exam sections (11+): stages towards the exam
            'tierExam' => array('warm' => 'Warmed Up', 'build' => 'Building Skills', 'track' => 'On Track',
                                'strong' => 'Strong Candidate', 'mock' => 'Mock Test Ready', 'ready' => 'Exam Ready',
                                'top' => 'Top Scorer'),
            'ex_stage' => 'Stage {n} of {m}', 'ex_toReady' => 'Road to {t}', 'ex_yourRank' => 'Your {name} progress', 'ex_rankOf' => '{name}',
            'ex_ranks' => 'Road to the exam', 'ex_levelUp' => 'Stage cleared!',
            'ex_allDone' => 'Every stage cleared. You are ready for test day!',
            'ex_moreAfter' => 'More stages after {t}',
            'ex_how' => 'Each correct answer moves you along. Every question type counts up to its 1,000 questions ({n} in this section), so practise all the types to reach Exam Ready.',
        ),
    );
    $J['zh-TW'] = array(
            'ok' => '答對了！', 'ng' => '再想想', 'ans' => '答案：', 'next' => '下一題',
            'result' => '看結果', 'done' => '完成', 'practice' => '練習',
            'score' => '答對 <b>{o}</b> 題（共 {n} 題）', 'best' => '最高紀錄：{o} / {t}',
            'm100' => '全部答對！可以挑戰下一回了。',
            'm80' => '差一點點！把答錯的題目再做一次。',
            'mlow' => '先看看上面的例題，再挑戰一次這一回。',
            'redoMiss' => '只重做答錯的 {n} 題', 'redoAll' => '從頭再做一次',
            'soloTop' => '做完這一回的 {n} 人中，你在前 <b>{p}%</b>', 'soloFew' => '目前有 {n} 人做完這一回。', 'soloOne' => '你是第一個做完這一回的人！',
            'soloRR' => '{a}：{n} 個地區中第 <b>{k}</b> 名', 'soloRRUp' => '距離第 {k2} 名的{b}還差 <b>{d}</b> 分。一起幫{a}往上衝！', 'soloRRTop' => '{a}目前第 1 名。一起守住第一！', 'soloC' => '{c}：前 <b>{p}%</b>（{n} 人中）', 'soloR' => '{c}：第 <b>{r}</b> 名（{n} 人中）', 'soloW' => '全世界：前 {p}%（{n} 人中）', 'soloWR' => '全世界：第 {r} 名（{n} 人中）', 'soloFast' => '答得太快，這次不列入排名。每一題都慢慢想吧。', 'rankBtn' => '排行榜', 'soloE' => '{c}：約前 <b>{p}%</b>（參考值）', 'soloWE' => '全世界：約前 {p}%（參考值）', 'soloPick' => '請選擇', 'soloRgN' => '選擇你的地區，就能看到你在那裡的排名。',
            'loadErr' => '題目載入失敗。', 'notYet' => '還沒開始',
            'total' => '答對 <b>{o}</b> / {t} 題', 'mastered' => '（全對的單元 {c} / {u}）',
            'confirm' => '要清除這個年級的全部成績嗎？',
            'hook0' => '還沒開始。先從第1回（10題）開始吧。',
            'hookAll' => '每一回都答對！隨時回來複習。',
            'hookSome' => '已全對 {d} / {n} 回，再 {r} 回就完成了！',
            'okWords' => array('答對了！', '很棒！', '太厲害了！', '好樣的！', '做得好！'),
            'ngWords' => array('差一點！', '下一題加油！', '繼續努力！'),
            'streak' => array('3' => '連對3題！', '5' => '連對5題！', '10' => '連對10題！',
                              '15' => '連對15題！', '20' => '整回全對！'),
            'perfect' => '滿分！', 'good' => '做得很好！',
            'tier' => array('above' => '高於平均', 'sight' => '前段班在望', 'class' => '班上第一',
                            'grade' => '年級第一', 'state' => '縣市第一',
                            'nation' => '全國第一', 'world' => '世界第一'),
            'start' => '起點', 'yourRank' => '你的{name}等級', 'rankOf' => '{name}等級',
            'correct' => '題答對', 'todayPlus' => '今天 +{n}',
            'more' => '再答對 <b>{n}</b> 題就到「{t}」',
            'toGo' => '再 {n} 題到「{t}」', 'reachedBtn' => '達成了！看下一個目標',
            'allDone' => '所有等級都達成了！', 'lap' => '第{n}輪', 'laps' => '第{n}輪',
            'ranks' => '等級', 'moreAfter' => '「{t}」之後還有更多等級', 'unlocksAfter' => '「{t}」之後開放', 'reached' => '已達成', 'toGoShort' => '還差 {n} 題', 'you' => '你',
            'how' => '1輪 = {name}的每一題都答對一次（共 {n} 題）。每個單元最多算到你目前的輪數，所以每個單元都要練習喔。',
            'levelUp' => '升級了！', 'keepGoing' => '繼續朝「{t}」前進', 'yay' => '太棒了',
            'achieved' => '目標達成！', 'ask' => '下一個目標挑戰「<b>{t}</b>」嗎？（{l}）',
            'goFor' => '挑戰', 'later' => '之後再說', 'notStarted' => '還沒開始',
            'tierExam' => array('warm' => '暖身完成', 'build' => '基礎穩固', 'track' => '進度順利',
                                'strong' => '實力堅強', 'mock' => '可以模擬考', 'ready' => '準備好上考場',
                                'top' => '高分有望'),
            'ex_stage' => '第 {n} 階段（共 {m} 階段）', 'ex_toReady' => '邁向「{t}」', 'ex_yourRank' => '你的備考階段：{name}', 'ex_rankOf' => '{name}',
            'ex_ranks' => '通往考試之路', 'ex_levelUp' => '階段達成！',
            'ex_allDone' => '你已經完成所有階段，準備好迎接考試了！',
            'ex_moreAfter' => '「{t}」之後還有更多階段',
            'ex_how' => '每答對一題就往前一步。每種題型最多計 1000 題（這個項目共 {n} 題），請各種題型都平均練習，一路前進到「準備好上考場」。',
    );
    $J['zh-CN'] = array(
            'ok' => '答对了！', 'ng' => '再想想', 'ans' => '答案：', 'next' => '下一题',
            'result' => '看结果', 'done' => '完成', 'practice' => '练习',
            'score' => '答对 <b>{o}</b> 题（共 {n} 题）', 'best' => '最高纪录：{o} / {t}',
            'm100' => '全部答对！可以挑战下一组了。',
            'm80' => '差一点点！把答错的题目再做一次。',
            'mlow' => '先看看上面的例题，再挑战一次这一组。',
            'redoMiss' => '只重做答错的 {n} 题', 'redoAll' => '从头再做一次',
            'soloTop' => '做完这一组的 {n} 人中，你在前 <b>{p}%</b>', 'soloFew' => '目前有 {n} 人做完这一组。', 'soloOne' => '你是第一个做完这一组的人！',
            'soloRR' => '{a}：{n} 个地区中第 <b>{k}</b> 名', 'soloRRUp' => '距离第 {k2} 名的{b}还差 <b>{d}</b> 分。一起帮{a}往上冲！', 'soloRRTop' => '{a}目前第 1 名。一起守住第一！', 'soloC' => '{c}：前 <b>{p}%</b>（{n} 人中）', 'soloR' => '{c}：第 <b>{r}</b> 名（{n} 人中）', 'soloW' => '全世界：前 {p}%（{n} 人中）', 'soloWR' => '全世界：第 {r} 名（{n} 人中）', 'soloFast' => '答得太快，这次不计入排名。每一题都慢慢想吧。', 'rankBtn' => '排行榜', 'soloE' => '{c}：约前 <b>{p}%</b>（参考值）', 'soloWE' => '全世界：约前 {p}%（参考值）', 'soloPick' => '请选择', 'soloRgN' => '选择你的地区，就能看到你在那里的排名。',
            'loadErr' => '题目加载失败。', 'notYet' => '还没开始',
            'total' => '答对 <b>{o}</b> / {t} 题', 'mastered' => '（全对的单元 {c} / {u}）',
            'confirm' => '要清除这个年级的全部成绩吗？',
            'hook0' => '还没开始。先从第1组（10题）开始吧。',
            'hookAll' => '每一组都答对！随时回来复习。',
            'hookSome' => '已全对 {d} / {n} 组，再 {r} 组就完成了！',
            'okWords' => array('答对了！', '很棒！', '太厉害了！', '好样的！', '做得好！'),
            'ngWords' => array('差一点！', '下一题加油！', '继续努力！'),
            'streak' => array('3' => '连对3题！', '5' => '连对5题！', '10' => '连对10题！',
                              '15' => '连对15题！', '20' => '整组全对！'),
            'perfect' => '满分！', 'good' => '做得很好！',
            'tier' => array('above' => '高于平均', 'sight' => '前几名在望', 'class' => '班上第一',
                            'grade' => '年级第一', 'state' => '全市第一',
                            'nation' => '全国第一', 'world' => '世界第一'),
            'start' => '起点', 'yourRank' => '你的{name}等级', 'rankOf' => '{name}等级',
            'correct' => '题答对', 'todayPlus' => '今天 +{n}',
            'more' => '再答对 <b>{n}</b> 题就到“{t}”',
            'toGo' => '再 {n} 题到“{t}”', 'reachedBtn' => '达成了！看下一个目标',
            'allDone' => '所有等级都达成了！', 'lap' => '第{n}轮', 'laps' => '第{n}轮',
            'ranks' => '等级', 'moreAfter' => '“{t}”之后还有更多等级', 'unlocksAfter' => '“{t}”之后开放', 'reached' => '已达成', 'toGoShort' => '还差 {n} 题', 'you' => '你',
            'how' => '1轮 = {name}的每一题都答对一次（共 {n} 题）。每个单元最多算到你目前的轮数，所以每个单元都要练习哦。',
            'levelUp' => '升级了！', 'keepGoing' => '继续朝“{t}”前进', 'yay' => '太棒了',
            'achieved' => '目标达成！', 'ask' => '下一个目标挑战“<b>{t}</b>”吗？（{l}）',
            'goFor' => '挑战', 'later' => '之后再说', 'notStarted' => '还没开始',
            'tierExam' => array('warm' => '热身完成', 'build' => '基础扎实', 'track' => '进度顺利',
                                'strong' => '实力很强', 'mock' => '可以模拟考', 'ready' => '准备好上考场',
                                'top' => '高分有望'),
            'ex_stage' => '第 {n} 阶段（共 {m} 阶段）', 'ex_toReady' => '迈向「{t}」', 'ex_yourRank' => '你的备考阶段：{name}', 'ex_rankOf' => '{name}',
            'ex_ranks' => '通往考试之路', 'ex_levelUp' => '阶段达成！',
            'ex_allDone' => '你已经完成所有阶段，准备好迎接考试了！',
            'ex_moreAfter' => '「{t}」之后还有更多阶段',
            'ex_how' => '每答对一题就往前一步。每种题型最多计 1000 题（这个项目共 {n} 题），请各种题型都均衡练习，一路前进到「准备好上考场」。',
    );
    $J['de'] = array(
            'ok' => 'Richtig!', 'ng' => 'Noch nicht', 'ans' => 'Lösung:', 'next' => 'Weiter',
            'result' => 'Ergebnis ansehen', 'done' => 'Fertig', 'practice' => 'Üben',
            'score' => '<b>{o}</b> von {n} richtig', 'best' => 'Dein bestes Ergebnis: {o} / {t}',
            'm100' => 'Alles richtig! Du bist bereit für die nächste Runde.',
            'm80' => 'Fast geschafft. Rechne nur die falschen Aufgaben noch einmal.',
            'mlow' => 'Lies dir die Beispiele oben durch und versuche diese Runde noch einmal.',
            'redoMiss' => 'Die {n} falschen noch einmal', 'redoAll' => 'Von vorne beginnen',
            'soloTop' => 'Du gehörst zu den besten <b>{p} %</b> von {n}, die diese Runde gelöst haben.', 'soloFew' => 'Bisher haben {n} diese Runde gelöst.', 'soloOne' => 'Du hast diese Runde als Erstes gelöst!',
            'soloRR' => '{a}: Platz <b>{k}</b> von {n}', 'soloRRUp' => 'Noch <b>{d}</b> Punkte bis {b} (Platz {k2}). Hilf {a}, nach oben zu kommen!', 'soloRRTop' => '{a} ist gerade auf Platz 1. Hilf mit, dass es so bleibt!', 'soloC' => '{c}: unter den besten <b>{p} %</b> von {n}', 'soloR' => '{c}: <b>Platz {r}</b> von {n}', 'soloW' => 'Weltweit: unter den besten {p} % von {n}', 'soloWR' => 'Weltweit: Platz {r} von {n}', 'soloFast' => 'Zu schnell geantwortet – diese Runde zählt nicht für die Rangliste. Nimm dir für jede Aufgabe Zeit.', 'rankBtn' => 'Rangliste', 'soloE' => '{c}: etwa unter den besten <b>{p} %</b> (Richtwert)', 'soloWE' => 'Weltweit: etwa unter den besten {p} % (Richtwert)', 'soloPick' => 'Auswählen', 'soloRgN' => 'Wähle deine Region, dann siehst du deinen Platz dort.',
            'loadErr' => 'Die Aufgaben konnten nicht geladen werden.', 'notYet' => 'Noch nicht begonnen',
            'total' => '<b>{o}</b> / {t} richtig', 'mastered' => '({c} / {u} Themen geschafft)',
            'confirm' => 'Alle gespeicherten Ergebnisse dieser Klasse löschen?',
            'hook0' => 'Noch nicht begonnen. Fang mit Runde 1 an (10 Aufgaben).',
            'hookAll' => 'Alle Runden geschafft! Komm jederzeit zum Wiederholen zurück.',
            'hookSome' => '{d} von {n} Runden geschafft. Noch {r}!',
            'okWords' => array('Richtig!', 'Super!', 'Toll gemacht!', 'Genau!', 'Prima!'),
            'ngWords' => array('Fast!', 'Probier die nächste!', 'Weiter so!'),
            'streak' => array('3' => '3 richtig in Folge!', '5' => '5 richtig in Folge!', '10' => '10 richtig in Folge!',
                              '15' => '15 richtig in Folge!', '20' => 'Runde ohne Fehler!'),
            'perfect' => 'Alles richtig!', 'good' => 'Gut gemacht!',
            'tier' => array('above' => 'Über dem Durchschnitt', 'sight' => 'Spitze in Sicht', 'class' => 'Klassenbeste',
                            'grade' => 'Jahrgangsbeste', 'state' => 'Landesspitze',
                            'nation' => 'Bundesspitze', 'world' => 'Weltspitze'),
            'start' => 'Start', 'yourRank' => 'Dein Rang in {name}', 'rankOf' => 'Rang in {name}',
            'correct' => 'richtige Antworten', 'todayPlus' => 'heute +{n}',
            'more' => 'Noch <b>{n}</b> richtige Antworten bis {t}',
            'toGo' => 'Noch {n} bis {t}', 'reachedBtn' => 'Geschafft! Nächstes Ziel ansehen',
            'allDone' => 'Du hast alle Ränge erreicht!', 'lap' => '{n} Runde', 'laps' => '{n} Runden',
            'ranks' => 'Ränge', 'moreAfter' => 'Weitere Ränge nach {t}', 'unlocksAfter' => 'ab {t} freigeschaltet', 'reached' => 'Erreicht', 'toGoShort' => 'noch {n}', 'you' => 'Du',
            'how' => '1 Runde = jede Aufgabe in {name} einmal richtig gelöst ({n} Antworten). Jedes Thema zählt bis zur Runde, in der du gerade bist. Übe also alle Themen.',
            'levelUp' => 'Aufgestiegen!', 'keepGoing' => 'Weiter bis {t}', 'yay' => 'Klasse',
            'achieved' => 'Ziel erreicht!', 'ask' => 'Als Nächstes <b>{t}</b> schaffen ({l})?',
            'goFor' => 'Los geht\'s', 'later' => 'Später', 'notStarted' => 'Noch nicht begonnen',
            // Prüfungen (Abitur): Stufen bis zur Prüfung
            'tierExam' => array('warm' => 'Aufgewärmt', 'build' => 'Grundlagen sitzen', 'track' => 'Auf Kurs',
                                'strong' => 'Starke Vorbereitung', 'mock' => 'Bereit für die Probeprüfung', 'ready' => 'Bereit für die Prüfung',
                                'top' => 'Auf dem Weg zur 1,0'),
            'ex_stage' => 'Stufe {n} von {m}', 'ex_toReady' => 'Bis „{t}“', 'ex_yourRank' => 'Deine Vorbereitung: {name}', 'ex_rankOf' => '{name}',
            'ex_ranks' => 'Bis zur Prüfung', 'ex_levelUp' => 'Stufe geschafft!',
            'ex_allDone' => 'Alle Stufen geschafft. Du bist bereit für die Prüfung!',
            'ex_moreAfter' => 'Nach „{t}“ gibt es weitere Stufen',
            'ex_how' => 'Jede richtige Antwort bringt dich weiter. Jede Aufgabenart zählt bis zu 1000 Aufgaben (in diesem Fach insgesamt {n}). Übe alle Arten, um „Bereit für die Prüfung“ zu erreichen.',
            'sep' => '.',
    );
    $J['tr'] = array(
            'ok' => 'Doğru!', 'ng' => 'Henüz değil', 'ans' => 'Cevap:', 'next' => 'Sonraki',
            'result' => 'Sonucu gör', 'done' => 'Bitti', 'practice' => 'Alıştırma',
            'score' => '{n} sorudan <b>{o}</b> doğru', 'best' => 'En iyi puanın: {o} / {t}',
            'm100' => 'Hepsi doğru! Sonraki sete hazırsın.',
            'm80' => 'Çok az kaldı! Sadece yanlış yaptığın soruları tekrar çöz.',
            'mlow' => 'Yukarıdaki örnekleri tekrar oku, sonra bu seti bir daha dene.',
            'redoMiss' => 'Yanlış yaptığın {n} soruyu tekrar çöz', 'redoAll' => 'Baştan başla',
            'soloTop' => 'Bu seti bitiren {n} kişi arasında ilk <b>%{p}</b> içindesin.', 'soloFew' => 'Bu seti şimdiye kadar {n} kişi bitirdi.', 'soloOne' => 'Bu seti bitiren ilk kişi sensin!',
            'soloRR' => '{a}: {n} bölge arasında <b>{k}.</b> sırada', 'soloRRUp' => 'Bir üst sıradaki {b} ile arada <b>{d}</b> puan var. Sıralamayı birlikte yükseltin!', 'soloRRTop' => '{a} şu anda 1. sırada. Birinciliği koruyun!', 'soloC' => '{c}: ilk <b>%{p}</b> içindesin ({n} kişi)', 'soloR' => '{c}: <b>{r}.</b> sıradasın ({n} kişi)', 'soloW' => 'Dünya: ilk %{p} ({n} kişi)', 'soloWR' => 'Dünya: {r}. sıra ({n} kişi)', 'soloFast' => 'Çok hızlı cevapladın, bu tur sıralamaya sayılmadı. Her soruyu dikkatle düşün.', 'rankBtn' => 'Sıralama', 'soloE' => '{c}: yaklaşık ilk <b>%{p}</b> (tahmini)', 'soloWE' => 'Dünya: yaklaşık ilk %{p} (tahmini)', 'soloPick' => 'Seç', 'soloRgN' => 'Bölgeni seç, oradaki sıranı gör.',
            'loadErr' => 'Sorular yüklenemedi.', 'notYet' => 'Henüz başlamadın',
            'total' => '<b>{o}</b> / {t} doğru', 'mastered' => '({c} / {u} konu tamam)',
            'confirm' => 'Bu sınıf için kaydedilen tüm puanlar silinsin mi?',
            'hook0' => 'Henüz başlamadın. 1. setle (10 soru) başla.',
            'hookAll' => 'Bütün setler tamam! Tekrar için istediğin zaman gel.',
            'hookSome' => '{n} setten {d} tanesi tamam. {r} set kaldı!',
            'okWords' => array('Doğru!', 'Harika!', 'Aferin!', 'Çok iyi!', 'Süper!'),
            'ngWords' => array('Az kaldı!', 'Sıradaki soruyu dene!', 'Devam et!'),
            'streak' => array('3' => 'Üst üste 3 doğru!', '5' => 'Üst üste 5 doğru!', '10' => 'Üst üste 10 doğru!',
                              '15' => 'Üst üste 15 doğru!', '20' => 'Hatasız bir set!'),
            'perfect' => 'Tam puan!', 'good' => 'Aferin!',
            'tier' => array('above' => 'Ortalamanın Üstünde', 'sight' => 'Zirve Göründü', 'class' => 'Sınıfın En İyisi',
                            'grade' => 'Sınıf Düzeyinin En İyisi', 'state' => 'İlin En İyisi',
                            'nation' => 'Türkiye’nin En İyisi', 'world' => 'Dünyanın En İyisi'),
            'start' => 'Başla', 'yourRank' => '{name} sıralaman', 'rankOf' => '{name} sıralaması',
            'correct' => 'doğru cevap', 'todayPlus' => 'bugün +{n}',
            'more' => '{t} için <b>{n}</b> doğru cevap daha',
            'toGo' => '{t} için {n} kaldı', 'reachedBtn' => 'Ulaştın! Sonraki hedefi gör',
            'allDone' => 'Tüm sıralamalara ulaştın!', 'lap' => '{n} tur', 'laps' => '{n} tur',
            'ranks' => 'Sıralamalar', 'moreAfter' => '{t} sonrasında başka sıralamalar da var', 'unlocksAfter' => '{t} sonrasında açılır', 'reached' => 'Ulaşıldı', 'toGoShort' => '{n} kaldı', 'you' => 'Sen',
            'how' => '1 tur = {name} sorularının her birini bir kez doğru cevaplamak ({n} cevap). Her konu, içinde bulunduğun tura kadar sayılır; bu yüzden tüm konuları çalış.',
            'levelUp' => 'Sıralama yükseldi!', 'keepGoing' => '{t} için devam et', 'yay' => 'Harika',
            'achieved' => 'Hedefe ulaştın!', 'ask' => '<b>{t}</b> hedefine ({l}) devam edelim mi?',
            'goFor' => 'Hadi', 'later' => 'Sonra', 'notStarted' => 'Başlanmadı',
            // Sınavlar (LGS, YKS): sınava giden basamaklar
            'tierExam' => array('warm' => 'Isındın', 'build' => 'Temel sağlam', 'track' => 'Doğru yoldasın',
                                'strong' => 'Güçlü aday', 'mock' => 'Deneme sınavına hazır', 'ready' => 'Sınava hazır',
                                'top' => 'Tam puan adayı'),
            'ex_stage' => '{m} basamaktan {n}. basamak', 'ex_toReady' => '‘{t}’ basamağına kadar', 'ex_yourRank' => 'Hazırlık basamağın: {name}', 'ex_rankOf' => '{name}',
            'ex_ranks' => 'Sınava kadar', 'ex_levelUp' => 'Basamak tamam!',
            'ex_allDone' => 'Bütün basamakları tamamladın. Sınav gününe hazırsın!',
            'ex_moreAfter' => '‘{t}’ basamağından sonra da basamaklar var',
            'ex_how' => 'Her doğru cevap seni bir adım ileri taşır. Her soru türünden en çok 1000 soru sayılır (bu alanda toplam {n} soru). Bütün türleri dengeli çözerek ‘Sınava hazır’ basamağına ulaş.',
            'sep' => '.',
    );
    $J['vi'] = array(
            'ok' => 'Đúng rồi!', 'ng' => 'Chưa đúng', 'ans' => 'Đáp án:', 'next' => 'Câu tiếp',
            'result' => 'Xem kết quả', 'done' => 'Xong', 'practice' => 'Luyện tập',
            'score' => 'Đúng <b>{o}</b> / {n} câu', 'best' => 'Điểm cao nhất: {o} / {t}',
            'm100' => 'Đúng hết! Em đã sẵn sàng cho lượt tiếp theo.',
            'm80' => 'Gần được rồi! Hãy làm lại những câu sai.',
            'mlow' => 'Hãy đọc lại các ví dụ ở trên rồi làm lại lượt này.',
            'redoMiss' => 'Làm lại {n} câu sai', 'redoAll' => 'Làm lại từ đầu',
            'soloTop' => 'Em nằm trong nhóm <b>{p}%</b> cao nhất trong {n} bạn đã làm lượt này.', 'soloFew' => 'Đã có {n} bạn làm lượt này.', 'soloOne' => 'Em là người đầu tiên làm lượt này!',
            'soloRR' => '{a}: hạng <b>{k}</b> / {n}', 'soloRRUp' => 'Còn <b>{d}</b> điểm nữa là vượt {b} (hạng {k2}). Hãy giúp {a} lên hạng!', 'soloRRTop' => '{a} đang đứng đầu. Hãy giúp giữ vị trí số 1!', 'soloC' => '{c}: trong nhóm <b>{p}%</b> cao nhất / {n}', 'soloR' => '{c}: <b>hạng {r}</b> / {n}', 'soloW' => 'Thế giới: trong nhóm {p}% cao nhất / {n}', 'soloWR' => 'Thế giới: hạng {r} / {n}', 'soloFast' => 'Em trả lời quá nhanh nên lượt này không được tính vào bảng xếp hạng. Hãy đọc kỹ từng câu nhé.', 'rankBtn' => 'Xếp hạng', 'soloE' => '{c}: khoảng nhóm <b>{p}%</b> cao nhất (ước tính)', 'soloWE' => 'Thế giới: khoảng nhóm {p}% cao nhất (ước tính)', 'soloPick' => 'Chọn', 'soloRgN' => 'Chọn tỉnh, thành phố của em để xem thứ hạng.',
            'loadErr' => 'Không tải được câu hỏi.', 'notYet' => 'Chưa làm',
            'total' => 'Đúng <b>{o}</b> / {t}', 'mastered' => '({c} / {u} bài hoàn thành)',
            'confirm' => 'Xóa tất cả điểm đã lưu của lớp này?',
            'hook0' => 'Em chưa làm. Hãy bắt đầu với lượt 1 (10 câu).',
            'hookAll' => 'Em đã xong tất cả các lượt! Hãy quay lại ôn tập khi muốn.',
            'hookSome' => 'Đã xong {d} / {n} lượt. Còn {r} lượt nữa!',
            'okWords' => array('Đúng rồi!', 'Giỏi quá!', 'Tuyệt!', 'Rất tốt!', 'Xuất sắc!'),
            'ngWords' => array('Gần đúng rồi!', 'Thử câu tiếp nhé!', 'Cố lên!'),
            'streak' => array('3' => 'Đúng 3 câu liên tiếp!', '5' => 'Đúng 5 câu liên tiếp!', '10' => 'Đúng 10 câu liên tiếp!',
                              '15' => 'Đúng 15 câu liên tiếp!', '20' => 'Cả lượt không sai câu nào!'),
            'perfect' => 'Đúng hết!', 'good' => 'Làm tốt lắm!',
            'tier' => array('above' => 'Trên trung bình', 'sight' => 'Sắp đến đỉnh', 'class' => 'Giỏi nhất lớp',
                            'grade' => 'Giỏi nhất khối', 'state' => 'Giỏi nhất tỉnh',
                            'nation' => 'Giỏi nhất Việt Nam', 'world' => 'Giỏi nhất thế giới'),
            'start' => 'Bắt đầu', 'yourRank' => 'Hạng của em: {name}', 'rankOf' => 'Hạng: {name}',
            'correct' => 'câu đúng', 'todayPlus' => 'hôm nay +{n}',
            'more' => 'Còn <b>{n}</b> câu đúng nữa để đạt {t}',
            'toGo' => 'Còn {n} để đạt {t}', 'reachedBtn' => 'Đã đạt! Xem mục tiêu tiếp theo',
            'allDone' => 'Em đã đạt tất cả các hạng!', 'lap' => '{n} vòng', 'laps' => '{n} vòng',
            'ranks' => 'Các hạng', 'moreAfter' => 'Sau {t} còn nhiều hạng nữa', 'unlocksAfter' => 'Mở sau {t}', 'reached' => 'Đã đạt', 'toGoShort' => 'Còn {n}', 'you' => 'Em',
            'how' => '1 vòng = trả lời đúng mỗi câu của {name} một lần ({n} câu). Mỗi bài được tính đến vòng em đang làm, nên hãy luyện tập tất cả các bài.',
            'levelUp' => 'Lên hạng!', 'keepGoing' => 'Tiếp tục đến {t}', 'yay' => 'Tuyệt vời',
            'achieved' => 'Đạt mục tiêu!', 'ask' => 'Mình cùng hướng tới <b>{t}</b> ({l}) nhé?',
            'goFor' => 'Tiến lên', 'later' => 'Để sau', 'notStarted' => 'Chưa bắt đầu',
            'tierExam' => array('warm' => 'Khởi động', 'build' => 'Nắm vững cơ bản', 'track' => 'Đúng hướng',
                                'strong' => 'Ứng viên mạnh', 'mock' => 'Sẵn sàng thi thử', 'ready' => 'Sẵn sàng đi thi',
                                'top' => 'Ứng viên điểm cao'),
            'ex_stage' => 'Chặng {n}/{m}', 'ex_toReady' => 'Tiến tới {t}', 'ex_yourRank' => 'Chặng luyện thi của em: {name}', 'ex_rankOf' => '{name}',
            'ex_ranks' => 'Đường tới kì thi', 'ex_levelUp' => 'Hoàn thành chặng!',
            'ex_allDone' => 'Em đã hoàn thành tất cả các chặng. Sẵn sàng cho ngày thi!',
            'ex_moreAfter' => 'Sau {t} còn nhiều chặng nữa',
            'ex_how' => 'Mỗi câu trả lời đúng đưa em tiến thêm một bước. Mỗi dạng câu hỏi được tính tối đa 1000 câu (môn này có tổng cộng {n} câu), nên hãy luyện đều tất cả các dạng để đạt «Sẵn sàng đi thi».',
            'sep' => '.',
    );
    $J['th'] = array(
            'ok' => 'ถูกต้อง!', 'ng' => 'ยังไม่ถูก', 'ans' => 'คำตอบ:', 'next' => 'ข้อต่อไป',
            'result' => 'ดูผลคะแนน', 'done' => 'เสร็จแล้ว', 'practice' => 'ฝึกทำ',
            'score' => 'ถูก <b>{o}</b> จาก {n} ข้อ', 'best' => 'คะแนนสูงสุด: {o} / {t}',
            'm100' => 'ถูกทุกข้อ! พร้อมสำหรับชุดต่อไปแล้ว',
            'm80' => 'เกือบแล้ว! ลองทำเฉพาะข้อที่ผิดอีกครั้ง',
            'mlow' => 'อ่านตัวอย่างด้านบนอีกครั้ง แล้วลองทำชุดนี้ใหม่',
            'redoMiss' => 'ทำ {n} ข้อที่ผิดอีกครั้ง', 'redoAll' => 'เริ่มใหม่ทั้งหมด',
            'soloTop' => 'คุณอยู่ในกลุ่ม <b>{p}%</b> แรกจากนักเรียน {n} คนที่ทำชุดนี้', 'soloFew' => 'มีนักเรียนทำชุดนี้แล้ว {n} คน', 'soloOne' => 'คุณเป็นคนแรกที่ทำชุดนี้!',
            'soloRR' => '{a}: อันดับ <b>{k}</b> จาก {n}', 'soloRRUp' => 'อีก <b>{d}</b> คะแนนจะแซง {b} (อันดับ {k2}) ช่วย {a} ขึ้นอันดับกันเถอะ!', 'soloRRTop' => '{a} อยู่อันดับ 1 ช่วยกันรักษาอันดับไว้!', 'soloC' => '{c}: กลุ่ม <b>{p}%</b> แรกจาก {n} คน', 'soloR' => '{c}: <b>อันดับ {r}</b> จาก {n}', 'soloW' => 'ทั้งโลก: กลุ่ม {p}% แรกจาก {n} คน', 'soloWR' => 'ทั้งโลก: อันดับ {r} จาก {n}', 'soloFast' => 'ตอบเร็วเกินไป ชุดนี้จึงไม่นับในการจัดอันดับ ลองอ่านโจทย์ทีละข้อให้ดีนะ', 'rankBtn' => 'อันดับ', 'soloE' => '{c}: ประมาณกลุ่ม <b>{p}%</b> แรก (ค่าประมาณ)', 'soloWE' => 'ทั้งโลก: ประมาณกลุ่ม {p}% แรก (ค่าประมาณ)', 'soloPick' => 'เลือก', 'soloRgN' => 'เลือกจังหวัดของคุณเพื่อดูอันดับในจังหวัด',
            'loadErr' => 'โหลดโจทย์ไม่สำเร็จ', 'notYet' => 'ยังไม่ได้ทำ',
            'total' => 'ถูก <b>{o}</b> / {t}', 'mastered' => '(ทำครบ {c} / {u} เรื่อง)',
            'confirm' => 'ลบคะแนนที่บันทึกไว้ทั้งหมดของชั้นนี้หรือไม่',
            'hook0' => 'ยังไม่ได้เริ่ม เริ่มจากชุดที่ 1 (10 ข้อ) กันเลย',
            'hookAll' => 'ทำครบทุกชุดแล้ว! กลับมาทบทวนได้ทุกเมื่อ',
            'hookSome' => 'ทำแล้ว {d} จาก {n} ชุด อีก {r} ชุด!',
            'okWords' => array('ถูกต้อง!', 'เก่งมาก!', 'เยี่ยม!', 'ใช่แล้ว!', 'ยอดเยี่ยม!'),
            'ngWords' => array('เกือบแล้ว!', 'ลองข้อต่อไปนะ!', 'สู้ ๆ!'),
            'streak' => array('3' => 'ถูกติดกัน 3 ข้อ!', '5' => 'ถูกติดกัน 5 ข้อ!', '10' => 'ถูกติดกัน 10 ข้อ!',
                              '15' => 'ถูกติดกัน 15 ข้อ!', '20' => 'ถูกทั้งชุด!'),
            'perfect' => 'ถูกทุกข้อ!', 'good' => 'ทำได้ดีมาก!',
            'tier' => array('above' => 'สูงกว่าค่าเฉลี่ย', 'sight' => 'ใกล้ถึงยอดแล้ว', 'class' => 'ที่หนึ่งของห้อง',
                            'grade' => 'ที่หนึ่งของชั้น', 'state' => 'ที่หนึ่งของจังหวัด',
                            'nation' => 'ที่หนึ่งของประเทศไทย', 'world' => 'ที่หนึ่งของโลก'),
            'start' => 'เริ่มต้น', 'yourRank' => 'ระดับของฉัน: {name}', 'rankOf' => 'ระดับ: {name}',
            'correct' => 'ข้อที่ถูก', 'todayPlus' => 'วันนี้ +{n}',
            'more' => 'อีก <b>{n}</b> ข้อจะถึง {t}',
            'toGo' => 'อีก {n} จะถึง {t}', 'reachedBtn' => 'สำเร็จแล้ว! ดูเป้าหมายต่อไป',
            'allDone' => 'ผ่านทุกระดับแล้ว!', 'lap' => '{n} รอบ', 'laps' => '{n} รอบ',
            'ranks' => 'ระดับ', 'moreAfter' => 'หลัง {t} ยังมีอีกหลายระดับ', 'unlocksAfter' => 'เปิดหลัง {t}', 'reached' => 'สำเร็จ', 'toGoShort' => 'อีก {n}', 'you' => 'ฉัน',
            'how' => '1 รอบ = ตอบถูกทุกข้อของ {name} ข้อละ 1 ครั้ง ({n} ข้อ) แต่ละเรื่องนับถึงรอบที่ทำได้ จึงควรฝึกทุกเรื่อง',
            'levelUp' => 'เลื่อนระดับ!', 'keepGoing' => 'ไปต่อจนถึง {t}', 'yay' => 'เยี่ยมเลย',
            'achieved' => 'ทำได้ตามเป้าหมาย!', 'ask' => 'ไปต่อที่ <b>{t}</b> ({l}) กันไหม',
            'goFor' => 'ไปกันเลย', 'later' => 'ไว้ทีหลัง', 'notStarted' => 'ยังไม่เริ่ม',
            'tierExam' => array('warm' => 'อุ่นเครื่องแล้ว', 'build' => 'พื้นฐานแน่น', 'track' => 'มาถูกทางแล้ว',
                                'strong' => 'เตรียมพร้อมดี', 'mock' => 'พร้อมทำข้อสอบเสมือนจริง', 'ready' => 'พร้อมสอบ',
                                'top' => 'มุ่งสู่คะแนนเต็ม'),
            'ex_stage' => 'ขั้นที่ {n} จาก {m}', 'ex_toReady' => 'ไปให้ถึง ‘{t}’', 'ex_yourRank' => 'ความพร้อมของฉัน: {name}', 'ex_rankOf' => '{name}',
            'ex_ranks' => 'จนถึงวันสอบ', 'ex_levelUp' => 'ผ่านขั้นนี้แล้ว!',
            'ex_allDone' => 'ผ่านทุกขั้นแล้ว คุณพร้อมสอบแล้ว!',
            'ex_moreAfter' => 'หลัง ‘{t}’ ยังมีอีกหลายขั้น',
            'ex_how' => 'ตอบถูกแต่ละข้อจะช่วยให้ก้าวหน้า แต่ละรูปแบบคำถามนับได้ถึง 1000 ข้อ (รวม {n} ข้อในวิชานี้) ฝึกทุกรูปแบบเพื่อไปให้ถึง ‘พร้อมสอบ’',
            'sep' => ',',
    );
    $J['nl'] = array(
            'ok' => 'Goed!', 'ng' => 'Niet helemaal', 'ans' => 'Antwoord:', 'next' => 'Volgende',
            'result' => 'Bekijk je score', 'done' => 'Klaar', 'practice' => 'Oefenen',
            'score' => '<b>{o}</b> van de {n} goed', 'best' => 'Jouw beste: {o} / {t}',
            'm100' => 'Alles goed! Je bent klaar voor de volgende ronde.',
            'm80' => 'Bijna! Doe alleen de vragen die fout waren nog een keer.',
            'mlow' => 'Lees de voorbeelden hierboven nog eens en probeer de ronde daarna opnieuw.',
            'redoMiss' => 'De {n} foute vragen opnieuw doen', 'redoAll' => 'Opnieuw beginnen',
            'soloTop' => 'Je hoort bij de beste <b>{p}%</b> van de {n} kinderen die deze ronde deden.', 'soloFew' => 'Deze ronde is tot nu toe door {n} kinderen gedaan.', 'soloOne' => 'Jij bent de eerste die deze ronde doet!',
            'soloRR' => '{a}: plaats <b>{k}</b> van {n}', 'soloRRUp' => 'Nog <b>{d}</b> punten tot {b} (plaats {k2}). Help {a} omhoog!', 'soloRRTop' => '{a} staat nu op nummer 1. Help mee om bovenaan te blijven!', 'soloC' => '{c}: bij de beste <b>{p}%</b> van {n}', 'soloR' => '{c}: <b>plaats {r}</b> van {n}', 'soloW' => 'Wereld: bij de beste {p}% van {n}', 'soloWR' => 'Wereld: plaats {r} van {n}', 'soloFast' => 'Je antwoordde te snel, daarom telt deze ronde niet mee voor de ranglijst. Neem de tijd voor elke vraag.', 'rankBtn' => 'Ranglijst', 'soloE' => '{c}: ongeveer bij de beste <b>{p}%</b> (schatting)', 'soloWE' => 'Wereld: ongeveer bij de beste {p}% (schatting)', 'soloPick' => 'Kies', 'soloRgN' => 'Kies je provincie om je plaats daar te zien.',
            'loadErr' => 'De vragen konden niet worden geladen.', 'notYet' => 'Nog niet begonnen',
            'total' => '<b>{o}</b> / {t} goed', 'mastered' => '({c} / {u} onderwerpen klaar)',
            'confirm' => 'Alle bewaarde scores van deze groep wissen?',
            'hook0' => 'Nog niet begonnen. Start met ronde 1 (10 vragen).',
            'hookAll' => 'Alle rondes zijn klaar! Kom terug wanneer je wilt herhalen.',
            'hookSome' => '{d} van de {n} rondes klaar. Nog {r} te gaan!',
            'okWords' => array('Goed!', 'Prima!', 'Knap!', 'Super!', 'Top!'),
            'ngWords' => array('Bijna!', 'Probeer de volgende!', 'Ga door!'),
            'streak' => array('3' => '3 goed op rij!', '5' => '5 goed op rij!', '10' => '10 goed op rij!',
                              '15' => '15 goed op rij!', '20' => 'Een hele ronde zonder fouten!'),
            'perfect' => 'Alles goed!', 'good' => 'Goed gedaan!',
            'tier' => array('above' => 'Boven het gemiddelde', 'sight' => 'De top in zicht', 'class' => 'Beste van de klas',
                            'grade' => 'Beste van de groep', 'state' => 'Beste van de provincie',
                            'nation' => 'Beste van Nederland', 'world' => 'Beste van de wereld'),
            'start' => 'Start', 'yourRank' => 'Jouw niveau: {name}', 'rankOf' => 'Niveau: {name}',
            'correct' => 'goede antwoorden', 'todayPlus' => 'vandaag +{n}',
            'more' => 'Nog <b>{n}</b> goede antwoorden tot {t}',
            'toGo' => 'Nog {n} tot {t}', 'reachedBtn' => 'Gelukt! Bekijk het volgende doel',
            'allDone' => 'Je hebt alle niveaus gehaald!', 'lap' => '{n} ronde', 'laps' => '{n} rondes',
            'ranks' => 'Niveaus', 'moreAfter' => 'Na {t} komen er meer niveaus', 'unlocksAfter' => 'Open na {t}', 'reached' => 'Gehaald', 'toGoShort' => 'nog {n}', 'you' => 'Jij',
            'how' => '1 ronde = elke vraag van {name} één keer goed beantwoorden ({n} antwoorden). Elk onderwerp telt tot de ronde waarin je zit, dus oefen alle onderwerpen.',
            'levelUp' => 'Nieuw niveau!', 'keepGoing' => 'Ga door naar {t}', 'yay' => 'Hoera',
            'achieved' => 'Doel gehaald!', 'ask' => 'Zullen we nu gaan voor <b>{t}</b> ({l})?',
            'goFor' => 'Doen', 'later' => 'Later', 'notStarted' => 'Nog niet begonnen',
            // eindexamen: de stappen tot het examen
            'tierExam' => array('warm' => 'Opgewarmd', 'build' => 'Basis staat', 'track' => 'Op koers',
                                'strong' => 'Goed voorbereid', 'mock' => 'Klaar voor de proeftoets', 'ready' => 'Klaar voor het examen',
                                'top' => 'Op weg naar een 10'),
            'ex_stage' => 'Stap {n} van {m}', 'ex_toReady' => 'Tot ‘{t}’', 'ex_yourRank' => 'Jouw voorbereiding: {name}', 'ex_rankOf' => '{name}',
            'ex_ranks' => 'Tot het examen', 'ex_levelUp' => 'Stap gehaald!',
            'ex_allDone' => 'Alle stappen gehaald. Je bent klaar voor het examen!',
            'ex_moreAfter' => 'Na ‘{t}’ komen er meer stappen',
            'ex_how' => 'Elk goed antwoord brengt je verder. Elk vraagtype telt tot 1000 vragen (in totaal {n} bij dit vak). Oefen alle soorten om ‘Klaar voor het examen’ te halen.',
            'sep' => '.',
    );
    $J['pl'] = array(
            'ok' => 'Dobrze!', 'ng' => 'Nie całkiem', 'ans' => 'Odpowiedź:', 'next' => 'Dalej',
            'result' => 'Zobacz wynik', 'done' => 'Gotowe', 'practice' => 'Ćwiczenia',
            'score' => 'Dobrze: <b>{o}</b> z {n}', 'best' => 'Twój najlepszy wynik: {o} / {t}',
            'm100' => 'Wszystko dobrze! Możesz przejść do następnej serii.',
            'm80' => 'Prawie! Powtórz tylko pytania z błędami.',
            'mlow' => 'Przeczytaj jeszcze raz przykłady powyżej i spróbuj ponownie.',
            'redoMiss' => 'Powtórz błędne pytania ({n})', 'redoAll' => 'Zacznij od nowa',
            'soloTop' => 'Jesteś wśród najlepszych <b>{p}%</b> z {n} osób, które rozwiązały tę serię.', 'soloFew' => 'Tę serię rozwiązało dotąd osób: {n}.', 'soloOne' => 'Jesteś pierwszą osobą, która rozwiązała tę serię!',
            'soloRR' => '{a}: miejsce <b>{k}</b> z {n}', 'soloRRUp' => 'Brakuje <b>{d}</b> pkt do: {b} (miejsce {k2}). Pomóż awansować: {a}!', 'soloRRTop' => '{a} jest teraz na 1. miejscu. Pomóż utrzymać prowadzenie!', 'soloC' => '{c}: wśród najlepszych <b>{p}%</b> z {n}', 'soloR' => '{c}: <b>miejsce {r}</b> z {n}', 'soloW' => 'Świat: wśród najlepszych {p}% z {n}', 'soloWR' => 'Świat: miejsce {r} z {n}', 'soloFast' => 'Odpowiadasz za szybko, dlatego ta seria nie liczy się do rankingu. Spokojnie przeczytaj każde pytanie.', 'rankBtn' => 'Ranking', 'soloE' => '{c}: mniej więcej wśród najlepszych <b>{p}%</b> (szacunek)', 'soloWE' => 'Świat: mniej więcej wśród najlepszych {p}% (szacunek)', 'soloPick' => 'Wybierz', 'soloRgN' => 'Wybierz województwo, aby zobaczyć swoje miejsce.',
            'loadErr' => 'Nie udało się wczytać pytań.', 'notYet' => 'Jeszcze nie zaczęto',
            'total' => 'Dobrze: <b>{o}</b> / {t}', 'mastered' => '(opanowane tematy: {c} / {u})',
            'confirm' => 'Usunąć wszystkie zapisane wyniki tej klasy?',
            'hook0' => 'Jeszcze nie zaczęto. Zacznij od serii 1 (10 pytań).',
            'hookAll' => 'Wszystkie serie gotowe! Wróć, kiedy zechcesz powtórzyć.',
            'hookSome' => 'Gotowe serie: {d} z {n}. Zostało jeszcze {r}!',
            'okWords' => array('Dobrze!', 'Świetnie!', 'Brawo!', 'Super!', 'Ekstra!'),
            'ngWords' => array('Prawie!', 'Spróbuj następne!', 'Nie poddawaj się!'),
            'streak' => array('3' => '3 dobre z rzędu!', '5' => '5 dobrych z rzędu!', '10' => '10 dobrych z rzędu!',
                              '15' => '15 dobrych z rzędu!', '20' => 'Cała seria bez błędu!'),
            'perfect' => 'Wszystko dobrze!', 'good' => 'Dobra robota!',
            'tier' => array('above' => 'Powyżej średniej', 'sight' => 'Czołówka w zasięgu', 'class' => 'Najlepszy w klasie',
                            'grade' => 'Najlepszy w roczniku', 'state' => 'Najlepszy w województwie',
                            'nation' => 'Najlepszy w Polsce', 'world' => 'Najlepszy na świecie'),
            'start' => 'Start', 'yourRank' => 'Twój poziom: {name}', 'rankOf' => 'Poziom: {name}',
            'correct' => 'dobrych odpowiedzi', 'todayPlus' => 'dziś +{n}',
            'more' => 'Brakuje <b>{n}</b> dobrych odpowiedzi do: {t}',
            'toGo' => 'Brakuje {n} do: {t}', 'reachedBtn' => 'Udało się! Zobacz następny cel',
            'allDone' => 'Zdobyto wszystkie poziomy!', 'lap' => 'okrążenie {n}', 'laps' => 'okrążenia: {n}',
            'ranks' => 'Poziomy', 'moreAfter' => 'Po poziomie {t} są kolejne', 'unlocksAfter' => 'Odblokuje się po: {t}', 'reached' => 'Zdobyty', 'toGoShort' => 'jeszcze {n}', 'you' => 'Ty',
            'how' => '1 okrążenie = każde pytanie z tematu {name} rozwiązane dobrze jeden raz ({n} odpowiedzi). Każdy temat liczy się do okrążenia, na którym jesteś, więc ćwicz wszystkie tematy.',
            'levelUp' => 'Nowy poziom!', 'keepGoing' => 'Ćwicz dalej do: {t}', 'yay' => 'Hura',
            'achieved' => 'Cel osiągnięty!', 'ask' => 'Czy teraz celujemy w <b>{t}</b> ({l})?',
            'goFor' => 'Tak', 'later' => 'Później', 'notStarted' => 'Jeszcze nie zaczęto',
            // egzamin ósmoklasisty i matura: kroki do egzaminu
            'tierExam' => array('warm' => 'Rozgrzewka', 'build' => 'Solidne podstawy', 'track' => 'Na dobrej drodze',
                                'strong' => 'Dobrze przygotowany', 'mock' => 'Gotowy na próbny egzamin', 'ready' => 'Gotowy na egzamin',
                                'top' => 'Po 100%'),
            'ex_stage' => 'Krok {n} z {m}', 'ex_toReady' => 'Do „{t}”', 'ex_yourRank' => 'Twoje przygotowanie: {name}', 'ex_rankOf' => '{name}',
            'ex_ranks' => 'Do egzaminu', 'ex_levelUp' => 'Krok zaliczony!',
            'ex_allDone' => 'Wszystkie kroki zaliczone. Jesteś gotowy na egzamin!',
            'ex_moreAfter' => 'Po „{t}” są kolejne kroki',
            'ex_how' => 'Każda dobra odpowiedź przybliża cię do celu. Każdy typ zadań liczy się do 1000 pytań (razem {n} w tym przedmiocie). Ćwicz wszystkie typy, aby osiągnąć „Gotowy na egzamin”.',
            'sep' => ' ',
    );
    $J['sv'] = array(
            'ok' => 'Rätt!', 'ng' => 'Inte riktigt', 'ans' => 'Svar:', 'next' => 'Nästa',
            'result' => 'Se resultat', 'done' => 'Klar', 'practice' => 'Övning',
            'score' => '<b>{o}</b> av {n} rätt', 'best' => 'Ditt bästa: {o} / {t}',
            'm100' => 'Allt rätt! Du är redo för nästa omgång.',
            'm80' => 'Nästan! Gör om bara de uppgifter du svarade fel på.',
            'mlow' => 'Läs exemplen ovan igen och försök sedan med omgången en gång till.',
            'redoMiss' => 'Gör om de {n} uppgifterna du svarade fel på', 'redoAll' => 'Börja om',
            'soloTop' => 'Du är bland de <b>{p} %</b> bästa av {n} som har gjort den här omgången.', 'soloFew' => '{n} personer har gjort den här omgången hittills.', 'soloOne' => 'Du är först med att göra den här omgången!',
            'soloRR' => '{a}: plats <b>{k}</b> av {n}', 'soloRRUp' => '<b>{d}</b> poäng kvar till {b} (plats {k2}). Hjälp {a} att klättra!', 'soloRRTop' => '{a} ligger etta just nu. Hjälp till att hålla kvar förstaplatsen!', 'soloC' => '{c}: bland de <b>{p} %</b> bästa av {n}', 'soloR' => '{c}: <b>plats {r}</b> av {n}', 'soloW' => 'Världen: bland de {p} % bästa av {n}', 'soloWR' => 'Världen: plats {r} av {n}', 'soloFast' => 'Du svarade för snabbt, så omgången räknas inte i rankingen. Ta god tid på dig med varje fråga.', 'rankBtn' => 'Ranking', 'soloE' => '{c}: ungefär bland de <b>{p} %</b> bästa (uppskattning)', 'soloWE' => 'Världen: ungefär bland de {p} % bästa (uppskattning)', 'soloPick' => 'Välj', 'soloRgN' => 'Välj ditt område för att se din placering där.',
            'loadErr' => 'Uppgifterna kunde inte laddas.', 'notYet' => 'Inte påbörjad',
            'total' => '<b>{o}</b> / {t} rätt', 'mastered' => '({c} / {u} områden klara)',
            'confirm' => 'Radera alla sparade resultat för den här årskursen?',
            'hook0' => 'Inte påbörjad än. Börja med omgång 1 (10 uppgifter).',
            'hookAll' => 'Alla omgångar är klara! Kom tillbaka när du vill repetera.',
            'hookSome' => '{d} av {n} omgångar klara. {r} kvar!',
            'okWords' => array('Rätt!', 'Bra!', 'Snyggt!', 'Jättebra!', 'Toppen!'),
            'ngWords' => array('Nästan!', 'Testa nästa!', 'Fortsätt!'),
            'streak' => array('3' => '3 rätt i rad!', '5' => '5 rätt i rad!', '10' => '10 rätt i rad!',
                              '15' => '15 rätt i rad!', '20' => 'En hel omgång utan fel!'),
            'perfect' => 'Alla rätt!', 'good' => 'Bra jobbat!',
            'tier' => array('above' => 'Över genomsnittet', 'sight' => 'Toppen i sikte', 'class' => 'Bäst i klassen',
                            'grade' => 'Bäst i årskursen', 'state' => 'Bäst i länet',
                            'nation' => 'Bäst i Sverige', 'world' => 'Bäst i världen'),
            'start' => 'Starta', 'yourRank' => 'Din placering: {name}', 'rankOf' => 'Placering: {name}',
            'correct' => 'rätta svar', 'todayPlus' => 'idag +{n}',
            'more' => '<b>{n}</b> rätta svar till för {t}',
            'toGo' => '{n} kvar till {t}', 'reachedBtn' => 'Klart! Se nästa mål',
            'allDone' => 'Du har nått alla nivåer!', 'lap' => '{n} varv', 'laps' => '{n} varv',
            'ranks' => 'Nivåer', 'moreAfter' => 'Efter {t} finns fler nivåer', 'unlocksAfter' => 'Låses upp efter {t}', 'reached' => 'Uppnått', 'toGoShort' => '{n} kvar', 'you' => 'Du',
            'how' => '1 varv = svara rätt en gång på varje uppgift i {name} ({n} svar). Varje område räknas upp till det varv du är på, så öva på alla områden.',
            'levelUp' => 'Ny nivå!', 'keepGoing' => 'Fortsätt mot {t}', 'yay' => 'Härligt',
            'achieved' => 'Målet nått!', 'ask' => 'Ska vi sikta på <b>{t}</b> ({l}) nu?',
            'goFor' => 'Kör', 'later' => 'Senare', 'notStarted' => 'Inte påbörjad',
            'tierExam' => array('warm' => 'Uppvärmd', 'build' => 'Grunden sitter', 'track' => 'På rätt väg',
                                'strong' => 'Väl förberedd', 'mock' => 'Redo för provprov', 'ready' => 'Redo för provet',
                                'top' => 'Mot full pott'),
            'ex_stage' => 'Steg {n} av {m}', 'ex_toReady' => 'Till ”{t}”', 'ex_yourRank' => 'Din förberedelse: {name}', 'ex_rankOf' => '{name}',
            'ex_ranks' => 'Fram till provet', 'ex_levelUp' => 'Steg klart!',
            'ex_allDone' => 'Alla steg klara. Du är redo för provet!',
            'ex_moreAfter' => 'Efter ”{t}” kommer fler steg',
            'ex_how' => 'Varje rätt svar tar dig framåt. Varje frågetyp räknas upp till 1000 frågor (totalt {n} här). Öva alla typer för att nå ”Redo för provet”.',
            'sep' => ' ',
    );
    $J['nb'] = array(
            'ok' => 'Riktig!', 'ng' => 'Ikke helt', 'ans' => 'Svar:', 'next' => 'Neste',
            'result' => 'Se resultat', 'done' => 'Ferdig', 'practice' => 'Øving',
            'score' => '<b>{o}</b> av {n} riktige', 'best' => 'Ditt beste: {o} / {t}',
            'm100' => 'Alt riktig! Du er klar for neste runde.',
            'm80' => 'Nesten! Gjør bare oppgavene du svarte feil på, en gang til.',
            'mlow' => 'Les eksemplene over igjen og prøv runden en gang til.',
            'redoMiss' => 'Gjør de {n} oppgavene du svarte feil på, på nytt', 'redoAll' => 'Begynn på nytt',
            'soloTop' => 'Du er blant de <b>{p} %</b> beste av {n} som har tatt denne runden.', 'soloFew' => '{n} personer har tatt denne runden så langt.', 'soloOne' => 'Du er den første som tar denne runden!',
            'soloRR' => '{a}: plass <b>{k}</b> av {n}', 'soloRRUp' => '<b>{d}</b> poeng igjen til {b} (plass {k2}). Hjelp {a} å klatre!', 'soloRRTop' => '{a} ligger på førsteplass nå. Hjelp til å holde plassen!', 'soloC' => '{c}: blant de <b>{p} %</b> beste av {n}', 'soloR' => '{c}: <b>plass {r}</b> av {n}', 'soloW' => 'Verden: blant de {p} % beste av {n}', 'soloWR' => 'Verden: plass {r} av {n}', 'soloFast' => 'Du svarte for fort, så runden teller ikke på rankingen. Ta deg god tid på hvert spørsmål.', 'rankBtn' => 'Ranking', 'soloE' => '{c}: omtrent blant de <b>{p} %</b> beste (anslag)', 'soloWE' => 'Verden: omtrent blant de {p} % beste (anslag)', 'soloPick' => 'Velg', 'soloRgN' => 'Velg fylket ditt for å se plasseringen din der.',
            'loadErr' => 'Oppgavene kunne ikke lastes.', 'notYet' => 'Ikke påbegynt',
            'total' => '<b>{o}</b> / {t} riktige', 'mastered' => '({c} / {u} emner fullført)',
            'confirm' => 'Slette alle lagrede resultater for dette trinnet?',
            'hook0' => 'Ikke påbegynt ennå. Begynn med runde 1 (10 oppgaver).',
            'hookAll' => 'Alle rundene er fullført! Kom tilbake når du vil repetere.',
            'hookSome' => '{d} av {n} runder fullført. {r} igjen!',
            'okWords' => array('Riktig!', 'Bra!', 'Fint!', 'Kjempebra!', 'Supert!'),
            'ngWords' => array('Nesten!', 'Prøv neste!', 'Fortsett!'),
            'streak' => array('3' => '3 riktige på rad!', '5' => '5 riktige på rad!', '10' => '10 riktige på rad!',
                              '15' => '15 riktige på rad!', '20' => 'En hel runde uten feil!'),
            'perfect' => 'Alt riktig!', 'good' => 'Godt jobbet!',
            'tier' => array('above' => 'Over gjennomsnittet', 'sight' => 'Toppen i sikte', 'class' => 'Best i klassen',
                            'grade' => 'Best på trinnet', 'state' => 'Best i fylket',
                            'nation' => 'Best i Norge', 'world' => 'Best i verden'),
            'start' => 'Start', 'yourRank' => 'Ditt nivå: {name}', 'rankOf' => 'Nivå: {name}',
            'correct' => 'riktige svar', 'todayPlus' => 'i dag +{n}',
            'more' => '<b>{n}</b> riktige svar til for {t}',
            'toGo' => '{n} igjen til {t}', 'reachedBtn' => 'Ferdig! Se neste mål',
            'allDone' => 'Du har nådd alle nivåene!', 'lap' => '{n} runde', 'laps' => '{n} runder',
            'ranks' => 'Nivåer', 'moreAfter' => 'Etter {t} kommer flere nivåer', 'unlocksAfter' => 'Låses opp etter {t}', 'reached' => 'Nådd', 'toGoShort' => '{n} igjen', 'you' => 'Du',
            'how' => '1 runde = svar riktig én gang på hver oppgave i {name} ({n} svar). Hvert emne teller opp til runden du er på, så øv på alle emnene.',
            'levelUp' => 'Nytt nivå!', 'keepGoing' => 'Fortsett mot {t}', 'yay' => 'Herlig',
            'achieved' => 'Målet er nådd!', 'ask' => 'Skal vi sikte mot <b>{t}</b> ({l}) nå?',
            'goFor' => 'Kjør', 'later' => 'Senere', 'notStarted' => 'Ikke påbegynt',
            'tierExam' => array('warm' => 'Oppvarmet', 'build' => 'Grunnlaget sitter', 'track' => 'På rett vei',
                                'strong' => 'Godt forberedt', 'mock' => 'Klar for prøveprøve', 'ready' => 'Klar for prøven',
                                'top' => 'Mot full pott'),
            'ex_stage' => 'Steg {n} av {m}', 'ex_toReady' => 'Til «{t}»', 'ex_yourRank' => 'Din forberedelse: {name}', 'ex_rankOf' => '{name}',
            'ex_ranks' => 'Fram til prøven', 'ex_levelUp' => 'Steg klart!',
            'ex_allDone' => 'Alle steg er klare. Du er klar for prøven!',
            'ex_moreAfter' => 'Etter «{t}» kommer flere steg',
            'ex_how' => 'Hvert riktige svar tar deg videre. Hver spørsmålstype teller opp til 1000 spørsmål (til sammen {n} her). Øv på alle typene for å nå «Klar for prøven».',
            'sep' => ' ',
    );
    $J['da'] = array(
            'ok' => 'Rigtigt!', 'ng' => 'Ikke helt', 'ans' => 'Svar:', 'next' => 'Næste',
            'result' => 'Se resultat', 'done' => 'Færdigt', 'practice' => 'Øvelse',
            'score' => '<b>{o}</b> af {n} rigtige', 'best' => 'Dit bedste: {o} / {t}',
            'm100' => 'Alt rigtigt! Du er klar til næste runde.',
            'm80' => 'Næsten! Gør kun opgaverne du svarede fejl på, en gang til.',
            'mlow' => 'Læs eksemplerne over igen og prøv runden en gang til.',
            'redoMiss' => 'Gør de {n} opgaver du svarede fejl på, igen', 'redoAll' => 'Begynd igen',
            'soloTop' => 'Du er blandt de <b>{p} %</b> bedste af {n} som har taget denne runde.', 'soloFew' => '{n} personer har taget denne runde så langt.', 'soloOne' => 'Du er den første som tager denne runde!',
            'soloRR' => '{a}: plads <b>{k}</b> af {n}', 'soloRRUp' => '<b>{d}</b> point igen til {b} (plads {k2}). Hjælp {a} med at klatre!', 'soloRRTop' => '{a} ligger på førsteplads nu. Hjælp til at holde pladsen!', 'soloC' => '{c}: blandt de <b>{p} %</b> bedste af {n}', 'soloR' => '{c}: <b>plads {r}</b> af {n}', 'soloW' => 'Verden: blandt de {p} % bedste af {n}', 'soloWR' => 'Verden: plads {r} af {n}', 'soloFast' => 'Du svarede for hurtigt, så runden tæller ikke på rankingen. Tag dig god tid på hvert spørgsmål.', 'rankBtn' => 'Ranking', 'soloE' => '{c}: omtrent blandt de <b>{p} %</b> bedste (anslag)', 'soloWE' => 'Verden: omtrent blandt de {p} % bedste (anslag)', 'soloPick' => 'Vælg', 'soloRgN' => 'Vælg din region for at se din placering der.',
            'loadErr' => 'Opgaverne kunne ikke indlæses.', 'notYet' => 'Ikke påbegyndt',
            'total' => '<b>{o}</b> / {t} rigtige', 'mastered' => '({c} / {u} emner fuldført)',
            'confirm' => 'Slet alle gemte resultater for denne klasse?',
            'hook0' => 'Ikke påbegyndt endnu. Begynd med runde 1 (10 opgaver).',
            'hookAll' => 'Alle runderne er fuldførte! Kom tilbage når du vil repetere.',
            'hookSome' => '{d} af {n} runder fuldført. {r} igen!',
            'okWords' => array('Rigtigt!', 'Fint!', 'Flot!', 'Meget god!', 'Super!'),
            'ngWords' => array('Næsten!', 'Prøv næste!', 'Fortsæt!'),
            'streak' => array('3' => '3 rigtige på række!', '5' => '5 rigtige på række!', '10' => '10 rigtige på række!',
                              '15' => '15 rigtige på række!', '20' => 'En hel runde uden fejl!'),
            'perfect' => 'Alt rigtigt!', 'good' => 'Godt arbejdet!',
            'tier' => array('above' => 'Over gennemsnittet', 'sight' => 'Toppen i sigte', 'class' => 'Bedst i klassen',
                            'grade' => 'Bedst på årgangen', 'state' => 'Bedst i regionen',
                            'nation' => 'Bedst i Danmark', 'world' => 'Bedst i verden'),
            'start' => 'Start', 'yourRank' => 'Dit niveau: {name}', 'rankOf' => 'Niveau: {name}',
            'correct' => 'rigtige svar', 'todayPlus' => 'i dag +{n}',
            'more' => '<b>{n}</b> rigtige svar til for {t}',
            'toGo' => '{n} igen til {t}', 'reachedBtn' => 'Færdigt! Se næste mål',
            'allDone' => 'Du har nået alle niveauer!', 'lap' => '{n} runde', 'laps' => '{n} runder',
            'ranks' => 'Niveauer', 'moreAfter' => 'Efter {t} kommer flere niveauer', 'unlocksAfter' => 'Låses op efter {t}', 'reached' => 'Nået', 'toGoShort' => '{n} igen', 'you' => 'Du',
            'how' => '1 runde = svar rigtigt en gang på hver opgave i {name} ({n} svar). Hvert emne tæller op til runden du er på, så øv på alle emner.',
            'levelUp' => 'Nyt niveau!', 'keepGoing' => 'Fortsæt mod {t}', 'yay' => 'Herligt',
            'achieved' => 'Målet er nået!', 'ask' => 'Skal vi sigte mod <b>{t}</b> ({l}) nu?',
            'goFor' => 'Kør', 'later' => 'Senere', 'notStarted' => 'Ikke påbegyndt',
            'tierExam' => array('warm' => 'Varmet op', 'build' => 'Grundlaget sidder', 'track' => 'På rette vej',
                                'strong' => 'Godt forberedt', 'mock' => 'Klar til prøveeksamen', 'ready' => 'Klar til prøven',
                                'top' => 'Mod fuld pot'),
            'ex_stage' => 'Trin {n} af {m}', 'ex_toReady' => 'Til »{t}«', 'ex_yourRank' => 'Din forberedelse: {name}', 'ex_rankOf' => '{name}',
            'ex_ranks' => 'Frem til prøven', 'ex_levelUp' => 'Trin klaret!',
            'ex_allDone' => 'Alle trin er klaret. Du er klar til prøven!',
            'ex_moreAfter' => 'Efter »{t}« kommer flere trin',
            'ex_how' => 'Hvert rigtigt svar bringer dig videre. Hver spørgsmålstype tæller op til 1000 spørgsmål (i alt {n} her). Øv alle typer for at nå »Klar til prøven«.',
            'sep' => ' ',
    );
    $J['id'] = array(
            'ok' => 'Benar!', 'ng' => 'Belum tepat', 'ans' => 'Jawaban:', 'next' => 'Berikutnya',
            'result' => 'Lihat hasil', 'done' => 'Selesai', 'practice' => 'Latihan',
            'score' => '<b>{o}</b> dari {n} benar', 'best' => 'Nilai terbaikmu: {o} / {t}',
            'm100' => 'Semua benar! Kamu siap untuk set berikutnya.',
            'm80' => 'Hampir! Kerjakan lagi soal yang salah saja.',
            'mlow' => 'Baca lagi contoh di atas, lalu coba set ini sekali lagi.',
            'redoMiss' => 'Ulangi {n} soal yang salah', 'redoAll' => 'Mulai dari awal',
            'soloTop' => 'Kamu termasuk <b>{p}%</b> teratas dari {n} siswa yang menyelesaikan set ini.', 'soloFew' => 'Sejauh ini {n} siswa sudah menyelesaikan set ini.', 'soloOne' => 'Kamu yang pertama menyelesaikan set ini!',
            'soloRR' => '{a}: peringkat <b>{k}</b> dari {n}', 'soloRRUp' => 'Kurang <b>{d}</b> poin untuk menyusul {b} (peringkat {k2}). Bantu {a} naik!', 'soloRRTop' => '{a} sekarang peringkat 1. Bantu pertahankan!', 'soloC' => '{c}: <b>{p}%</b> teratas dari {n} siswa', 'soloR' => '{c}: peringkat <b>{r}</b> dari {n} siswa', 'soloW' => 'Dunia: {p}% teratas dari {n} siswa', 'soloWR' => 'Dunia: peringkat {r} dari {n} siswa', 'soloFast' => 'Kamu menjawab terlalu cepat, jadi set ini tidak dihitung dalam peringkat. Pikirkan setiap soal baik-baik.', 'rankBtn' => 'Peringkat', 'soloE' => '{c}: sekitar <b>{p}%</b> teratas (perkiraan)', 'soloWE' => 'Dunia: sekitar {p}% teratas (perkiraan)', 'soloPick' => 'Pilih', 'soloRgN' => 'Pilih daerahmu untuk melihat peringkatmu di sana.',
            'loadErr' => 'Soal tidak dapat dimuat.', 'notYet' => 'Belum mulai',
            'total' => '<b>{o}</b> / {t} benar', 'mastered' => '({c} / {u} materi tuntas)',
            'confirm' => 'Hapus semua nilai yang tersimpan untuk kelas ini?',
            'hook0' => 'Belum mulai. Mulailah dengan set 1 (10 soal).',
            'hookAll' => 'Semua set tuntas! Kembali kapan saja untuk mengulang.',
            'hookSome' => '{d} dari {n} set tuntas. Tinggal {r} lagi!',
            'okWords' => array('Benar!', 'Bagus!', 'Hebat!', 'Tepat sekali!', 'Keren!'),
            'ngWords' => array('Hampir!', 'Coba soal berikutnya!', 'Terus semangat!'),
            'streak' => array('3' => '3 benar berturut-turut!', '5' => '5 benar berturut-turut!', '10' => '10 benar berturut-turut!',
                              '15' => '15 benar berturut-turut!', '20' => 'Satu set tanpa salah!'),
            'perfect' => 'Nilai sempurna!', 'good' => 'Kerja bagus!',
            'tier' => array('above' => 'Di Atas Rata-rata', 'sight' => 'Puncak di Depan Mata', 'class' => 'Terbaik di Kelas',
                            'grade' => 'Terbaik Seangkatan', 'state' => 'Terbaik di Provinsi',
                            'nation' => 'Terbaik di Indonesia', 'world' => 'Terbaik di Dunia'),
            'start' => 'Mulai', 'yourRank' => 'Peringkat {name}-mu', 'rankOf' => 'Peringkat {name}',
            'correct' => 'jawaban benar', 'todayPlus' => 'hari ini +{n}',
            'more' => '<b>{n}</b> jawaban benar lagi untuk mencapai {t}',
            'toGo' => '{n} lagi menuju {t}', 'reachedBtn' => 'Tercapai! Lihat target berikutnya',
            'allDone' => 'Kamu sudah mencapai semua peringkat!', 'lap' => '{n} putaran', 'laps' => '{n} putaran',
            'ranks' => 'Peringkat', 'moreAfter' => 'Masih ada peringkat setelah {t}', 'unlocksAfter' => 'terbuka setelah {t}', 'reached' => 'Tercapai', 'toGoShort' => '{n} lagi', 'you' => 'Kamu',
            'how' => '1 putaran = setiap soal {name} dijawab benar satu kali ({n} jawaban). Setiap materi dihitung sampai putaran yang sedang kamu jalani, jadi latih semua materi.',
            'levelUp' => 'Naik peringkat!', 'keepGoing' => 'Terus menuju {t}', 'yay' => 'Mantap',
            'achieved' => 'Target tercapai!', 'ask' => 'Lanjut ke <b>{t}</b> ({l})?',
            'goFor' => 'Ayo', 'later' => 'Nanti', 'notStarted' => 'Belum mulai',
            // Ujian (UTBK-SNBT, TKA): tahapan menuju hari ujian
            'tierExam' => array('warm' => 'Sudah pemanasan', 'build' => 'Dasar kuat', 'track' => 'Di jalur yang benar',
                                'strong' => 'Calon kuat', 'mock' => 'Siap tryout', 'ready' => 'Siap ujian',
                                'top' => 'Calon nilai sempurna'),
            'ex_stage' => 'Tahap {n} dari {m}', 'ex_toReady' => 'sampai ‘{t}’', 'ex_yourRank' => 'Tahap persiapanmu: {name}', 'ex_rankOf' => '{name}',
            'ex_ranks' => 'Menuju ujian', 'ex_levelUp' => 'Tahap selesai!',
            'ex_allDone' => 'Kamu sudah menyelesaikan semua tahap. Kamu siap menghadapi hari ujian!',
            'ex_moreAfter' => 'Masih ada tahap setelah ‘{t}’',
            'ex_how' => 'Setiap jawaban benar membawamu selangkah lebih maju. Setiap jenis soal dihitung paling banyak 1000 soal (total {n} soal di bagian ini). Kerjakan semua jenis soal secara seimbang untuk mencapai tahap ‘Siap ujian’.',
            'sep' => '.',
    );
    $J['fr'] = array(
            'ok' => 'Bravo !', 'ng' => 'Pas encore', 'ans' => 'Réponse :', 'next' => 'Suivant',
            'result' => 'Voir le résultat', 'done' => 'Terminé', 'practice' => 'S’entraîner',
            'score' => '<b>{o}</b> sur {n} justes', 'best' => 'Ton meilleur score : {o} / {t}',
            'm100' => 'Tout est juste ! Tu peux passer à la série suivante.',
            'm80' => 'Presque ! Refais seulement les exercices ratés.',
            'mlow' => 'Relis les exemples ci-dessus, puis refais cette série.',
            'redoMiss' => 'Refaire les {n} exercices ratés', 'redoAll' => 'Tout recommencer',
            'soloTop' => 'Tu fais partie des <b>{p} %</b> meilleurs sur {n} élèves qui ont fini cette série.', 'soloFew' => 'Jusqu’ici, {n} élèves ont fini cette série.', 'soloOne' => 'Tu es la première personne à finir cette série !',
            'soloRR' => '{a} : <b>{k}<sup>e</sup></b> sur {n}', 'soloRRUp' => 'Encore <b>{d}</b> points pour rattraper {b} ({k2}<sup>e</sup>). Aide {a} à monter !', 'soloRRTop' => '{a} est en tête en ce moment. Aide à garder la première place !', 'soloC' => '{c} : parmi les <b>{p} %</b> meilleurs sur {n}', 'soloR' => '{c} : <b>rang {r}</b> sur {n}', 'soloW' => 'Monde : parmi les {p} % meilleurs sur {n}', 'soloWR' => 'Monde : rang {r} sur {n}', 'soloFast' => 'Tu as répondu trop vite : cette série ne compte pas pour le classement. Prends ton temps pour chaque question.', 'rankBtn' => 'Classement', 'soloE' => '{c} : environ parmi les <b>{p} %</b> meilleurs (estimation)', 'soloWE' => 'Monde : environ parmi les {p} % meilleurs (estimation)', 'soloPick' => 'Choisir', 'soloRgN' => 'Choisis ta région pour voir ton rang là-bas.',
            'loadErr' => 'Impossible de charger les exercices.', 'notYet' => 'Pas encore commencé',
            'total' => '<b>{o}</b> / {t} justes', 'mastered' => '({c} / {u} notions réussies)',
            'confirm' => 'Effacer tous les scores enregistrés pour cette classe ?',
            'hook0' => 'Pas encore commencé. Commence par la série 1 (10 exercices).',
            'hookAll' => 'Toutes les séries sont réussies ! Reviens quand tu veux pour réviser.',
            'hookSome' => '{d} séries réussies sur {n}. Encore {r} !',
            'okWords' => array('Bravo !', 'Super !', 'Bien joué !', 'Exact !', 'Très bien !'),
            'ngWords' => array('Presque !', 'Essaie la suivante !', 'Continue !'),
            'streak' => array('3' => '3 de suite !', '5' => '5 de suite !', '10' => '10 de suite !',
                              '15' => '15 de suite !', '20' => 'Série parfaite !'),
            'perfect' => 'Tout est juste !', 'good' => 'Bon travail !',
            'tier' => array('above' => 'Au-dessus de la moyenne', 'sight' => 'Le sommet est proche', 'class' => 'Premier de la classe',
                            'grade' => 'Premier du niveau', 'state' => 'Premier de la région',
                            'nation' => 'Premier de France', 'world' => 'Premier du monde'),
            'start' => 'Départ', 'yourRank' => 'Ton rang en {name}', 'rankOf' => 'Rang en {name}',
            'correct' => 'bonnes réponses', 'todayPlus' => 'aujourd’hui +{n}',
            'more' => 'Encore <b>{n}</b> bonnes réponses pour atteindre {t}',
            'toGo' => 'Encore {n} pour {t}', 'reachedBtn' => 'Atteint ! Voir le prochain objectif',
            'allDone' => 'Tu as atteint tous les rangs !', 'lap' => '{n} tour', 'laps' => '{n} tours',
            'ranks' => 'Rangs', 'moreAfter' => 'D’autres rangs après {t}', 'unlocksAfter' => 'débloqué après {t}', 'reached' => 'Atteint', 'toGoShort' => 'encore {n}', 'you' => 'Toi',
            'how' => '1 tour = chaque exercice de {name} réussi une fois ({n} réponses). Chaque notion compte jusqu’au tour où tu en es : entraîne-toi donc sur toutes les notions.',
            'levelUp' => 'Niveau supérieur !', 'keepGoing' => 'Continue jusqu’à {t}', 'yay' => 'Génial',
            'achieved' => 'Objectif atteint !', 'ask' => 'Prochain objectif : <b>{t}</b> ({l}) ?',
            'goFor' => 'C’est parti', 'later' => 'Plus tard', 'notStarted' => 'Pas encore commencé',
            // Examens (brevet, bac) : étapes jusqu’à l’examen
            'tierExam' => array('warm' => 'Échauffement', 'build' => 'Bases acquises', 'track' => 'Sur la bonne voie',
                                'strong' => 'Bonne préparation', 'mock' => 'Prêt pour l’examen blanc', 'ready' => 'Prêt pour l’examen',
                                'top' => 'Objectif mention très bien'),
            'ex_stage' => 'Étape {n} sur {m}', 'ex_toReady' => 'Jusqu’à « {t} »', 'ex_yourRank' => 'Ta préparation : {name}', 'ex_rankOf' => '{name}',
            'ex_ranks' => 'Jusqu’à l’examen', 'ex_levelUp' => 'Étape franchie !',
            'ex_allDone' => 'Toutes les étapes sont franchies. Tu es prêt pour l’examen !',
            'ex_moreAfter' => 'D’autres étapes après « {t} »',
            'ex_how' => 'Chaque bonne réponse te fait avancer. Chaque type d’exercice compte jusqu’à 1000 questions (en tout {n} dans cette matière). Entraîne-toi sur tous les types pour atteindre « Prêt pour l’examen ».',
            'sep' => ' ',
    );
    $J['pt-BR'] = array(
            'ok' => 'Muito bem!', 'ng' => 'Ainda não', 'ans' => 'Resposta:', 'next' => 'Próximo',
            'result' => 'Ver o resultado', 'done' => 'Terminou', 'practice' => 'Praticar',
            'score' => '<b>{o}</b> acertos de {n}', 'best' => 'Seu recorde: {o} / {t}',
            'm100' => 'Acertou tudo! Pode ir para a próxima série.',
            'm80' => 'Quase! Refaça só os exercícios que errou.',
            'mlow' => 'Releia os exemplos acima e refaça esta série.',
            'redoMiss' => 'Refazer os {n} exercícios errados', 'redoAll' => 'Recomeçar tudo',
            'soloTop' => 'Você está entre os <b>{p}%</b> melhores de {n} alunos que fizeram esta série.', 'soloFew' => 'Até agora, {n} alunos fizeram esta série.', 'soloOne' => 'Você é a primeira pessoa a fazer esta série!',
            'soloRR' => '{a}: <b>{k}º</b> de {n}', 'soloRRUp' => 'Faltam <b>{d}</b> pontos para alcançar {b} ({k2}º). Ajude {a} a subir!', 'soloRRTop' => '{a} está em 1º lugar. Ajude a manter a liderança!', 'soloC' => '{c}: entre os <b>{p}%</b> melhores de {n}', 'soloR' => '{c}: <b>{r}º lugar</b> de {n}', 'soloW' => 'Mundo: entre os {p}% melhores de {n}', 'soloWR' => 'Mundo: {r}º lugar de {n}', 'soloFast' => 'Você respondeu rápido demais, então esta série não conta para o ranking. Pense com calma em cada questão.', 'rankBtn' => 'Ranking', 'soloE' => '{c}: cerca dos <b>{p}%</b> melhores (estimativa)', 'soloWE' => 'Mundo: cerca dos {p}% melhores (estimativa)', 'soloPick' => 'Escolher', 'soloRgN' => 'Escolha sua região para ver sua posição nela.',
            'loadErr' => 'Não foi possível carregar os exercícios.', 'notYet' => 'Ainda não começou',
            'total' => '<b>{o}</b> / {t} acertos', 'mastered' => '({c} / {u} conteúdos concluídos)',
            'confirm' => 'Apagar todas as pontuações salvas deste ano?',
            'hook0' => 'Ainda não começou. Comece pela série 1 (10 exercícios).',
            'hookAll' => 'Você terminou todas as séries! Volte quando quiser para revisar.',
            'hookSome' => '{d} de {n} séries concluídas. Faltam {r}!',
            'okWords' => array('Muito bem!', 'Ótimo!', 'Isso!', 'Certo!', 'Excelente!'),
            'ngWords' => array('Quase!', 'Tente a próxima!', 'Continue assim!'),
            'streak' => array('3' => '3 seguidas!', '5' => '5 seguidas!', '10' => '10 seguidas!',
                              '15' => '15 seguidas!', '20' => 'Série perfeita!'),
            'perfect' => 'Acertou tudo!', 'good' => 'Bom trabalho!',
            'tier' => array('above' => 'Acima da média', 'sight' => 'O topo está perto', 'class' => 'Melhor da turma',
                            'grade' => 'Melhor do ano', 'state' => 'Melhor do estado',
                            'nation' => 'Melhor do Brasil', 'world' => 'Melhor do mundo'),
            'start' => 'Largada', 'yourRank' => 'Seu nível em {name}', 'rankOf' => 'Nível em {name}',
            'correct' => 'acertos', 'todayPlus' => 'hoje +{n}',
            'more' => 'Faltam <b>{n}</b> acertos para chegar a {t}',
            'toGo' => 'Faltam {n} para {t}', 'reachedBtn' => 'Conseguiu! Ver o próximo objetivo',
            'allDone' => 'Você chegou a todos os níveis!', 'lap' => '{n} volta', 'laps' => '{n} voltas',
            'ranks' => 'Níveis', 'moreAfter' => 'Mais níveis depois de {t}', 'unlocksAfter' => 'libera depois de {t}', 'reached' => 'Conseguiu', 'toGoShort' => 'faltam {n}', 'you' => 'Você',
            'how' => '1 volta = acertar uma vez cada exercício de {name} ({n} respostas). Cada conteúdo conta até a volta em que você chegou: por isso, pratique todos os conteúdos.',
            'levelUp' => 'Subiu de nível!', 'keepGoing' => 'Continue até {t}', 'yay' => 'Demais',
            'achieved' => 'Objetivo alcançado!', 'ask' => 'Próximo objetivo: <b>{t}</b> ({l})?',
            'goFor' => 'Vamos lá', 'later' => 'Depois', 'notStarted' => 'Ainda não começou',
            'sep' => '.',
            // exames (ENEM): etapas até a prova
            'tierExam' => array('warm' => 'Aquecido', 'build' => 'Construindo a base', 'track' => 'No caminho certo',
                                'strong' => 'Candidato forte', 'mock' => 'Pronto para o simulado', 'ready' => 'Pronto para a prova',
                                'top' => 'Nota máxima'),
            'ex_stage' => 'Etapa {n} de {m}', 'ex_toReady' => 'Rumo a {t}', 'ex_yourRank' => 'Seu progresso em {name}', 'ex_rankOf' => '{name}',
            'ex_ranks' => 'Rumo à prova', 'ex_levelUp' => 'Etapa concluída!',
            'ex_allDone' => 'Todas as etapas concluídas. Você está pronto para o dia da prova!',
            'ex_moreAfter' => 'Mais etapas depois de {t}',
            'ex_how' => 'Cada acerto faz você avançar. Cada tipo de questão conta até as suas 1.000 questões ({n} nesta área); pratique todos os tipos para chegar a Pronto para a prova.',
    );
    $J['es'] = array(
            'ok' => '¡Muy bien!', 'ng' => 'Todavía no', 'ans' => 'Respuesta:', 'next' => 'Siguiente',
            'result' => 'Ver el resultado', 'done' => 'Terminado', 'practice' => 'Practicar',
            'score' => '<b>{o}</b> aciertos de {n}', 'best' => 'Tu récord: {o} / {t}',
            'm100' => '¡Todo bien! Puedes pasar a la siguiente serie.',
            'm80' => '¡Casi! Repite solo los ejercicios que fallaste.',
            'mlow' => 'Vuelve a leer los ejemplos de arriba y repite esta serie.',
            'redoMiss' => 'Repetir los {n} ejercicios fallados', 'redoAll' => 'Empezar de nuevo',
            'soloTop' => 'Estás en el <b>{p} %</b> mejor de {n} estudiantes que hicieron esta serie.', 'soloFew' => 'Hasta ahora, {n} estudiantes han hecho esta serie.', 'soloOne' => '¡Eres la primera persona en hacer esta serie!',
            'soloRR' => '{a}: puesto <b>{k}</b> de {n}', 'soloRRUp' => 'Faltan <b>{d}</b> puntos para alcanzar a {b} (puesto {k2}). ¡Ayuda a {a} a subir!', 'soloRRTop' => '{a} va en primer lugar. ¡Ayuda a mantener el primer puesto!', 'soloC' => '{c}: en el <b>{p} %</b> mejor de {n}', 'soloR' => '{c}: <b>puesto {r}</b> de {n}', 'soloW' => 'Mundo: en el {p} % mejor de {n}', 'soloWR' => 'Mundo: puesto {r} de {n}', 'soloFast' => 'Respondiste demasiado rápido, así que esta serie no cuenta para la clasificación. Tómate tu tiempo en cada pregunta.', 'rankBtn' => 'Clasificación', 'soloE' => '{c}: aproximadamente en el <b>{p} %</b> mejor (estimación)', 'soloWE' => 'Mundo: aproximadamente en el {p} % mejor (estimación)', 'soloPick' => 'Elegir', 'soloRgN' => 'Elige tu región para ver tu posición en ella.',
            'loadErr' => 'No se han podido cargar los ejercicios.', 'notYet' => 'Todavía no has empezado',
            'total' => '<b>{o}</b> / {t} aciertos', 'mastered' => '({c} / {u} temas terminados)',
            'confirm' => '¿Borrar todas las puntuaciones guardadas de este curso?',
            'hook0' => 'Todavía no has empezado. Empieza por la serie 1 (10 ejercicios).',
            'hookAll' => '¡Has terminado todas las series! Vuelve cuando quieras para repasar.',
            'hookSome' => '{d} de {n} series terminadas. ¡Faltan {r}!',
            'okWords' => array('¡Muy bien!', '¡Genial!', '¡Eso es!', '¡Correcto!', '¡Excelente!'),
            'ngWords' => array('¡Casi!', '¡A por la siguiente!', '¡Sigue así!'),
            'streak' => array('3' => '¡3 seguidas!', '5' => '¡5 seguidas!', '10' => '¡10 seguidas!',
                              '15' => '¡15 seguidas!', '20' => '¡Serie perfecta!'),
            'perfect' => '¡Todo bien!', 'good' => '¡Buen trabajo!',
            'tier' => array('above' => 'Por encima de la media', 'sight' => 'La cima está cerca', 'class' => 'El mejor de la clase',
                            'grade' => 'El mejor del curso', 'state' => 'El mejor de la comunidad',
                            'nation' => 'El mejor de España', 'world' => 'El mejor del mundo'),
            'start' => 'Salida', 'yourRank' => 'Tu nivel en {name}', 'rankOf' => 'Nivel en {name}',
            'correct' => 'aciertos', 'todayPlus' => 'hoy +{n}',
            'more' => 'Faltan <b>{n}</b> aciertos para llegar a {t}',
            'toGo' => 'Faltan {n} para {t}', 'reachedBtn' => '¡Conseguido! Ver el siguiente objetivo',
            'allDone' => '¡Has llegado a todos los niveles!', 'lap' => '{n} vuelta', 'laps' => '{n} vueltas',
            'ranks' => 'Niveles', 'moreAfter' => 'Más niveles después de {t}', 'unlocksAfter' => 'se desbloquea después de {t}', 'reached' => 'Conseguido', 'toGoShort' => 'faltan {n}', 'you' => 'Tú',
            'how' => '1 vuelta = acertar una vez cada ejercicio de {name} ({n} respuestas). Cada tema cuenta hasta la vuelta a la que has llegado: por eso, practica todos los temas.',
            'levelUp' => '¡Has subido de nivel!', 'keepGoing' => 'Sigue hasta {t}', 'yay' => '¡Genial!',
            'achieved' => '¡Objetivo conseguido!', 'ask' => '¿Siguiente objetivo: <b>{t}</b> ({l})?',
            'goFor' => '¡Vamos!', 'later' => 'Luego', 'notStarted' => 'Todavía no has empezado',
            // PAU: las etapas hasta el examen
            'tierExam' => array('warm' => 'Calentamiento', 'build' => 'Base sólida', 'track' => 'Vas por buen camino',
                                'strong' => 'Buena preparación', 'mock' => 'Listo para el simulacro', 'ready' => 'Listo para el examen',
                                'top' => 'A por la máxima nota'),
            'ex_stage' => 'Etapa {n} de {m}', 'ex_toReady' => 'Hasta «{t}»', 'ex_yourRank' => 'Tu preparación: {name}', 'ex_rankOf' => '{name}',
            'ex_ranks' => 'Hasta el examen', 'ex_levelUp' => '¡Etapa superada!',
            'ex_allDone' => 'Has superado todas las etapas. ¡Estás listo para el examen!',
            'ex_moreAfter' => 'Más etapas después de «{t}»',
            'ex_how' => 'Cada respuesta correcta te hace avanzar. Cada tipo de ejercicio cuenta hasta 1000 preguntas ({n} en total en esta materia). Practica todos los tipos para llegar a «Listo para el examen».',
            'sep' => ' ',
    );
    $J['it'] = array(
            'ok' => 'Bravo!', 'ng' => 'Non ancora', 'ans' => 'Risposta:', 'next' => 'Avanti',
            'result' => 'Vedi il risultato', 'done' => 'Finito', 'practice' => 'Esercitati',
            'score' => '<b>{o}</b> giuste su {n}', 'best' => 'Il tuo record: {o} / {t}',
            'm100' => 'Tutto giusto! Puoi passare alla serie successiva.',
            'm80' => 'Quasi! Rifai solo gli esercizi sbagliati.',
            'mlow' => 'Rileggi gli esempi qui sopra, poi rifai questa serie.',
            'redoMiss' => 'Rifai i {n} esercizi sbagliati', 'redoAll' => 'Ricomincia tutto',
            'soloTop' => 'Sei nel <b>{p}%</b> migliore dei {n} studenti che hanno finito questa serie.', 'soloFew' => 'Finora {n} studenti hanno finito questa serie.', 'soloOne' => 'Sei la prima persona a finire questa serie!',
            'soloRR' => '{a}: <b>{k}°</b> posto su {n}', 'soloRRUp' => 'Mancano <b>{d}</b> punti per raggiungere {b} ({k2}° posto). Aiuta {a} a salire!', 'soloRRTop' => '{a} è in testa. Aiuta a restare al primo posto!', 'soloC' => '{c}: nel <b>{p}%</b> migliore di {n}', 'soloR' => '{c}: <b>{r}° posto</b> su {n}', 'soloW' => 'Mondo: nel {p}% migliore di {n}', 'soloWR' => 'Mondo: {r}° posto su {n}', 'soloFast' => 'Hai risposto troppo in fretta, quindi questa serie non conta per la classifica. Prenditi il tempo per ogni domanda.', 'rankBtn' => 'Classifica', 'soloE' => '{c}: circa nel <b>{p}%</b> migliore (stima)', 'soloWE' => 'Mondo: circa nel {p}% migliore (stima)', 'soloPick' => 'Scegli', 'soloRgN' => 'Scegli la tua regione per vedere la tua posizione lì.',
            'loadErr' => 'Impossibile caricare gli esercizi.', 'notYet' => 'Non ancora iniziato',
            'total' => '<b>{o}</b> / {t} giuste', 'mastered' => '({c} / {u} argomenti completati)',
            'confirm' => 'Cancellare tutti i punteggi salvati per questa classe?',
            'hook0' => 'Non ancora iniziato. Comincia dalla serie 1 (10 esercizi).',
            'hookAll' => 'Hai completato tutte le serie! Torna quando vuoi per ripassare.',
            'hookSome' => '{d} serie completate su {n}. Ne mancano {r}!',
            'okWords' => array('Bravo!', 'Ottimo!', 'Esatto!', 'Giusto!', 'Benissimo!'),
            'ngWords' => array('Quasi!', 'Prova la prossima!', 'Continua così!'),
            'streak' => array('3' => '3 di fila!', '5' => '5 di fila!', '10' => '10 di fila!',
                              '15' => '15 di fila!', '20' => 'Serie perfetta!'),
            'perfect' => 'Tutto giusto!', 'good' => 'Buon lavoro!',
            'tier' => array('above' => 'Sopra la media', 'sight' => 'La vetta è vicina', 'class' => 'Primo della classe',
                            'grade' => 'Primo dell’anno', 'state' => 'Primo della regione',
                            'nation' => 'Primo d’Italia', 'world' => 'Primo del mondo'),
            'start' => 'Partenza', 'yourRank' => 'Il tuo livello in {name}', 'rankOf' => 'Livello in {name}',
            'correct' => 'risposte giuste', 'todayPlus' => 'oggi +{n}',
            'more' => 'Ancora <b>{n}</b> risposte giuste per arrivare a {t}',
            'toGo' => 'Ancora {n} per {t}', 'reachedBtn' => 'Raggiunto! Vedi il prossimo obiettivo',
            'allDone' => 'Hai raggiunto tutti i livelli!', 'lap' => '{n} giro', 'laps' => '{n} giri',
            'ranks' => 'Livelli', 'moreAfter' => 'Altri livelli dopo {t}', 'unlocksAfter' => 'si sblocca dopo {t}', 'reached' => 'Raggiunto', 'toGoShort' => 'ancora {n}', 'you' => 'Tu',
            'how' => '1 giro = ogni esercizio di {name} fatto giusto una volta ({n} risposte). Ogni argomento conta fino al giro a cui sei arrivato: esercitati quindi su tutti gli argomenti.',
            'levelUp' => 'Livello superiore!', 'keepGoing' => 'Continua fino a {t}', 'yay' => 'Fantastico',
            'achieved' => 'Obiettivo raggiunto!', 'ask' => 'Prossimo obiettivo: <b>{t}</b> ({l})?',
            'goFor' => 'Andiamo', 'later' => 'Più tardi', 'notStarted' => 'Non ancora iniziato',
            // Prove INVALSI e maturità: le tappe fino all’esame
            'tierExam' => array('warm' => 'Riscaldamento', 'build' => 'Basi solide', 'track' => 'Sulla strada giusta',
                                'strong' => 'Buona preparazione', 'mock' => 'Pronto per la simulazione', 'ready' => 'Pronto per l’esame',
                                'top' => 'Obiettivo voto massimo'),
            'ex_stage' => 'Tappa {n} di {m}', 'ex_toReady' => 'Fino a «{t}»', 'ex_yourRank' => 'La tua preparazione: {name}', 'ex_rankOf' => '{name}',
            'ex_ranks' => 'Fino all’esame', 'ex_levelUp' => 'Tappa superata!',
            'ex_allDone' => 'Hai superato tutte le tappe. Sei pronto per l’esame!',
            'ex_moreAfter' => 'Altre tappe dopo «{t}»',
            'ex_how' => 'Ogni risposta corretta ti fa avanzare. Ogni tipo di esercizio conta fino a 1000 domande (in tutto {n} in questa materia). Allenati su tutti i tipi per arrivare a «Pronto per l’esame».',
            'sep' => ' ',
    );
    $J['ja'] = array(
            'ok' => '正解！', 'ng' => 'もう一度考えよう', 'ans' => '答え：', 'next' => 'つぎの問題',
            'result' => '結果を見る', 'done' => 'おわり', 'practice' => '練習',
            'score' => '{n}問中 <b>{o}</b>問 正解', 'best' => '最高記録：{o} / {t}',
            'm100' => 'ぜんぶ正解！つぎのセットにちょうせんしよう。',
            'm80' => 'あと少し！まちがえた問題をもう一度やってみよう。',
            'mlow' => '上の例をもう一度読んで、このセットにもう一度ちょうせんしよう。',
            'redoMiss' => 'まちがえた{n}問だけやり直す', 'redoAll' => 'はじめからやり直す',
            'soloTop' => 'このセットを終えた{n}人の中で、上位 <b>{p}%</b> です。', 'soloFew' => 'このセットを終えたのは、いまのところ{n}人です。', 'soloOne' => 'このセットを最初に終えたのは、あなたです！',
            'soloRR' => '{a}：{n}地域中 <b>{k}</b>位', 'soloRRUp' => '{k2}位の{b}まで、あと <b>{d}</b>点。{a}の順位を上げよう！', 'soloRRTop' => '{a}はいま1位。1位を守ろう！', 'soloC' => '{c}：{n}人中 上位 <b>{p}%</b>', 'soloR' => '{c}：{n}人中 <b>{r}位</b>', 'soloW' => '世界：{n}人中 上位 {p}%', 'soloWR' => '世界：{n}人中 {r}位', 'soloFast' => '答えるのが速すぎたので、今回は順位に入りません。1問ずつ、よく考えて答えよう。', 'rankBtn' => 'ランキング', 'soloE' => '{c}：上位 約 <b>{p}%</b>（参考）', 'soloWE' => '世界：上位 約 {p}%（参考）', 'soloPick' => 'えらぶ', 'soloRgN' => '都道府県をえらぶと、その中での順位がわかります。',
            'loadErr' => '問題を読みこめませんでした。', 'notYet' => 'まだはじめていません',
            'total' => '<b>{o}</b> / {t}問 正解', 'mastered' => '（全問正解の単元 {c} / {u}）',
            'confirm' => 'この学年の成績をすべて消しますか？',
            'hook0' => 'まだはじめていません。まずはセット1（10問）から。',
            'hookAll' => 'ぜんぶのセットで満点！いつでも復習できます。',
            'hookSome' => '{n}セット中 {d}セット満点。あと{r}セットでクリア！',
            'okWords' => array('正解！', 'よくできました！', 'すごい！', 'その調子！', 'ばっちり！'),
            'ngWords' => array('おしい！', 'つぎはできるよ！', 'がんばろう！'),
            'streak' => array('3' => '3問連続正解！', '5' => '5問連続正解！', '10' => '10問連続正解！',
                              '15' => '15問連続正解！', '20' => 'セット全問正解！'),
            'perfect' => '満点！', 'good' => 'よくできました！',
            'tier' => array('above' => '平均より上', 'sight' => '上位が見えてきた', 'class' => 'クラスで1位',
                            'grade' => '学年で1位', 'state' => '都道府県で1位',
                            'nation' => '全国1位', 'world' => '世界1位'),
            'start' => 'スタート', 'yourRank' => 'あなたの{name}レベル', 'rankOf' => '{name}レベル',
            'correct' => '問正解', 'todayPlus' => '今日 +{n}',
            'more' => 'あと <b>{n}</b>問 正解で「{t}」',
            'toGo' => '「{t}」まで あと{n}問', 'reachedBtn' => '達成！つぎの目標を見る',
            'allDone' => 'すべてのレベルを達成しました！', 'lap' => '{n}周目', 'laps' => '{n}周',
            'ranks' => 'レベル', 'moreAfter' => '「{t}」のあとにも、まだレベルがあります', 'unlocksAfter' => '「{t}」のあとに開きます', 'reached' => '達成', 'toGoShort' => 'あと{n}問', 'you' => 'あなた',
            'how' => '1周 = {name}の問題を、すべて1回ずつ正解すること（全{n}問）。単元ごとに、いまの周の数までしか数えないので、どの単元もまんべんなく練習しよう。',
            'levelUp' => 'レベルアップ！', 'keepGoing' => 'つぎの目標「{t}」へ', 'yay' => 'やったね',
            'achieved' => '目標達成！', 'ask' => 'つぎは「<b>{t}</b>」にちょうせんしますか？（{l}）',
            'goFor' => 'ちょうせん', 'later' => 'あとで', 'notStarted' => 'まだはじめていません',
    );
    $J['ko'] = array(
            'ok' => '정답!', 'ng' => '다시 생각해 봐요', 'ans' => '정답: ', 'next' => '다음 문제',
            'result' => '결과 보기', 'done' => '끝', 'practice' => '연습',
            'score' => '{n}문제 중 <b>{o}</b>문제 정답', 'best' => '최고 기록: {o} / {t}',
            'm100' => '모두 맞혔어요! 다음 회에 도전해 보세요.',
            'm80' => '조금만 더! 틀린 문제를 다시 풀어 보세요.',
            'mlow' => '위의 예제를 다시 읽고 이 회에 한 번 더 도전해 보세요.',
            'redoMiss' => '틀린 {n}문제만 다시 풀기', 'redoAll' => '처음부터 다시 풀기',
            'soloTop' => '이 회를 끝낸 {n}명 중 상위 <b>{p}%</b>예요.', 'soloFew' => '지금까지 {n}명이 이 회를 끝냈어요.', 'soloOne' => '이 회를 처음으로 끝낸 사람이에요!',
            'soloRR' => '{a}: {n}개 지역 중 <b>{k}</b>위', 'soloRRUp' => '{k2}위 {b}까지 <b>{d}</b>점 남았어요. {a}의 순위를 올려 봐요!', 'soloRRTop' => '{a}, 지금 1위예요. 1위를 지켜요!', 'soloC' => '{c}: {n}명 중 상위 <b>{p}%</b>', 'soloR' => '{c}: {n}명 중 <b>{r}등</b>', 'soloW' => '전 세계: {n}명 중 상위 {p}%', 'soloWR' => '전 세계: {n}명 중 {r}등', 'soloFast' => '너무 빨리 답해서 이번 회는 순위에 들어가지 않았어요. 한 문제씩 천천히 생각해 보세요.', 'rankBtn' => '랭킹', 'soloE' => '{c}: 약 상위 <b>{p}%</b> (참고값)', 'soloWE' => '전 세계: 약 상위 {p}% (참고값)', 'soloPick' => '선택', 'soloRgN' => '지역을 고르면 그 지역에서의 순위를 볼 수 있어요.',
            'loadErr' => '문제를 불러오지 못했습니다.', 'notYet' => '아직 시작 전',
            'total' => '<b>{o}</b> / {t}문제 정답', 'mastered' => '(모두 맞힌 단원 {c} / {u})',
            'confirm' => '이 학년에 저장된 점수를 모두 지울까요?',
            'hook0' => '아직 시작하지 않았어요. 1회(10문제)부터 시작해 보세요.',
            'hookAll' => '모든 회차 만점! 언제든지 다시 복습하세요.',
            'hookSome' => '{n}회 중 {d}회 만점. {r}회만 더 하면 끝!',
            'okWords' => array('정답!', '잘했어요!', '대단해요!', '훌륭해요!', '멋져요!'),
            'ngWords' => array('아깝다!', '다음 문제는 할 수 있어요!', '힘내요!'),
            'streak' => array('3' => '3문제 연속 정답!', '5' => '5문제 연속 정답!', '10' => '10문제 연속 정답!',
                              '15' => '15문제 연속 정답!', '20' => '한 회 모두 정답!'),
            'perfect' => '만점!', 'good' => '아주 잘했어요!',
            'tier' => array('above' => '평균 이상', 'sight' => '상위권이 눈앞', 'class' => '반에서 1등',
                            'grade' => '학년에서 1등', 'state' => '시·도에서 1등',
                            'nation' => '전국 1등', 'world' => '세계 1등'),
            'start' => '출발', 'yourRank' => '나의 {name} 등급', 'rankOf' => '{name} 등급',
            'correct' => '문제 정답', 'todayPlus' => '오늘 +{n}',
            'more' => '<b>{n}</b>문제 더 맞히면 「{t}」',
            'toGo' => '「{t}」까지 {n}문제', 'reachedBtn' => '달성! 다음 목표 보기',
            'allDone' => '모든 등급을 달성했어요!', 'lap' => '{n}바퀴', 'laps' => '{n}바퀴',
            'ranks' => '등급', 'moreAfter' => '「{t}」 다음에도 등급이 더 있어요', 'unlocksAfter' => '「{t}」 다음에 열려요', 'reached' => '달성', 'toGoShort' => '{n}문제 남음', 'you' => '나',
            'how' => '1바퀴 = {name}의 모든 문제를 한 번씩 맞히기(모두 {n}문제). 단원마다 지금 바퀴 수까지만 세니까 모든 단원을 골고루 연습하세요.',
            'levelUp' => '등급 상승!', 'keepGoing' => '다음 목표 「{t}」까지 계속', 'yay' => '좋아요',
            'achieved' => '목표 달성!', 'ask' => '다음 목표 「<b>{t}</b>」에 도전할까요? ({l})',
            'goFor' => '도전', 'later' => '나중에', 'notStarted' => '아직 시작 전',
            // 시험(수능): 시험까지의 단계
            'tierExam' => array('warm' => '몸풀기 완료', 'build' => '기초 다지기', 'track' => '순조로운 진행',
                                'strong' => '상위권 수험생', 'mock' => '모의고사 준비 완료', 'ready' => '시험 준비 완료',
                                'top' => '만점권'),
            'ex_stage' => '{m}단계 중 {n}단계', 'ex_toReady' => '「{t}」까지', 'ex_yourRank' => '{name} 준비 단계', 'ex_rankOf' => '{name}',
            'ex_ranks' => '시험까지', 'ex_levelUp' => '단계 달성!',
            'ex_allDone' => '모든 단계를 달성했어요. 시험 당일을 맞을 준비가 되었어요!',
            'ex_moreAfter' => '「{t}」 다음에도 단계가 더 있어요',
            'ex_how' => '맞힐 때마다 한 걸음씩 나아가요. 문제 유형마다 1000문제까지 세요(이 영역은 모두 {n}문제). 모든 유형을 골고루 풀어 「시험 준비 완료」까지 가세요.',
    );
    foreach (mix_texts_js() as $l => $a) if (isset($J[$l])) $J[$l] = array_merge($J[$l], $a);   // 10-question round (inc/mix_text.php)
    foreach (review_texts_js() as $l => $a) if (isset($J[$l])) $J[$l] = array_merge($J[$l], $a);   // review (inc/review_text.php)
    foreach (flash_texts_js() as $l => $a) if (isset($J[$l])) $J[$l] = array_merge($J[$l], $a);   // flashcards (inc/flash_text.php)
    // what the cube on the progress bar says before the first correct answer
    foreach (array('en' => 'Let’s go!', 'zh-TW' => '出發吧！', 'zh-CN' => '出发吧！', 'de' => 'Los geht’s!', 'tr' => 'Hadi başlayalım!',
                   'vi' => 'Bắt đầu nào!', 'th' => 'ไปกันเลย!', 'nl' => 'Daar gaan we!', 'pl' => 'Zaczynamy!', 'sv' => 'Nu kör vi!',
                   'nb' => 'Nå kjører vi!', 'da' => 'Så kører vi!', 'id' => 'Ayo mulai!', 'fr' => 'C’est parti !', 'pt-BR' => 'Vamos lá!',
                   'es' => '¡Vamos!', 'it' => 'Si parte!', 'ja' => 'さあ、行こう！', 'ko' => '출발!') as $l => $v)
        if (isset($J[$l])) $J[$l]['letsGo'] = $v;
    // the bubble on the progress bar: how many more correct answers until the next star
    foreach (array('en' => '{n} more correct for ★', 'zh-TW' => '再答對 {n} 題得 ★', 'zh-CN' => '再答对 {n} 题得 ★', 'de' => 'Noch {n} richtige bis ★',
                   'tr' => '★ için {n} doğru daha', 'vi' => 'Đúng thêm {n} câu để có ★', 'th' => 'ตอบถูกอีก {n} ข้อได้ ★', 'nl' => 'Nog {n} goed voor ★',
                   'pl' => 'Jeszcze {n} dobrze do ★', 'sv' => '{n} rätt till ★', 'nb' => '{n} riktige til ★', 'da' => '{n} rigtige til ★',
                   'id' => 'Benar {n} lagi dapat ★', 'fr' => 'Encore {n} bonnes réponses pour ★', 'pt-BR' => 'Mais {n} acertos para ★',
                   'es' => '{n} aciertos más para ★', 'it' => 'Ancora {n} giuste per ★', 'ja' => 'あと{n}問正解で★', 'ko' => '{n}문제 더 맞히면 ★') as $l => $v)
        foreach ($J as $jl => $_) if ($jl === $l || strpos($jl, $l . '-') === 0) $J[$jl]['toStar'] = $v;
    $J['en-GB'] = array_merge($J['en'], array(
        'confirm' => 'Clear all saved scores for this year?',
        'tier' => array('above' => 'Above Average', 'sight' => 'Top in Sight', 'class' => 'Top of the Class',
                        'grade' => 'Top of the Year', 'state' => 'Top in the County',
                        'nation' => 'Top in the Country', 'world' => 'Top in the World'),
    ));
    $J['en-AU'] = array_merge($J['en'], array(
        'confirm' => 'Clear all saved scores for this year?',
        'tier' => array('above' => 'Above Average', 'sight' => 'Top in Sight', 'class' => 'Top of the Class',
                        'grade' => 'Top of the Year', 'state' => 'Top in the State',
                        'nation' => 'Top in the Country', 'world' => 'Top in the World'),
    ));
    $J['en-SG'] = array_merge($J['en'], array(
        'confirm' => 'Clear all saved scores for this level?',
        'tier' => array('above' => 'Above Average', 'sight' => 'Top in Sight', 'class' => 'Top of the Class',
                        'grade' => 'Top of the Level', 'state' => 'Top of the School',
                        'nation' => 'Top in Singapore', 'world' => 'Top in the World'),
    ));
    $J['es-AR'] = array_merge($J['es'], array(
        'm100' => '¡Todo bien! Podés pasar a la siguiente serie.', 'm80' => '¡Casi! Repetí solo los ejercicios que te salieron mal.', 'mlow' => 'Volvé a leer los ejemplos de arriba y repetí esta serie.',
        'soloOne' => '¡Sos la primera persona en hacer esta serie!', 'soloRRUp' => 'Faltan <b>{d}</b> puntos para alcanzar a {b} (puesto {k2}). ¡Ayudá a {a} a subir!', 'soloRRTop' => '{a} va en primer lugar. ¡Ayudá a mantener el primer puesto!',
        'soloFast' => 'Respondiste demasiado rápido, así que esta serie no cuenta para la clasificación. Tomate tu tiempo en cada pregunta.', 'soloRgN' => 'Elegí tu provincia para ver tu posición en ella.',
        'loadErr' => 'No se pudieron cargar los ejercicios.', 'notYet' => 'Todavía no empezaste', 'confirm' => '¿Borrar todos los puntajes guardados de este grado?',
        'hook0' => 'Todavía no empezaste. Empezá por la serie 1 (10 ejercicios).', 'hookAll' => '¡Terminaste todas las series! Volvé cuando quieras para repasar.',
        'ngWords' => array('¡Casi!', '¡Vamos por la siguiente!', '¡Seguí así!'), 'allDone' => '¡Llegaste a todos los niveles!', 'you' => 'Vos',
        'how' => '1 vuelta = acertar una vez cada ejercicio de {name} ({n} respuestas). Cada tema cuenta hasta la vuelta a la que llegaste: por eso, practicá todos los temas.',
        'tier' => array('above' => 'Por encima del promedio', 'sight' => 'La cima está cerca', 'class' => 'El mejor del curso',
                        'grade' => 'El mejor del grado', 'state' => 'El mejor de la provincia',
                        'nation' => 'El mejor de la Argentina', 'world' => 'El mejor del mundo'),
        'tierExam' => array('warm' => 'Calentamiento', 'build' => 'Base sólida', 'track' => 'Vas por buen camino',
                            'strong' => 'Buena preparación', 'mock' => 'Listo para el simulacro', 'ready' => 'Listo para el examen',
                            'top' => 'Por el puntaje más alto'),
        'ex_allDone' => 'Superaste todas las etapas. ¡Estás listo para el examen!',
        'ex_how' => 'Cada respuesta correcta te hace avanzar. Cada tipo de ejercicio cuenta hasta 1000 preguntas ({n} en total en esta materia). Practicá todos los tipos para llegar a «Listo para el examen».',
    ));
    $J['es-MX'] = array_merge($J['es'], array(
        'tierExam' => array('warm' => 'Calentamiento', 'build' => 'Base sólida', 'track' => 'Vas por buen camino',
                            'strong' => 'Buena preparación', 'mock' => 'Listo para el simulacro', 'ready' => 'Listo para el examen',
                            'top' => 'Por el puntaje más alto'),
        'ex_how' => 'Cada respuesta correcta te hace avanzar. Cada tipo de ejercicio cuenta hasta 1000 preguntas ({n} en total en esta área). Practica todos los tipos para llegar a «Listo para el examen».',
        'soloC' => '{c}: en el <b>{p}%</b> mejor de {n}', 'soloE' => '{c}: aproximadamente en el <b>{p}%</b> mejor (estimación)', 'soloWE' => 'Mundo: aproximadamente en el {p}% mejor (estimación)', 'soloR' => '{c}: <b>lugar {r}</b> de {n}', 'soloW' => 'Mundo: en el {p}% mejor de {n}', 'soloWR' => 'Mundo: lugar {r} de {n}',
        'confirm' => '¿Borrar todas las puntuaciones guardadas de este grado?',
        'ngWords' => array('¡Casi!', '¡Vamos por la siguiente!', '¡Sigue así!'),
        'tier' => array('above' => 'Por encima del promedio', 'sight' => 'La cima está cerca', 'class' => 'El mejor del salón',
                        'grade' => 'El mejor del grado', 'state' => 'El mejor del estado',
                        'nation' => 'El mejor de México', 'world' => 'El mejor del mundo'),
    ));
    $J['en-CA'] = array_merge($J['en'], array(
        'tier' => array('above' => 'Above Average', 'sight' => 'Top in Sight', 'class' => 'Top of the Class',
                        'grade' => 'Top of the Grade', 'state' => 'Top in the Province',
                        'nation' => 'Top in the Country', 'world' => 'Top in the World'),
    ));
    foreach (mix_texts_js_extra() as $l => $a) if (isset($J[$l])) $J[$l] = array_merge($J[$l], $a);
    foreach (review_texts_js_extra() as $l => $a) if (isset($J[$l])) $J[$l] = array_merge($J[$l], $a);
    foreach (flash_texts_js_extra() as $l => $a) if (isset($J[$l])) $J[$l] = array_merge($J[$l], $a);
    $r = isset($J[$lang]) ? $J[$lang] : $J['en'];
    $r['nq'] = str_replace('%d', '{n}', T('total_q'));          // "{n} questions": the number of questions in the round
    $me = me_tx($lang);                                           // "my progress" (inc/me_text.php, api/me.php)
    $r['meLink'] = $me['res'];
    $r['meUrl'] = me_url($lang);
    return $r;
}

/* ---------------------------------------------------------------- layout */
/* Pages kept out of search (they stay usable): inc/noindex.json
   countries: jp (the same lessons are on eigo-duke.com). subjects: exams whose lesson text is nearly the same as another exam's
   (state tests other than CA, TX, FL, NY; QCE, WACE; copies of the German exams in other countries).
   To bring one back to search, take its line out of the file. The sitemap and tools/build_hreflang.py read the same file. */
function noindex_list() {
    static $L = null;
    if ($L === null) {
        $j = json_decode((string)@file_get_contents(__DIR__ . '/noindex.json'), true);
        $L = array('c' => array_flip(isset($j['countries']) ? $j['countries'] : array('jp')),
                   's' => array_flip(isset($j['subjects']) ? $j['subjects'] : array()));
    }
    return $L;
}
function is_noindex_path($p) {
    $s = explode('/', trim((string)$p, '/'));
    $L = noindex_list();
    return isset($L['c'][$s[0]]) || (isset($s[1]) && isset($L['s'][$s[0] . '/' . $s[1]]));
}
/* GA4 content_group = the view that drew the page (unit, grade, print, topic …),
   so quiz_start / quiz_complete can be compared with the people who opened a unit page */
function ga_group() {
    foreach (debug_backtrace(DEBUG_BACKTRACE_IGNORE_ARGS) as $f) {
        if (!empty($f['file']) && strpos($f['file'], DIRECTORY_SEPARATOR . 'views' . DIRECTORY_SEPARATOR) !== false)
            return ",{content_group:'" . preg_replace('/[^a-z]/', '', basename($f['file'], '.php')) . "'}";
    }
    return '';
}

/* Every page has a quiz and printable worksheets, so the name says both ("Quizzes & Worksheets").
   quiz_brand() puts the quiz word in front of the first worksheet word of a title (once; not when a quiz word is already there).
   Not on the printable sheet itself. */
function quiz_rules($lang) {
    static $R = array(
        'en'    => array('quiz', array('/\bWorksheets\b/' => 'Quizzes & Worksheets', '/\bworksheets\b/' => 'quizzes & worksheets',
                                       '/\bWorksheet\b/' => 'Quiz & Worksheet', '/\bworksheet\b/' => 'quiz & worksheet')),
        'de'    => array('quiz', array('/\bArbeitsblättern\b/u' => 'Quiz und Arbeitsblättern', '/(?<=-)Arbeitsblätter\b/u' => 'Quiz und -Arbeitsblätter',
                                       '/\bArbeitsblätter\b/u' => 'Quiz und Arbeitsblätter')),
        'fr'    => array('quiz', array('/\bfiches et exercices\b/u' => 'quiz, fiches et exercices', '/\btoutes les fiches\b/u' => 'tous les quiz et fiches',
                                       '/\bFiches\b/u' => 'Quiz et fiches', '/\bfiches\b/u' => 'quiz et fiches')),
        'it'    => array('quiz', array('/\bschede ed esercizi\b/u' => 'quiz, schede ed esercizi', '/\btutte le schede\b/u' => 'tutti i quiz e le schede',
                                       '/\bSchede\b/u' => 'Quiz e schede', '/\bschede\b/u' => 'quiz e schede')),
        'es'    => array('quiz', array('/\btodas las fichas\b/u' => 'todos los quiz y fichas', '/\bFichas\b/u' => 'Quiz y fichas', '/\bfichas\b/u' => 'quiz y fichas', '/\bejercicios con respuestas\b/u' => 'quiz y ejercicios con respuestas')),
        'pt'    => array('quiz', array('/\btodas as atividades\b/u' => 'todos os quiz e atividades', '/\bAtividades\b/u' => 'Quiz e atividades', '/\batividades\b/u' => 'quiz e atividades')),
        'nl'    => array('quiz', array('/\bWerkbladen\b/u' => 'Quizzen en werkbladen', '/\b(\w+)werkbladen\b/u' => '$1quizzen en -werkbladen', '/\bwerkbladen\b/u' => 'quizzen en werkbladen')),
        'pl'    => array('quiz', array('/\bKarty pracy\b/u' => 'Quizy i karty pracy', '/\bkarty pracy\b/u' => 'quizy i karty pracy', '/\bkart pracy\b/u' => 'quizów i kart pracy')),
        'sv'    => array('quiz', array('/\bArbetsblad\b/u' => 'Quiz och arbetsblad', '/\barbetsblad\b/u' => 'quiz och arbetsblad', '/\buppgifter med facit\b/u' => 'quiz och uppgifter med facit')),
        'nb'    => array('quiz', array('/\bArbeidsark\b/u' => 'Quiz og arbeidsark', '/\barbeidsark\b/u' => 'quiz og arbeidsark', '/\boppgaver med fasit\b/u' => 'quiz og oppgaver med fasit')),
        'da'    => array('quiz', array('/\bArbejdsark\b/u' => 'Quiz og arbejdsark', '/\barbejdsark\b/u' => 'quiz og arbejdsark', '/\bopgaver med facit\b/u' => 'quiz og opgaver med facit')),
        'tr'    => array('test', array('/Çalışma Kâğıtları/u' => 'Test ve Çalışma Kâğıtları', '/çalışma kâğıtları/u' => 'test ve çalışma kâğıtları', '/çalışma kağıtları/u' => 'test ve çalışma kağıtları')),
        'vi'    => array('trắc nghiệm', array('/Phiếu bài tập/u' => 'Trắc nghiệm và phiếu bài tập', '/phiếu bài tập/u' => 'trắc nghiệm và phiếu bài tập')),
        'th'    => array('แบบทดสอบ', array('/แบบฝึกหัด/u' => 'แบบทดสอบและแบบฝึกหัด', '/ใบงาน/u' => 'แบบทดสอบและใบงาน')),
        'id'    => array('kuis', array('/Lembar Kerja/u' => 'Kuis dan Lembar Kerja', '/lembar kerja/u' => 'kuis dan lembar kerja', '/Latihan Soal/u' => 'Kuis dan Latihan Soal')),
        'zh-CN' => array('测验', array('/练习题/u' => '测验与练习题')),
        'zh-TW' => array('測驗', array('/學習單/u' => '測驗與學習單', '/練習題/u' => '測驗與練習題')),
        'ko'    => array('퀴즈', array('/학습지/u' => '퀴즈와 학습지')),
        'ja'    => array('クイズ', array('/練習問題/u' => '', '/プリント/u' => 'クイズ＆プリント')),
    );
    if (isset($R[$lang])) return $R[$lang];
    $b = substr($lang, 0, 2);
    return isset($R[$b]) ? $R[$b] : null;
}
function quiz_brand($t, $lang = 'en') {
    $r = quiz_rules($lang);
    if (!$r || mb_stripos($t, $r[0]) !== false) return $t;
    foreach ($r[1] as $re => $to) {
        if (!preg_match($re, $t)) continue;
        return $to === '' ? $t : preg_replace($re, $to, $t, 1);   // '' = this title already names the quiz
    }
    return $t;
}

function page_head($o) {
    // $o: lang, title, desc, canonical(path), og_type, hreflang, alternates(hreflang => path), body_class, noindex, image(path)
    $lang = isset($o['lang']) ? $o['lang'] : 'en';
    if (empty($o['sheet'])) $o['title'] = quiz_brand($o['title'], isset($GLOBALS['UI_LANG']) ? $GLOBALS['UI_LANG'] : $lang);
    if (is_noindex_path($o['canonical'])) { $o['noindex'] = true; $o['hreflang'] = ''; }
    $can = abs_url($o['canonical']);
    if (PAGE_MAX_AGE > 0) header('Cache-Control: public, max-age=' . PAGE_MAX_AGE);
    header('Content-Type: text/html; charset=UTF-8');
    echo "<!DOCTYPE html>\n<html lang=\"" . h($lang) . "\">\n<head>\n<meta charset=\"UTF-8\">\n";
    echo "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n";
    echo '<title>' . h($o['title']) . "</title>\n";
    echo '<meta name="description" content="' . h($o['desc']) . "\">\n";
    echo '<meta name="robots" content="' . (empty($o['noindex']) ? 'index,follow,max-image-preview:large' : 'noindex,follow') . "\">\n";
    echo '<link rel="canonical" href="' . h($can) . "\">\n";
    if (!empty($o['hreflang'])) {
        echo '<link rel="alternate" hreflang="' . h($o['hreflang']) . '" href="' . h($can) . "\">\n";
    }
    if (empty($o['noindex']) && !empty($o['alternates'])) {   // language versions of one page: array(hreflang => path)
        foreach ($o['alternates'] as $hl => $ap) echo '<link rel="alternate" hreflang="' . h($hl) . '" href="' . h(abs_url($ap)) . "\">\n";
    }
    echo '<meta property="og:type" content="' . h(isset($o['og_type']) ? $o['og_type'] : 'website') . "\">\n";
    echo '<meta property="og:site_name" content="' . h(SITE_NAME) . "\">\n";
    echo '<meta property="og:title" content="' . h($o['title']) . "\">\n";
    echo '<meta property="og:description" content="' . h($o['desc']) . "\">\n";
    echo '<meta property="og:url" content="' . h($can) . "\">\n";
    if (!empty($o['image'])) {                       // preview picture (inc/preview.php)
        $img = abs_url($o['image']);
        echo '<meta property="og:image" content="' . h($img) . "\">\n";
        echo "<meta property=\"og:image:width\" content=\"1200\">\n<meta property=\"og:image:height\" content=\"630\">\n";
        echo '<meta property="og:image:alt" content="' . h($o['title']) . "\">\n";
        echo "<meta name=\"twitter:card\" content=\"summary_large_image\">\n";
        echo '<meta name="twitter:image" content="' . h($img) . "\">\n";
    } else {
        echo "<meta name=\"twitter:card\" content=\"summary\">\n";
    }
    $css = isset($o['css']) ? $o['css'] : 'ws.css';
    echo '<link rel="icon" type="image/svg+xml" href="' . url('assets/logo.svg') . "\">\n";
    echo '<link rel="stylesheet" href="' . url('assets/' . $css) . '?v=' . ASSET_VER . "\">\n";
    if (!empty($o['head'])) echo $o['head'];
    if (GA_ID) {
        echo '<script async src="https://www.googletagmanager.com/gtag/js?id=' . h(GA_ID) . "\"></script>\n";
        echo "<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','" . h(GA_ID) . "'" . ga_group() . ");</script>\n";
    }
    if (ADSENSE_CLIENT) {
        echo '<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=' . h(ADSENSE_CLIENT) . "\" crossorigin=\"anonymous\"></script>\n";
    }
    echo "</head>\n<body class=\"" . h(isset($o['body_class']) ? $o['body_class'] : 'ws-page') . "\">\n";
}

function home_link() {        // the home page in this page's language (/worksheets/?lang=de), so the breadcrumb does not switch language
    require_once __DIR__ . '/home_text.php';
    $l = isset($GLOBALS['UI_LANG']) ? $GLOBALS['UI_LANG'] : 'en';
    $ls = home_langs();
    if (!in_array($l, $ls, true)) { $b = strtolower(strtok($l, '-')); $l = in_array($b, $ls, true) ? $b : 'en'; }
    return url('') . ($l === 'en' ? '?lang=en' : '?lang=' . $l);
}

/* my progress page in this page's language (/worksheets/me/?lang=de) */
function me_url($lang = null) {
    if ($lang === null) $lang = isset($GLOBALS['UI_LANG']) ? $GLOBALS['UI_LANG'] : 'en';
    return url('me/') . ($lang === 'en' ? '' : '?lang=' . rawurlencode($lang));
}
function site_header($crumbs) {
    // $crumbs: array of [label, path] ; the last one is the current page
    $ul = isset($GLOBALS['UI_LANG']) ? $GLOBALS['UI_LANG'] : 'en';
    $me = me_tx($ul);
    echo '<header class="ws-top"><div class="ws-top-in">';
    echo '<a class="ws-brand" href="' . h(SITE_HOME) . '">' . brand_svg() . '<span>' . h(SITE_NAME) . '</span></a>';
    $ic = function ($d) { return '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="' . $d . '" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'; };
    $wl = T('worksheets');
    $ws = strpos($ul, 'en') === 0 ? 'Quizzes' : (in_array(strtok($ul, '-'), array('de', 'fr', 'es', 'it', 'pt', 'nl', 'pl', 'sv', 'nb', 'da', 'id'), true) ? 'Quiz' : $wl);
    // quizzes & worksheets: a sheet with a check; study room: people studying together; progress: a rising line
    echo '<a class="ws-top-link ws-tb" href="' . h(home_link()) . '" title="' . h($wl) . '">' . $ic('M6 3h9l4 4v14H6zM14 3v5h5M9 14l2.2 2.2L16 11.5') . '<span class="l">' . h($wl) . '</span><span class="s">' . h($ws) . '</span></a>';
    $sr = study_room($ul);
    echo '<a class="ws-top-sr ws-tb" href="' . h($sr[0]) . '" title="' . h($sr[2]) . '" aria-label="' . h($sr[2]) . '">' . $ic('M8 11a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM16.5 11a2.5 2.5 0 1 0 0-5M2.5 20c0-3.3 2.5-5.5 5.5-5.5s5.5 2.2 5.5 5.5M15.5 14.6c3 .2 6 1.9 6 5.4') . '<span class="l">' . h($sr[1]) . '</span><span class="s">' . h($sr[1]) . '</span></a>';
    echo '<a class="ws-top-me ws-tb" href="' . h(me_url($ul)) . '" title="' . h($me['link']) . '" aria-label="' . h($me['link']) . '">' . $ic('M3 20h18M4 16l5-5 4 3 7-8M15 6h5v5') . '<span class="l">' . h($me['link']) . '</span><span class="s">' . h($me['link']) . '</span></a>';
    echo "</div></header>\n";
    if ($crumbs) {
        echo '<nav class="ws-crumb" aria-label="Breadcrumb"><ol>';
        $n = count($crumbs);
        foreach ($crumbs as $i => $c) {
            if ($i === $n - 1) echo '<li aria-current="page">' . h($c[0]) . '</li>';
            else echo '<li><a href="' . ($c[1] === '' ? h(home_link()) : url($c[1])) . '">' . h($c[0]) . '</a></li>';
        }
        echo "</ol></nav>\n";
    }
}

/* Online study room (apu2.com/studyroom/): [url, short label, full name] in the page language */
function study_room($ul) {
    $m = array('ja' => array('ja', 'みんなで自習', 'オンライン自習室'), 'zh-CN' => array('zh', '一起自习', '在线自习室'), 'zh-TW' => array('tw', '一起讀書', '線上自習室'),
               'ko' => array('ko', '함께 공부', '온라인 스터디룸'), 'vi' => array('vi', 'Học cùng nhau', 'Phòng tự học online'), 'id' => array('id', 'Belajar bareng', 'Ruang belajar online'));
    // the room itself speaks these six languages and English; the button still speaks the language of the page
    $m2 = array('de' => array('Lernraum', 'Online-Lernraum'), 'fr' => array('Salle d’étude', 'Salle d’étude en ligne'), 'es' => array('Sala de estudio', 'Sala de estudio en línea'),
                'it' => array('Sala studio', 'Sala studio online'), 'pt' => array('Sala de estudo', 'Sala de estudo online'), 'nl' => array('Samen leren', 'Online studieruimte'),
                'pl' => array('Pokój nauki', 'Pokój nauki online'), 'sv' => array('Plugga ihop', 'Studierum online'), 'nb' => array('Lær sammen', 'Studierom på nett'),
                'da' => array('Lær sammen', 'Online studierum'), 'tr' => array('Çalışma odası', 'Çevrimiçi çalışma odası'), 'th' => array('อ่านด้วยกัน', 'ห้องอ่านหนังสือออนไลน์'));
    $b = strtolower(strtok($ul, '-'));
    $r = isset($m[$ul]) ? $m[$ul] : (isset($m2[$b]) ? array('en', $m2[$b][0], $m2[$b][1]) : array('en', 'Study together', 'Online study room'));
    return array('/studyroom/?hl=' . $r[0], $r[1], $r[2]);
}

function breadcrumb_ld($crumbs) {
    $items = array();
    foreach ($crumbs as $i => $c) {
        $items[] = array('@type' => 'ListItem', 'position' => $i + 1,
                         'name' => $c[0], 'item' => abs_url($c[1]));
    }
    return jsonld(array('@context' => 'https://schema.org', '@type' => 'BreadcrumbList',
                        'itemListElement' => $items));
}

function site_footer($lang = 'en', $with_js = true) {
    echo '<footer class="ws-foot"><div class="ws-foot-in">';
    echo '<p><a href="' . h(home_link()) . '">' . h(T('worksheets')) . '</a> · <a href="' . h(SITE_HOME) . '">' . h(SITE_NAME) . '</a></p>';
    echo '<p class="c">&copy; ' . date('Y') . ' ' . h(SITE_NAME) . '. ' . h(T('license')) . '</p>';
    echo "</div></footer>\n";
    if ($with_js) {
        echo '<script>window.WS_T=' . json_encode(js_text($lang), JSON_UNESCAPED_UNICODE | JSON_HEX_TAG) . ";</script>\n";
        echo '<script src="' . url('assets/ws.js') . '?v=' . ASSET_VER . "\" defer></script>\n";
    }
}

function brand_svg() {
    return '<svg class="ws-logo" viewBox="0 0 24 24" width="24" height="24" aria-hidden="true">'
         . '<path d="M12 2.5 20.2 7.2v9.6L12 21.5 3.8 16.8V7.2Z M3.8 7.2 12 11.9 20.2 7.2 M12 11.9v9.6" fill="none" stroke="#fff" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/></svg>';
}
function arrow_svg() {
    return '<svg class="ar" viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M9 5l7 7-7 7" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>';
}

/* Send the page with an ETag made from its HTML. If the browser or crawler already has this
   exact page (If-None-Match), send 304 Not Modified instead of the body. Only for 200 GET/HEAD. */
function etag_finish() {
    if (!ob_get_level()) return;
    $body = ob_get_clean();
    $m = isset($_SERVER['REQUEST_METHOD']) ? $_SERVER['REQUEST_METHOD'] : 'GET';
    if (http_response_code() === 200 && ($m === 'GET' || $m === 'HEAD') && !headers_sent()) {
        $etag = '"ws-' . md5($body) . '"';
        header('ETag: ' . $etag);
        if (isset($_SERVER['HTTP_IF_NONE_MATCH'])) {
            foreach (explode(',', $_SERVER['HTTP_IF_NONE_MATCH']) as $t) {
                // servers may add W/ or -gzip / -br when they compress the page
                $t = preg_replace('/^W\//', '', trim($t));
                $t = preg_replace('/-(gzip|br|deflate)"$/', '"', $t);
                if ($t === $etag || $t === '*') { http_response_code(304); return; }
            }
        }
    }
    echo $body;
}

function not_found() {
    http_response_code(404);
    page_head(array('title' => T('notfound') . ' | ' . SITE_NAME, 'desc' => T('notfound'),
                    'canonical' => '', 'noindex' => true));
    site_header(array());
    echo '<main class="sn-wrap"><h1>' . h(T('notfound')) . '</h1><p><a href="' . url('') . '">'
       . h(T('back_home')) . "</a></p></main>\n";
    site_footer('en', false);
    echo "</body>\n</html>";
    exit;
}

/* ---------------------------------------------------------------- data */
function get_country($c) { return q1('SELECT * FROM ws_country WHERE code=?', array($c)); }
function get_subject($c, $s) { return q1('SELECT * FROM ws_subject WHERE country=? AND slug=?', array($c, $s)); }
/* The curriculum a grade follows: usually the country's, but Korean kindergarten follows the 누리과정 */
/* the standard a subject follows when it is not the country's math standard (catalog: ws_country.standard) */
// The name of a standard without its long description ("Deutsch-Test für Zuwanderer (DTZ, A2–B1)"): for the top of a page
function std_short($s) {
    foreach (array('：', ' : ', ': ') as $sep) {
        $i = mb_strpos($s, $sep);
        if ($i !== false && $i >= 8) return mb_substr($s, 0, $i);
    }
    return $s;
}
function subject_standard($country, $subject) {
    $map = array('kr/dtz' => 'Deutsch-Test für Zuwanderer (DTZ, A2–B1): 읽기, Sprachbausteine, 문법, 어휘와 쓰기·말하기 표현을 한국어 해설로 연습하는 독일어 문제', 'kr/goethe-zertifikat-b1' => 'Goethe-Zertifikat B1: 읽기(1~5부), B1 문법과 어휘, 쓰기·말하기 표현을 한국어 해설로 연습하는 독일어 문제', 'vn/dtz' => 'Deutsch-Test für Zuwanderer (DTZ, A2–B1): bài luyện tiếng Đức có giải thích bằng tiếng Việt cho phần đọc, Sprachbausteine, ngữ pháp, từ vựng và cách diễn đạt để viết và nói', 'vn/goethe-zertifikat-b1' => 'Goethe-Zertifikat B1: bài luyện tiếng Đức có giải thích bằng tiếng Việt cho phần đọc (phần 1 đến 5), ngữ pháp và từ vựng B1 và cách diễn đạt để viết và nói', 'id/dtz' => 'Deutsch-Test für Zuwanderer (DTZ, A2–B1): latihan bahasa Jerman dengan penjelasan dalam bahasa Indonesia untuk membaca, Sprachbausteine, tata bahasa, kosakata dan ungkapan untuk menulis dan berbicara', 'id/goethe-zertifikat-b1' => 'Goethe-Zertifikat B1: latihan bahasa Jerman dengan penjelasan dalam bahasa Indonesia untuk modul membaca (bagian 1 sampai 5), tata bahasa dan kosakata B1 serta ungkapan untuk menulis dan berbicara', 'nl/dtz' => 'Deutsch-Test für Zuwanderer (DTZ, A2–B1): Duitse oefeningen met uitleg in het Nederlands voor lezen, Sprachbausteine, grammatica, woordenschat en formules voor schrijven en spreken', 'nl/goethe-zertifikat-b1' => 'Goethe-Zertifikat B1: Duitse oefeningen met uitleg in het Nederlands voor het onderdeel lezen (deel 1 tot 5), de grammatica en woordenschat van B1 en formules voor schrijven en spreken', 'br/dtz' => 'Deutsch-Test für Zuwanderer (DTZ, A2–B1): exercícios de alemão com explicações em português para leitura, Sprachbausteine, gramática, vocabulário e fórmulas para escrever e falar', 'br/goethe-zertifikat-b1' => 'Goethe-Zertifikat B1: exercícios de alemão com explicações em português para leitura, gramática, vocabulário e fórmulas para escrever e falar', 'it/dtz' => 'Deutsch-Test für Zuwanderer (DTZ, A2–B1): esercizi di tedesco con spiegazioni in italiano per la lettura, gli Sprachbausteine, la grammatica, il lessico e le formule per scrivere e parlare', 'it/goethe-zertifikat-b1' => 'Goethe-Zertifikat B1: esercizi di tedesco con spiegazioni in italiano per il modulo di lettura (parti da 1 a 5), la grammatica e il lessico del B1 e le formule per scrivere e parlare', 'fr/dtz' => 'Deutsch-Test für Zuwanderer (DTZ, A2–B1) : exercices d’allemand expliqués en français pour la lecture, les Sprachbausteine, la grammaire, le vocabulaire et les formules pour écrire et parler', 'fr/goethe-zertifikat-b1' => 'Goethe-Zertifikat B1 : exercices d’allemand expliqués en français pour le module de lecture (parties 1 à 5), la grammaire et le vocabulaire du B1 et les formules pour écrire et parler', 'es/dtz' => 'Deutsch-Test für Zuwanderer (DTZ, A2–B1): ejercicios de alemán con explicaciones en español de lectura, Sprachbausteine, gramática, vocabulario y expresiones para escribir y hablar', 'es/goethe-zertifikat-b1' => 'Goethe-Zertifikat B1: ejercicios de alemán con explicaciones en español para el módulo de lectura (partes 1 a 5), la gramática y el vocabulario de B1 y las expresiones para escribir y hablar', 'pl/dtz' => 'Deutsch-Test für Zuwanderer (DTZ, A2–B1): ćwiczenia z niemieckiego z objaśnieniami po polsku z czytania, Sprachbausteine, gramatyki, słownictwa i zwrotów do pisania i mówienia', 'pl/goethe-zertifikat-b1' => 'Goethe-Zertifikat B1: ćwiczenia z niemieckiego z objaśnieniami po polsku do modułu czytania (części 1–5), gramatyki i słownictwa B1 oraz zwrotów do pisania i mówienia', 'tr/dtz' => 'Deutsch-Test für Zuwanderer (DTZ, A2–B1): okuma, Sprachbausteine, dil bilgisi, kelime ve yazma ile konuşma kalıpları için Türkçe açıklamalı Almanca alıştırmalar', 'tr/goethe-zertifikat-b1' => 'Goethe-Zertifikat B1: okuma modülü (1–5. bölüm), B1 dil bilgisi ve kelime ile yazma ve konuşma kalıpları için Türkçe açıklamalı Almanca alıştırmalar', 'uk/dtz' => 'Deutsch-Test für Zuwanderer (DTZ, A2–B1): practice in German with English instructions and explanations for reading, Sprachbausteine, grammar, vocabulary and phrases for writing and speaking', 'uk/goethe-zertifikat-b1' => 'Goethe-Zertifikat B1: practice in German with English instructions and explanations for the reading module (parts 1 to 5), B1 grammar and vocabulary, and phrases for writing and speaking', 'us/dtz' => 'Deutsch-Test für Zuwanderer (DTZ, A2–B1): practice in German with English instructions and explanations for reading, Sprachbausteine, grammar, vocabulary and phrases for writing and speaking', 'us/goethe-zertifikat-b1' => 'Goethe-Zertifikat B1: practice in German with English instructions and explanations for the reading module (parts 1 to 5), B1 grammar and vocabulary, and phrases for writing and speaking', 'au/dtz' => 'Deutsch-Test für Zuwanderer (DTZ, A2–B1): practice in German with English instructions and explanations for reading, Sprachbausteine, grammar, vocabulary and phrases for writing and speaking', 'au/goethe-zertifikat-b1' => 'Goethe-Zertifikat B1: practice in German with English instructions and explanations for the reading module (parts 1 to 5), B1 grammar and vocabulary, and phrases for writing and speaking', 'ca-on/dtz' => 'Deutsch-Test für Zuwanderer (DTZ, A2–B1): practice in German with English instructions and explanations for reading, Sprachbausteine, grammar, vocabulary and phrases for writing and speaking', 'ca-on/goethe-zertifikat-b1' => 'Goethe-Zertifikat B1: practice in German with English instructions and explanations for the reading module (parts 1 to 5), B1 grammar and vocabulary, and phrases for writing and speaking', 'ie/dtz' => 'Deutsch-Test für Zuwanderer (DTZ, A2–B1): practice in German with English instructions and explanations for reading, Sprachbausteine, grammar, vocabulary and phrases for writing and speaking', 'ie/goethe-zertifikat-b1' => 'Goethe-Zertifikat B1: practice in German with English instructions and explanations for the reading module (parts 1 to 5), B1 grammar and vocabulary, and phrases for writing and speaking', 'nz/dtz' => 'Deutsch-Test für Zuwanderer (DTZ, A2–B1): practice in German with English instructions and explanations for reading, Sprachbausteine, grammar, vocabulary and phrases for writing and speaking', 'nz/goethe-zertifikat-b1' => 'Goethe-Zertifikat B1: practice in German with English instructions and explanations for the reading module (parts 1 to 5), B1 grammar and vocabulary, and phrases for writing and speaking', 'sg/dtz' => 'Deutsch-Test für Zuwanderer (DTZ, A2–B1): practice in German with English instructions and explanations for reading, Sprachbausteine, grammar, vocabulary and phrases for writing and speaking', 'sg/goethe-zertifikat-b1' => 'Goethe-Zertifikat B1: practice in German with English instructions and explanations for the reading module (parts 1 to 5), B1 grammar and vocabulary, and phrases for writing and speaking', 'in/dtz' => 'Deutsch-Test für Zuwanderer (DTZ, A2–B1): practice in German with English instructions and explanations for reading, Sprachbausteine, grammar, vocabulary and phrases for writing and speaking', 'in/goethe-zertifikat-b1' => 'Goethe-Zertifikat B1: practice in German with English instructions and explanations for the reading module (parts 1 to 5), B1 grammar and vocabulary, and phrases for writing and speaking', 'za/dtz' => 'Deutsch-Test für Zuwanderer (DTZ, A2–B1): practice in German with English instructions and explanations for reading, Sprachbausteine, grammar, vocabulary and phrases for writing and speaking', 'za/goethe-zertifikat-b1' => 'Goethe-Zertifikat B1: practice in German with English instructions and explanations for the reading module (parts 1 to 5), B1 grammar and vocabulary, and phrases for writing and speaking', 'ng/dtz' => 'Deutsch-Test für Zuwanderer (DTZ, A2–B1): practice in German with English instructions and explanations for reading, Sprachbausteine, grammar, vocabulary and phrases for writing and speaking', 'ng/goethe-zertifikat-b1' => 'Goethe-Zertifikat B1: practice in German with English instructions and explanations for the reading module (parts 1 to 5), B1 grammar and vocabulary, and phrases for writing and speaking', 'ph/dtz' => 'Deutsch-Test für Zuwanderer (DTZ, A2–B1): practice in German with English instructions and explanations for reading, Sprachbausteine, grammar, vocabulary and phrases for writing and speaking', 'ph/goethe-zertifikat-b1' => 'Goethe-Zertifikat B1: practice in German with English instructions and explanations for the reading module (parts 1 to 5), B1 grammar and vocabulary, and phrases for writing and speaking', 'my/dtz' => 'Deutsch-Test für Zuwanderer (DTZ, A2–B1): practice in German with English instructions and explanations for reading, Sprachbausteine, grammar, vocabulary and phrases for writing and speaking', 'my/goethe-zertifikat-b1' => 'Goethe-Zertifikat B1: practice in German with English instructions and explanations for the reading module (parts 1 to 5), B1 grammar and vocabulary, and phrases for writing and speaking', 'de/dtz' => 'Deutsch-Test für Zuwanderer (DTZ, A2–B1): Übungsaufgaben zu Lesen, Sprachbausteinen, Grammatik, Wortschatz und Redemitteln für Schreiben und Sprechen, nach dem Rahmencurriculum für Integrationskurse', 'de/goethe-zertifikat-b1' => 'Goethe-Zertifikat B1: Übungsaufgaben zum Modul Lesen (Teil 1 bis 5), zu Grammatik und Wortschatz auf B1-Niveau und zu Redemitteln für Schreiben und Sprechen', 'fr/examen-civique' => 'Examen civique (carte de résident et naturalisation) : questions d’entraînement sur les principes et valeurs de la République, le système institutionnel et politique, les droits et devoirs, l’histoire, la géographie et la culture, et la vie en société', 'es/ccse' => 'Prueba CCSE (conocimientos constitucionales y socioculturales de España, Instituto Cervantes): práctica sobre gobierno, legislación y participación, derechos y deberes, organización territorial y geografía, cultura e historia y sociedad española', 'nl/knm' => 'Examen Kennis van de Nederlandse Maatschappij (KNM) van het inburgeringsexamen: oefenvragen over staat en samenleving, geschiedenis en geografie, werk, inkomen en wonen, gezondheid, onderwijs en omgangsvormen', 'at/staatsbuergerschaftstest' => 'Staatsbürgerschaftsprüfung (Österreich): Übungsfragen zu den Grundkenntnissen der demokratischen Ordnung, der Geschichte Österreichs und der Bundesländer', 'de/einbuergerungstest' => 'Einbürgerungstest und Test „Leben in Deutschland“: Übungsfragen nach den Themen des Rahmencurriculums für den Orientierungskurs (Demokratie, Geschichte und Verantwortung, Mensch und Gesellschaft, Bundesländer)', 'my/kpp-theory-test' => 'KPP computerised theory test (JPJ) for a Class D car licence in Malaysia: practice based on the Road Transport Act 1987 and the road rules of the Road Transport Department', 'th/driving-test' => 'ข้อสอบใบขับขี่รถยนต์ภาคทฤษฎี: แนวข้อสอบตามพระราชบัญญัติจราจรทางบก พ.ศ. 2522 และพระราชบัญญัติรถยนต์ พ.ศ. 2522', 'be-vl/rijbewijs' => 'Theorie-examen rijbewijs B (België): oefenvragen volgens de wegcode (KB van 1 december 1975) en de wegverkeerswet', 'be-fr/permis-de-conduire' => 'Examen théorique du permis B (Belgique) : questions d’entraînement selon le Code de la route (AR du 1er décembre 1975) et la loi relative à la police de la circulation routière', 'at/fuehrerscheintest' => 'Theoretische Führerscheinprüfung Klasse B (Österreich): Übungsfragen nach der Straßenverkehrsordnung (StVO 1960), dem Kraftfahrgesetz (KFG 1967) und dem Führerscheingesetz (FSG)', 'ch/theoriepruefung' => 'Basistheorieprüfung Kategorie B (Schweiz): Übungsfragen nach dem Strassenverkehrsgesetz (SVG), der Verkehrsregelnverordnung (VRV) und der Signalisationsverordnung (SSV)', 'tw/driving-test' => '汽車駕照筆試（普通小型車）：依《道路交通管理處罰條例》、《道路交通安全規則》與《道路交通標誌標線號誌設置規則》編寫的練習題', 'vn/thi-lai-xe' => 'Thi lý thuyết sát hạch giấy phép lái xe hạng B: ôn luyện theo Luật Trật tự, an toàn giao thông đường bộ năm 2024 và Quy chuẩn kỹ thuật quốc gia về báo hiệu đường bộ', 'ar/examen-de-manejo' => 'Examen teórico para la Licencia Nacional de Conducir (clase B): práctica basada en la Ley Nacional de Tránsito 24.449, su reglamentación y la Ley 27.714 de alcohol cero', 'mx/examen-de-manejo' => 'Examen teórico para la licencia de manejo (automovilista): práctica basada en la Ley General de Movilidad y Seguridad Vial y en la NOM-034-SCT2-2011 de señalamiento vial', 'tr/ehliyet-sinavi' => 'Ehliyet sınavı (B sınıfı): 2918 sayılı Karayolları Trafik Kanunu ve Karayolları Trafik Yönetmeliği’ne dayalı alıştırmalar', 'id/ujian-sim' => 'Ujian teori SIM A: latihan berdasarkan UU No. 22 Tahun 2009 tentang Lalu Lintas dan Angkutan Jalan dan PM 13 Tahun 2014 tentang Rambu Lalu Lintas', 'kr/driving-test' => '운전면허 학과시험(필기): 도로교통법과 같은 법 시행령·시행규칙에 따른 연습문제', 'ng/frsc-driving-test' => 'FRSC computer-based driving test for a Nigerian driver’s licence (Class B): practice based on the Nigeria Highway Code and the National Road Traffic Regulations', 'cn/driving-test' => '机动车驾驶人科目一（小型汽车）：依据《道路交通安全法》、《道路交通安全法实施条例》和 GB 5768 编写的练习题', 'dk/teoriproeve' => 'Teoriprøven til kørekort kategori B: øvelsesspørgsmål efter færdselsloven og bekendtgørelsen om vejafmærkning', 'no/teoriprove' => 'Teoriprøven for førerkort klasse B: øvingsspørsmål etter trafikkreglene og skiltforskriften', 'se/korkortsteori' => 'Kunskapsprov för körkort B: övningsfrågor enligt trafikförordningen och vägmärkesförordningen', 'nl/theorie-examen' => 'CBR theorie-examen auto (rijbewijs B): oefenvragen gebaseerd op het Reglement verkeersregels en verkeerstekens 1990 (RVV 1990) en het BABW', 'pl/prawo-jazdy' => 'Egzamin teoretyczny na prawo jazdy kategorii B: ćwiczenia oparte na ustawie Prawo o ruchu drogowym i rozporządzeniu w sprawie znaków i sygnałów drogowych', 'br/simulado-detran' => 'Prova teórica do Detran (categoria B): prática baseada no Código de Trânsito Brasileiro, nas resoluções do CONTRAN e no Manual Brasileiro de Sinalização de Trânsito', 'es/test-dgt' => 'Examen teórico del permiso B (DGT): práctica basada en el Reglamento General de Circulación, el Catálogo oficial de señales y la Ley sobre Tráfico', 'it/quiz-patente' => 'Esame di teoria per la patente B: esercitazione basata sul Codice della strada e sul suo Regolamento di esecuzione', 'fr/code-de-la-route' => 'Code de la route (ETG, permis B) : entraînement fondé sur le Code de la route et l’arrêté sur la signalisation routière', 'ng/computer-science' => 'NERDC revised curriculum (2025): Digital Technologies, Junior and Senior Secondary School', 'za/computer-science' => 'CAPS Computer Applications Technology (CAT), Grades 10–12', 'za/coding-and-robotics' => 'DBE Coding and Robotics curriculum (Senior Phase, Grades 7–9)', 'ph/computer-science' => 'DepEd Strengthened Senior High School Curriculum: ICT Support and Computer Programming Technologies (Computer Programming – Java, Computer Systems Servicing)', 'vn/tin-hoc' => 'Chương trình môn Tin học (Chương trình GDPT 2018)', 'th/computing' => 'หลักสูตรแกนกลางการศึกษาขั้นพื้นฐาน พ.ศ. 2551 (ฉบับปรับปรุง พ.ศ. 2560) สาระที่ 4 เทคโนโลยี มาตรฐาน ว 4.2 (วิทยาการคำนวณ)', 'sg/computer-science' => 'SEAB GCE O-Level Computing (Syllabus 7155)', 'se/programmering' => 'Lgr22 (kursplanerna i matematik och teknik, årskurs 7–9) och Gy25 (ämnet programmering)', 'be-vl/informatica' => 'Eindtermen digitale competentie en mediawijsheid, eerste en tweede graad secundair onderwijs (Vlaanderen)', 'be-fr/informatique' => 'Informatique au secondaire supérieur, dans le prolongement du référentiel FMTTN du tronc commun (Fédération Wallonie-Bruxelles)', 'tw/informatics' => '十二年國民基本教育課程綱要 科技領域：資訊科技', 'cn/informatics' => '义务教育信息科技课程标准（2022年版）和普通高中信息技术课程标准（2017年版2020年修订）', 'pl/informatyka' => 'Podstawa programowa kształcenia ogólnego: informatyka (szkoła podstawowa, klasy IV–VIII, i liceum, zakres podstawowy, klasy 1–3)', 'nl/informatica' => 'Conceptkerndoelen digitale geletterdheid (SLO) en examenprogramma informatica havo/vwo', 'ch/informatik' => 'Lehrplan 21 (Modullehrplan Medien und Informatik) und Rahmenlehrplan Gymnasiale Maturitätsschulen (EDK 2024)', 'tr/bilisim' => 'Türkiye Yüzyılı Maarif Modeli Bilişim Teknolojileri ve Yazılım Dersi Öğretim Programı (5 ve 6. Sınıflar) ve seçmeli 7 ve 8. sınıf dersi', 'id/informatika' => 'Capaian Pembelajaran Informatika Kurikulum Merdeka (Fase D dan Fase E)', 'ar/educacion-digital' => 'NAP de Educación Digital, Programación y Robótica (Res. CFE 343/18)', 'mx/cultura-digital' => 'MCCEMS: Cultura Digital I, II y III (progresiones de aprendizaje, SEP 2023)', 'es/tecnologia-y-digitalizacion' => 'Saberes básicos de la LOMLOE (Real Decreto 217/2022): Tecnología y Digitalización (1.º a 3.º de ESO) y Digitalización (4.º de ESO)', 'kr/informatics' => '2022 개정 정보과 교육과정과 실과(디지털 사회와 인공지능) 교육과정', 'au/digital-technologies' => 'Australian Curriculum v9.0: Technologies (Digital Technologies F–10)', 'ca-on/computer-science' => 'The Ontario Curriculum: Computer Studies (ICD2O, 2022; ICS3U and ICS4U, 2008)', 'br/computacao' => 'BNCC Computação (complemento à BNCC: Parecer CNE/CEB nº 2/2022 e Resolução CNE/CEB nº 1/2022)', 'it/informatica' => 'Indicazioni nazionali per i licei (DM 211/2010): informatica nel liceo scientifico, opzione scienze applicate', 'fr/informatique' => 'Programmes de SNT (seconde) et de la spécialité NSI (première et terminale)', 'in/computer-science' => 'CBSE Computer Science (083) syllabus, Senior Secondary 2025-26', 'my/science' => 'KSSR Science (Revised 2017) and KSSM Science, Physics, Chemistry and Biology', 'my/english' => 'KSSR and KSSM English Language (CEFR-aligned) and MUET', 'my/computer-science' => 'KSSM Asas Sains Komputer (Form 1–3) and KSSM Computer Science (Form 4 and Form 5)', 'nz/science' => 'The New Zealand Curriculum: Science (Years 1–10) and NCEA Science, Biology, Chemistry, Physics and Earth and Space Science', 'nz/english' => 'The New Zealand Curriculum: English (2025) and NCEA English', 'nz/digital-technologies' => 'The New Zealand Curriculum: Technology (digital technologies) and NCEA Digital Technologies', 'ie/science' => 'NCCA: Primary STEM Education Specification (2025), Junior Cycle Science and Leaving Certificate Biology, Chemistry and Physics', 'ie/english' => 'NCCA: Primary Language Curriculum (English) and Junior Cycle English specification', 'ie/computing' => 'NCCA: Junior Cycle Coding short course and Leaving Certificate Computer Science specification', 'at/informatik' => 'Lehrplan der Mittelschule und der AHS-Unterstufe (Digitale Grundbildung) und Lehrplan der AHS-Oberstufe (Informatik)', 'es/lengua' => 'Saberes básicos de la LOMLOE: Lengua Castellana y Literatura (RD 157/2022, RD 217/2022 y RD 243/2022)', 'ar/lengua' => 'Núcleos de Aprendizajes Prioritarios (NAP) de Lengua y de Lengua y Literatura', 'mx/espanol' => 'Nueva Escuela Mexicana: campo formativo Lenguajes (Español, Programas sintéticos 2024) y MCCEMS: Lengua y Comunicación', 'it/italiano' => 'Indicazioni nazionali per il curricolo (italiano) e Indicazioni nazionali per i licei (lingua e letteratura italiana, DM 211/2010)', 'cn/yuwen' => '义务教育语文课程标准（2022年版）', 'tw/guoyu' => '十二年國民基本教育課程綱要 語文領域—國語文', 'kr/korean' => '2022 개정 국어과 교육과정', 'be-vl/nederlands' => 'Minimumdoelen Nederlands (basisonderwijs) en eindtermen Nederlands (eerste en tweede graad secundair onderwijs, Vlaanderen)', 'se/svenska' => 'Lgr22: kursplanen i svenska (årskurs 1–9)', 'no/norsk' => 'LK20: Læreplan i norsk (NOR01-07)', 'my/bahasa-melayu' => 'DSKP KSSR dan KSSM Bahasa Melayu', 'dk/dansk' => 'Fagplan for dansk (folkeskolen, 1.–9. klasse)', 'vn/tieng-viet' => 'Chương trình môn Ngữ văn (Chương trình GDPT 2018)', 'th/phasa-thai' => 'หลักสูตรแกนกลางการศึกษาขั้นพื้นฐาน พ.ศ. 2551 (ฉบับปรับปรุง พ.ศ. 2560) กลุ่มสาระการเรียนรู้ภาษาไทย', 'pl/polski' => 'Podstawa programowa kształcenia ogólnego: edukacja polonistyczna (klasy I–III) i język polski (klasy IV–VIII)', 'tr/turkce' => 'Türkiye Yüzyılı Maarif Modeli Türkçe Dersi Öğretim Programı (1–8. sınıf)', 'id/bahasa-indonesia' => 'Capaian Pembelajaran Bahasa Indonesia Kurikulum Merdeka (Fase A–D)', 'nl/nederlands' => 'Kerndoelen Nederlands voor het primair onderwijs en conceptkerndoelen Nederlands voor de onderbouw vo (SLO)', 'be-fr/francais' => 'Référentiel de français et de langues anciennes du tronc commun et compétences terminales en français (Fédération Wallonie-Bruxelles)', 'at/deutsch' => 'Lehrplan der Volksschule, Lehrplan der Mittelschule und der AHS-Unterstufe und Lehrplan der AHS-Oberstufe (Deutsch)', 'ch/deutsch' => 'Lehrplan 21 (Deutsch) und Rahmenlehrplan Gymnasiale Maturitätsschulen (EDK 2024)', 'br/portugues' => 'BNCC: Língua Portuguesa (Ensino Fundamental) e Linguagens e suas Tecnologias – Língua Portuguesa (Ensino Médio)', 'fr/francais' => 'Programmes de français (cycles 2 et 3, 2024–2025 ; cycle 4, 2026) et programmes de français de seconde et de première (lycée général et technologique)', 'de/deutsch' => 'Bildungsstandards im Fach Deutsch (KMK: Primarbereich, Erster und Mittlerer Schulabschluss, Allgemeine Hochschulreife)', 'de/informatik' => 'Bildungsstandards Informatik der Gesellschaft für Informatik (Sekundarstufe I und II)', 'uk/computing' => 'National Curriculum in England: computing programmes of study (Key Stages 1–3), GCSE and A level Computer Science subject content', 'us/computer-science' => 'CSTA K–12 Computer Science Standards (2017), AP Computer Science Principles and AP Computer Science A', 'ca-bc/computer-science' => "BC's Curriculum: Applied Design, Skills, and Technologies (Grades 6–9), Computer Studies 10, Computer Science 11 and 12, and Computer Programming 11 and 12", 'us-tx/computer-science' => 'Texas Essential Knowledge and Skills (TEKS) for Technology Applications (K–8) and high school computer science', 'se/english' => 'Lgr22: kursplanen i engelska, och Gy25: ämnesplanen i engelska', 'pl/english' => 'Podstawa programowa kształcenia ogólnego: język obcy nowożytny (szkoła podstawowa i liceum)', 'nl/english' => 'Kerndoelen moderne vreemde talen (SLO 2025) en examenprogramma Engelse taal en cultuur havo/vwo', 'be-fr/english' => 'Référentiel de langues modernes du tronc commun et compétences terminales en langues modernes (humanités générales et technologiques)', 'ch/english' => 'Lehrplan 21 (Englisch) und Rahmenlehrplan Gymnasiale Maturitätsschulen (EDK 2024)', 'ar/english' => 'Núcleos de Aprendizajes Prioritarios (NAP) de Lenguas Extranjeras (Res. CFE 181/12)', 'es/english' => 'Saberes básicos de la LOMLOE: Lengua Extranjera (RD 157/2022, RD 217/2022 y RD 243/2022)', 'tr/english' => 'Türkiye Yüzyılı Maarif Modeli İngilizce Dersi Öğretim Programı', 'us/science' => 'Next Generation Science Standards', 'us/social-studies' => 'C3 Framework for Social Studies State Standards (NCSS 2013)', 'uk/history' => 'National Curriculum in England: history programmes of study (Key Stages 2 and 3)', 'uk/geography' => 'National Curriculum in England: geography programmes of study (Key Stages 2 and 3)', 'us/ela' => 'Common Core State Standards for English Language Arts & Literacy', 'us-tx/ela' => 'Texas Essential Knowledge and Skills (TEKS) for English Language Arts and Reading', 'uk/english' => 'National Curriculum in England: English programmes of study (Key Stages 1–3), English grammar, punctuation and spelling (Appendices 1 and 2) and GCSE English Language subject content', 'au/english' => 'Australian Curriculum v9.0: English (Foundation to Year 10) and Senior Secondary English', 'sg/english' => 'MOE English Language Syllabus 2020 (Primary and Secondary) and H1 General Paper (8881)', 'ph/english' => 'DepEd MATATAG English Curriculum (Grades 2–10) and Strengthened Senior High School Curriculum: Effective Communication (Grade 11)', 'za/english' => 'CAPS English Home Language (Grades R–12)', 'ng/english' => 'NERDC English Studies (Kindergarten to JSS 3) and Senior Secondary English Language (WAEC/NECO)', 'in/english' => 'NCERT English (NCF-SE 2023) for Classes 1–8, CBSE English Language and Literature (184) for Classes 9–10 and CBSE English Core (301) for Classes 11–12', 'ca-on/language' => 'The Ontario Curriculum, Grades 1–8: Language (2023)', 'ca-on/english' => 'The Ontario Curriculum: English (ENG1W, ENG2D, ENG3U and ENG4U)', 'ca-bc/english-language-arts' => "BC's Curriculum: English Language Arts (Kindergarten to Grade 12)", 'us-tx/science' => 'Texas Essential Knowledge and Skills (TEKS) for Science', 'ch/science' => 'Lehrplan 21 (NMG, Natur und Technik) und Rahmenlehrplan Gymnasiale Maturitätsschulen (EDK 2024)', 'in/science' => 'CBSE Science syllabus (NCERT)', 'au/science' => 'Australian Curriculum v9.0: Science and Senior Secondary Science', 'ca-on/science' => 'Ontario Science and Technology Curriculum (2022)', 'ca-bc/science' => "BC's Curriculum: Science (K–10) and Grade 11–12 science courses", 'sg/science' => 'MOE Primary Science (2023), Lower Secondary Science (2021) and O-Level Physics, Chemistry and Biology (2023) syllabuses', 'za/science' => 'CAPS Natural Sciences and Technology, Natural Sciences, Physical Sciences and Life Sciences', 'ph/science' => 'DepEd MATATAG Science Curriculum (Grades 3–10) and Strengthened Senior High School Curriculum', 'ng/science' => 'NERDC Basic Education Curriculum (Basic Science, Basic Science and Technology, Intermediate Science) and Senior Secondary Biology, Chemistry and Physics', 'tw/science' => '十二年國教課綱 自然科學領域', 'kr/science' => '2022 개정 과학과 교육과정', 'id/science' => 'Capaian Pembelajaran IPAS, IPA, Fisika, Kimia, dan Biologi Kurikulum Merdeka', 'at/science' => 'Lehrplan der Volksschule (Sachunterricht), Lehrplan der Mittelschule und der AHS-Unterstufe (Biologie und Umweltbildung, Physik, Chemie) und Lehrplan der AHS-Oberstufe', 'de/science' => 'Perspektivrahmen Sachunterricht (GDSU) und Bildungsstandards Biologie, Chemie und Physik (KMK, Mittlerer Schulabschluss und Allgemeine Hochschulreife)', 'at/english' => 'Lehrplan der Volksschule (Lebende Fremdsprache Englisch), Lehrplan der Mittelschule und der AHS-Unterstufe (Englisch) und Lehrplan der AHS-Oberstufe (Englisch, standardisierte Reifeprüfung)', 'de/english' => 'Bildungsstandards für die erste Fremdsprache Englisch (KMK 2023), für die Allgemeine Hochschulreife (KMK 2012) und Lehrpläne Englisch für die Grundschule', 'fr/english' => 'Programmes de langues vivantes étrangères (école élémentaire 2026, collège et lycée 2025)', 'fr/science' => 'Programmes de sciences et technologie (cycles 2 et 3, 2026), de physique-chimie et de SVT (cycle 4 et lycée)', 'es/science' => 'Saberes básicos de la LOMLOE: Conocimiento del Medio (RD 157/2022), Biología y Geología y Física y Química (RD 217/2022) y materias de ciencias de Bachillerato (RD 243/2022)', 'mx/science' => 'Nueva Escuela Mexicana: Saberes y Pensamiento Científico (Programas sintéticos 2024) y MCCEMS: Ciencias Naturales, Experimentales y Tecnología', 'cn/english' => '义务教育英语课程标准（2022年版）和普通高中英语课程标准（2017年版2020年修订）', 'kr/english' => '2022 개정 영어과 교육과정', 'tw/english' => '十二年國民基本教育課程綱要 語文領域—英語文', 'vn/english' => 'Chương trình môn Tiếng Anh (Chương trình GDPT 2018)', 'mx/english' => 'Nueva Escuela Mexicana: Programa sintético, campo formativo Lenguajes (inglés) y MCCEMS (inglés)', 'br/english' => 'BNCC: Língua Inglesa (Ensino Fundamental – Anos Finais) e Linguagens e suas Tecnologias (Ensino Médio)', 'id/english' => 'Capaian Pembelajaran Bahasa Inggris Kurikulum Merdeka', 'th/english' => 'หลักสูตรแกนกลางการศึกษาขั้นพื้นฐาน พ.ศ. 2551 (ฉบับปรับปรุง พ.ศ. 2560) กลุ่มสาระการเรียนรู้ภาษาต่างประเทศ (ภาษาอังกฤษ)', 'it/english' => 'Indicazioni nazionali per il curricolo (lingua inglese, 2012) e Indicazioni nazionali per i licei (lingua e cultura straniera, DM 211/2010)', 'it/science' => 'Indicazioni nazionali per il curricolo (scienze, 2012) e Indicazioni nazionali per i licei (fisica e scienze naturali, DM 211/2010)', 'br/science' => 'BNCC: Ciências (Ensino Fundamental) e Ciências da Natureza e suas Tecnologias (Ensino Médio)', 'se/science' => 'Lgr22: kursplanerna i biologi, fysik och kemi, och Gy25: ämnesplanerna i biologi, fysik och kemi', 'cn/science' => '义务教育科学、物理、化学、生物学、地理课程标准（2022年版）和普通高中课程标准（2017年版2020年修订）', 'vn/science' => 'Chương trình GDPT 2018: Tự nhiên và Xã hội, Khoa học, Khoa học tự nhiên, Vật lí, Hóa học, Sinh học', 'tr/science' => 'Türkiye Yüzyılı Maarif Modeli: Fen Bilimleri, Fizik, Kimya ve Biyoloji Dersi Öğretim Programları', 'be-vl/science' => 'Minimumdoelen wetenschap en techniek (basisonderwijs) en eindtermen natuurwetenschappen, biologie, fysica en chemie (secundair onderwijs)', 'be-vl/english' => 'Eindtermen Engels voor de eerste, tweede en derde graad van het secundair onderwijs (Vlaanderen)', 'be-fr/science' => 'Référentiel de sciences du tronc commun et compétences terminales en sciences (humanités générales et technologiques)', 'nl/science' => 'Kerndoelen natuur en techniek voor het primair onderwijs en conceptkerndoelen mens en natuur voor de onderbouw vo (SLO)', 'pl/science' => 'Podstawa programowa', 'th/science' => 'หลักสูตรแกนกลางการศึกษาขั้นพื้นฐาน พ.ศ. 2551 (ฉบับปรับปรุง พ.ศ. 2560) กลุ่มสาระการเรียนรู้วิทยาศาสตร์และเทคโนโลยี', 'ar/science' => 'Núcleos de Aprendizajes Prioritarios (NAP) de Ciencias Naturales', 'jp/science' => '学習指導要領（理科）', 'jp/math' => '学習指導要領（算数・数学）', 'jp/social' => '学習指導要領（社会）', 'jp/health' => '学習指導要領（保健）', 'jp/japanese' => '学習指導要領（国語）', 'jp/home' => '学習指導要領（家庭）', 'jp/english' => '学習指導要領（外国語活動・外国語）', 'uk/11-plus' => '11+ grammar school entrance tests (England): practice in the style of the published test formats', 'uk/ks2-sats' => 'Key stage 2 national curriculum tests (SATs) in England: practice in the style of the STA test frameworks', 'sg/psle' => 'PSLE (Primary School Leaving Examination, SEAB): practice in the style of the Mathematics, Science and English Language papers, following the MOE primary syllabuses', 'sg/o-level' => 'Singapore-Cambridge GCE O-Level (SEAB): practice in the style of the exam papers, following the O-Level syllabuses', 'au/hsc' => 'HSC (Higher School Certificate, NSW): practice in the style of the HSC exams for Mathematics Standard 2, Advanced, Extension 1 and Extension 2, Biology, Chemistry, Physics and Earth and Environmental Science, following the NESA Stage 6 syllabuses', 'us/fast' => 'Florida Assessment of Student Thinking (FAST) and Statewide Science Assessment: practice in the style of the Grades 3–8 Mathematics, Grades 3–10 ELA Reading and Grade 5 and 8 Science tests, following Florida\'s B.E.S.T. Standards and the Next Generation Sunshine State Standards', 'us/florida-eoc' => 'Florida end-of-course (EOC) assessments: practice in the style of the Algebra 1, Geometry, Biology 1, Civics and U.S. History EOCs, following Florida\'s B.E.S.T. Standards and the Next Generation Sunshine State Standards', 'us/caaspp' => 'California Assessment of Student Performance and Progress (CAASPP): practice in the style of the Smarter Balanced Mathematics and English Language Arts/Literacy tests (Grades 3–8 and 11) and the California Science Test (CAST), following the California Common Core State Standards and the California Next Generation Science Standards', 'us/pssa' => 'Pennsylvania System of School Assessment (PSSA): practice in the style of the Grades 3–8 English Language Arts and Mathematics tests and the Grade 4 and 8 Science tests, following the Pennsylvania Core Standards and the Pennsylvania STEELS standards', 'us/m-step' => 'Michigan Student Test of Educational Progress (M-STEP): practice in the style of the English Language Arts and Mathematics tests (Grades 3–8), the Grade 5, 8 and 11 Science tests and the Grade 8 and 11 Social Studies tests, following the Michigan K-12 Standards', 'us/njsla' => 'New Jersey Student Learning Assessments (NJSLA)', 'us/iar-isa' => 'Illinois Assessment of Readiness (IAR) and Illinois Science Assessment (ISA)', 'us/mcas' => 'Massachusetts Comprehensive Assessment System (MCAS)', 'us/tcap' => 'Tennessee Comprehensive Assessment Program (TCAP)', 'us/ilearn' => 'Indiana Learning Evaluation and Assessment Readiness Network (ILEARN)', 'us/aasa-azsci' => 'Arizona’s Academic Standards Assessment (AASA) and Arizona Science Test (AzSCI)', 'us/cmas' => 'Colorado Measures of Academic Success (CMAS)', 'us/sba-wcas' => 'Smarter Balanced Assessment (SBA) and Washington Comprehensive Assessment of Science (WCAS)', 'us/mcap' => 'Maryland Comprehensive Assessment Program (MCAP) and Maryland Integrated Science Assessment (MISA)', 'us/missouri-map' => 'Missouri Assessment Program (MAP)', 'us/wisconsin-forward' => 'Wisconsin Forward Exam', 'us/mca' => 'Minnesota Comprehensive Assessments (MCA)', 'us/sc-ready' => 'SC READY, SCPASS and the End-of-Course Examination Program (EOCEP)', 'us/acap' => 'Alabama Comprehensive Assessment Program (ACAP)', 'us/leap' => 'Louisiana Educational Assessment Program (LEAP 2025)', 'us/ksa' => 'Kentucky Summative Assessment (KSA)', 'us/ostp' => 'Oklahoma School Testing Program (OSTP)', 'us/osas' => 'Oregon Statewide Assessment System (OSAS)', 'us/rise' => 'Utah RISE (Readiness Improvement Success Empowerment)', 'us/isasp' => 'Iowa Statewide Assessment of Student Progress (ISASP)', 'us/kap' => 'Kansas Assessment Program (KAP)', 'us/nevada-sbac' => 'Nevada Smarter Balanced Assessment (SBAC) and Nevada Science Assessment', 'us/atlas' => 'Arkansas Teaching and Learning Assessment System (ATLAS)', 'us/maap' => 'Mississippi Academic Assessment Program (MAAP)', 'us/connecticut-sbac' => 'Connecticut Smarter Balanced Assessment and Connecticut NGSS Science Assessment', 'us/nscas' => 'Nebraska Student-Centered Assessment System (NSCAS)', 'us/nm-mssa' => 'New Mexico Measures of Student Success and Achievement (NM-MSSA) and NM-ASR', 'us/isat' => 'Idaho Standards Achievement Test (ISAT)', 'us/dessa' => 'Delaware System of Student Assessments (DeSSA)', 'us/hsa' => 'Hawaii Statewide Assessment (HSA)', 'us/wvgsa' => 'West Virginia General Summative Assessment (WVGSA)', 'us/nh-sas' => 'New Hampshire Statewide Assessment System (NH SAS)', 'us/mea' => 'Maine Educational Assessment (MEA)', 'us/vtcap' => 'Vermont Comprehensive Assessment Program (VTCAP)', 'us/ricas' => 'Rhode Island Comprehensive Assessment System (RICAS) and Rhode Island Science Assessment', 'us/montana-mast' => 'Montana Aligned to Standards Through-Year (MAST) and Montana Science Assessment', 'us/ndsa' => 'North Dakota State Assessment (NDSA)', 'us/map-growth' => 'NWEA MAP Growth (Math and Reading, Kindergarten–Grade 8)', 'us/i-ready' => 'i-Ready Diagnostic (Math and Reading, Kindergarten–Grade 8)', 'us/psat' => 'PSAT/NMSQT (College Board)', 'us/isee' => 'ISEE (Independent School Entrance Exam, ERB)', 'us/ssat' => 'SSAT (Secondary School Admission Test)', 'us/hspt' => 'HSPT (High School Placement Test, Scholastic Testing Service)', 'us/sd-saa' => 'South Dakota Smarter Balanced Assessment and South Dakota Science Assessment', 'us/wy-topp' => 'Wyoming Test of Proficiency and Progress (WY-TOPP)', 'us/ak-star' => 'Alaska System of Academic Readiness (AK STAR) and Alaska Science Assessment', 'us/dc-cape' => 'DC Comprehensive Assessment of Readiness for Excellence (DC CAPE) and DC Science Assessment', 'us/virginia-sol' => 'Virginia Standards of Learning (SOL) tests: practice in the style of the Reading and Mathematics tests (Grades 3–8), the Grade 5 and 8 Science tests and the end-of-course tests in Algebra I, Geometry, Algebra II, Reading, Earth Science, Biology, Chemistry, Virginia and United States History, and World History and Geography II', 'us/ohio-state-tests' => 'Ohio’s State Tests: practice in the style of the English Language Arts and Mathematics tests (Grades 3–8), the Grade 5 and 8 Science tests and the end-of-course tests in Algebra I, Geometry, English Language Arts II, Biology, American History and American Government, following Ohio’s Learning Standards', 'us/nc-eog-eoc' => 'North Carolina EOG and EOC tests: practice in the style of the End-of-Grade Reading and Mathematics tests (Grades 3–8), the Grade 5 and 8 Science tests and the End-of-Course tests in NC Math 1, NC Math 3, English II and Biology, following the North Carolina Standard Course of Study', 'us/georgia-milestones' => 'Georgia Milestones Assessment System: practice in the style of the End-of-Grade ELA and Mathematics tests (Grades 3–8), the Grade 5 and 8 Science tests and the End-of-Course tests in Algebra: Concepts and Connections, American Literature and Composition, Biology and United States History, following the Georgia K-12 Standards and the Georgia Standards of Excellence', 'us/keystone-exams' => 'Pennsylvania Keystone Exams: practice in the style of the Algebra I, Biology and Literature end-of-course exams, following the Keystone Assessment Anchors and Eligible Content', 'us/regents' => 'New York State Regents Examinations: practice in the style of the Algebra I, Geometry, Algebra II, Life Science: Biology, Earth and Space Sciences, Chemistry, Physics, U.S. History and Government, Global History and Geography II and English Language Arts exams, following the New York State Learning Standards', 'us-tx/staar' => 'State of Texas Assessments of Academic Readiness (STAAR): practice in the style of the Grades 3–8 Mathematics and Reading Language Arts tests, Grade 5 and 8 Science, Grade 8 Social Studies and the Algebra I, English I, English II, Biology and U.S. History end-of-course assessments, following the TEKS', 'ca-ab/pat' => 'Alberta Provincial Achievement Tests (PAT): practice in the style of the Grade 6 and Grade 9 Mathematics, English Language Arts, Science and Social Studies tests, following the Alberta curriculum', 'ca-ab/diploma-exams' => 'Alberta Diploma Examinations: practice in the style of the Mathematics 30-1 and 30-2, English Language Arts 30-1 and 30-2 (reading), Biology 30, Chemistry 30, Physics 30, Science 30 and Social Studies 30-1 and 30-2 exams, following the Alberta Programs of Study', 'ca-bc/fsa' => 'BC Foundation Skills Assessment (FSA): practice in the style of the Grade 4 and Grade 7 Reading, Writing and Numeracy components, following BC\'s Curriculum', 'ca-bc/graduation-assessments' => 'BC graduation assessments: practice in the style of the Graduation Numeracy Assessment and the Graduation Literacy Assessments 10 and 12', 'ca-on/eqao' => 'EQAO provincial assessments (Ontario): practice in the style of the Grade 3 and Grade 6 Reading, Writing and Mathematics assessments, the Grade 9 Assessment of Mathematics and the OSSLT, following the Ontario curriculum', 'au/qce' => 'QCE (Queensland Certificate of Education): practice in the style of the external assessments for General Mathematics, Mathematical Methods, Specialist Mathematics, Biology, Chemistry, Physics and Earth and Environmental Science, following the QCAA syllabuses', 'au/wace' => 'WACE (Western Australian Certificate of Education): practice in the style of the ATAR exams for Mathematics Applications, Mathematics Methods, Mathematics Specialist, Biology, Chemistry, Physics and Earth and Environmental Science, following the SCSA syllabuses', 'au/vce' => 'VCE (Victorian Certificate of Education): practice in the style of the VCE exams for General Mathematics, Mathematical Methods, Specialist Mathematics, Biology, Chemistry and Physics, following the VCAA study designs', 'uk/a-level' => 'A level (England): practice in the style of the exam papers for Mathematics, Biology, Chemistry, Physics and Computer Science, following the DfE GCE AS and A level subject content', 'uk/gcse' => 'GCSE (England): practice in the style of the exam papers for Mathematics, Biology, Chemistry, Physics, English Language and Computer Science, following the DfE subject content', 'us/sat' => 'Digital SAT (College Board): practice in the style of the SAT Suite skills and domains', 'us/ap' => 'AP courses (College Board): practice in the style of the AP exams, following each Course and Exam Description', 'us/ged' => 'The GED test (GED Testing Service): practice in the style of the four subject tests, following the assessment targets', 'uk/theory-test' => 'The car driving theory test in Great Britain: practice based on The Highway Code', 'ca-on/canadian-citizenship-test' => 'The Canadian citizenship test: practice based on the topics of the official study guide Discover Canada: The Rights and Responsibilities of Citizenship', 'au/australian-citizenship-test' => 'The Australian citizenship test: practice based on the topics of the official book Australian Citizenship: Our Common Bond', 'uk/life-in-the-uk-test' => 'The Life in the UK test for settlement and British citizenship: practice based on the topics of the official handbook Life in the United Kingdom: A Guide for New Residents', 'ca-on/g1-test' => 'The Ontario G1 knowledge test: practice based on the Official MTO Driver’s Handbook', 'au/dkt' => 'The Driver Knowledge Test (DKT): practice based on the NSW Road User Handbook and the Australian Road Rules', 'in/ll-test' => 'The learner’s licence (LL) test: practice based on the Motor Vehicles Act, 1988, its road signs and the Motor Vehicles (Driving) Regulations, 2017', 'nz/road-code-test' => 'The car learner licence theory test in New Zealand: practice based on the official New Zealand Road Code', 'za/learners-licence-test' => 'The K53 learner’s licence test in South Africa: practice based on the National Road Traffic Act, 1996, its Regulations and the SADC Road Traffic Signs Manual', 'ie/driver-theory-test' => 'The car (BW) Driver Theory Test in Ireland: practice based on the Rules of the Road from the Road Safety Authority', 'de/fuehrerschein' => 'Theoretische Fahrerlaubnisprüfung Klasse B: eigene Übungsfragen nach StVO und FeV', 'sg/btt' => 'The Basic Theory Test (BTT) in Singapore: practice based on The Highway Code and the official BTT handbook of the Singapore Traffic Police', 'ph/lto-exam' => 'The LTO written exam: practice based on RA 4136, the Land Transportation and Traffic Code, and the DPWH road signs', 'ca-bc/knowledge-test' => 'The ICBC knowledge test in British Columbia: practice based on Learn to Drive Smart', 'us/dmv' => 'The DMV written knowledge (permit) test: practice following the rules found in every state driver handbook', 'us/asvab' => 'The ASVAB (Armed Services Vocational Aptitude Battery): practice in the style of the eight subtests', 'us/citizenship-test' => 'Civics test of the U.S. naturalization interview (USCIS study materials)', 'us/comptia' => 'CompTIA exam objectives: A+ (220-1201 and 220-1202), Network+ (N10-009) and Security+ (SY0-701)', 'us/spanish' => 'ACTFL World-Readiness Standards for Learning Languages', 'uk/spanish' => 'National Curriculum in England: languages programme of study (Key Stage 3) and GCSE Spanish subject content (DfE)', 'us/french' => 'ACTFL World-Readiness Standards for Learning Languages', 'uk/french' => 'National Curriculum in England: languages programme of study (Key Stage 3) and GCSE French subject content (DfE)', 'us/german' => 'ACTFL World-Readiness Standards for Learning Languages', 'uk/german' => 'National Curriculum in England: languages programme of study (Key Stage 3) and GCSE German subject content (DfE)', 'us/act' => 'The ACT (enhanced ACT, from 2025): practice in the style of the English, Math, Reading and Science tests', 'au/naplan' => 'NAPLAN (National Assessment Program – Literacy and Numeracy), Years 3, 5, 7 and 9: practice in the style of the Numeracy, Reading and Conventions of Language tests', 'in/jee-main' => 'JEE Main (National Testing Agency): practice for every unit of the Physics, Chemistry and Mathematics syllabus', 'in/neet' => 'NEET (UG) (National Testing Agency): practice for every unit of the Physics, Chemistry and Biology syllabus', 'in/cbse-class-10' => 'CBSE Class 10 board examination (2025-26): practice in the style of the sample papers for Mathematics, Science and English Language and Literature', 'in/cbse-class-12' => 'CBSE Class 12 board examination (2025-26): practice in the style of the sample papers for Physics, Chemistry, Mathematics and Biology', 'vn/thpt' => 'Kì thi tốt nghiệp THPT: câu hỏi luyện tập theo nội dung Chương trình GDPT 2018 các môn Toán, Tiếng Anh, Vật lí, Hóa học, Sinh học và Tin học', 'vn/vao-lop-10' => 'Kì thi tuyển sinh vào lớp 10: câu hỏi luyện tập Toán và Tiếng Anh theo Chương trình GDPT 2018 (lớp 9)', 'ng/waec' => 'WAEC WASSCE: practice in the style of the objective papers in Mathematics, English Language, Biology, Chemistry and Physics', 'ng/jamb' => 'JAMB UTME: practice in the style of the computer-based test in Use of English, Mathematics, Physics, Chemistry and Biology', 'br/enem' => 'ENEM (INEP): questões no estilo do exame segundo as Matrizes de Referência de Matemática, Ciências da Natureza e Linguagens', 'kr/suneung' => '대학수학능력시험(수능): 2022 개정 교육과정에 따른 국어·수학·영어·통합과학 출제 범위의 연습 문제', 'tr/lgs' => 'LGS (Liselere Geçiş Sistemi, MEB): 8. sınıf Türkçe, Matematik, Fen Bilimleri ve İngilizce kapsamına göre alıştırma soruları', 'tr/yks' => 'YKS (ÖSYM): TYT Türkçe ve Temel Matematik, AYT Matematik, Fizik, Kimya, Biyoloji ve YDT İngilizce kapsamına göre alıştırma soruları', 'id/utbk' => 'UTBK-SNBT (SNPMB): latihan soal Pengetahuan Kuantitatif, Penalaran Matematika, Pemahaman Bacaan dan Menulis, serta Literasi dalam Bahasa Indonesia dan Bahasa Inggris', 'id/tka' => 'Tes Kemampuan Akademik (TKA) SMA/MA: latihan soal Matematika, Bahasa Indonesia, Bahasa Inggris, Matematika Tingkat Lanjut, Fisika, Kimia, dan Biologi', 'de/abitur' => 'Abitur (Allgemeine Hochschulreife): Übungsaufgaben nach den Bildungsstandards der KMK in Mathematik, Deutsch, Englisch, Biologie, Chemie und Physik', 'fr/brevet' => 'Diplôme national du brevet (DNB) : exercices d’entraînement selon les programmes du cycle 4 en mathématiques, français et sciences', 'it/invalsi' => 'Prove INVALSI di terza media (grado 8): esercizi di allenamento su italiano, matematica e inglese secondo le Indicazioni nazionali per il curricolo', 'it/maturita' => 'Esame di Stato del liceo scientifico: esercizi di allenamento per la prima prova (italiano) e la seconda prova (matematica e fisica) secondo le Indicazioni nazionali per i licei (DM 211/2010)', 'es/pau' => 'PAU (Prueba de Acceso a la Universidad): ejercicios de entrenamiento según los saberes básicos de 2.º de Bachillerato (Real Decreto 243/2022) en las materias de la prueba', 'pl/egzamin-osmoklasisty' => 'Egzamin ósmoklasisty (CKE): zadania treningowe z języka polskiego, matematyki i języka angielskiego według wymagań egzaminacyjnych', 'pl/matura' => 'Egzamin maturalny (CKE): zadania treningowe z języka polskiego, matematyki, języka angielskiego, biologii, chemii, fizyki i geografii (poziom podstawowy)', 'nl/eindexamen' => 'Eindexamen havo/vwo: oefenvragen bij de examenprogramma’s Nederlands, Engels, wiskunde A, wiskunde B, biologie, natuurkunde en scheikunde (centraal examen)', 'mx/exani-ii' => 'EXANI-II (Ceneval): ejercicios de entrenamiento de Pensamiento matemático, Comprensión lectora, Redacción indirecta, Inglés y los módulos de Cálculo, Física, Química y Biología', 'fr/bac' => 'Baccalauréat général : exercices d’entraînement selon les programmes de spécialité (mathématiques, physique-chimie, SVT), l’épreuve anticipée de mathématiques, l’épreuve anticipée de français et l’anglais (langue vivante A)');
    $k = $country['code'] . '/' . (is_array($subject) ? $subject['slug'] : $subject);
    return isset($map[$k]) ? $map[$k] : $country['standard'];
}
/* Short country or curriculum tag for page titles, only where several countries share one language
   (e.g. Year 5 exists for both the UK and Australia). Returns '' when the title is already unique. */
function country_tag($cc, $sub = '') {
    if ($cc === 'us') return $sub === 'science' ? 'NGSS' : ($sub === 'english' ? 'US' : ($sub === 'computer-science' ? 'CSTA' : 'Common Core'));
    static $m = array('us-tx' => 'Texas TEKS', 'uk' => 'UK', 'ie' => 'Ireland', 'au' => 'Australia', 'nz' => 'New Zealand', 'my' => 'Malaysia', 'ca-on' => 'Ontario', 'ca-bc' => 'BC', 'ca-ab' => 'Alberta',
        'sg' => 'Singapore', 'in' => 'CBSE', 'ng' => 'Nigeria', 'ph' => 'Philippines', 'za' => 'South Africa',
        'de' => 'Deutschland', 'ch' => 'Schweiz', 'at' => 'Österreich', 'es' => 'España', 'ar' => 'Argentina', 'mx' => 'México',
        'fr' => 'France', 'be-fr' => 'Belgique', 'nl' => 'Nederland', 'be-vl' => 'Vlaanderen');
    return isset($m[$cc]) ? $m[$cc] : '';
}

function grade_standard($country, $grade) {
    if ($grade && isset($grade['subject']) && $grade['subject'] === '11-plus') return '11+ grammar school entrance tests (England)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'ks2-sats') return 'Key stage 2 national curriculum tests (SATs, England)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'gcse') return 'GCSE subject content (DfE, England)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'psle') return 'PSLE (SEAB): MOE primary syllabuses';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'a-level') return 'GCE AS and A level subject content (DfE, England)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'hsc') return 'NESA Stage 6 syllabuses (Higher School Certificate, New South Wales)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'vce') return 'VCAA VCE study designs (Victorian Certificate of Education)';
    if ($grade && $country['code'] === 'ca-ab' && isset($grade['subject']) && $grade['subject'] === 'math') { if (strpos($grade['slug'], 'mathematics-') === 0) return 'Alberta Program of Studies: ' . $grade['name']; if (in_array($grade['slug'], array('grade-7', 'grade-8', 'grade-9'), true)) return 'Alberta Program of Studies: Mathematics Kindergarten to Grade 9 (2016)'; return 'Alberta Mathematics Kindergarten to Grade 6 Curriculum (2022)'; }
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'regents') return 'New York State Regents Examinations';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'fast') return 'Florida FAST and Statewide Science Assessment';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'florida-eoc') return 'Florida End-of-Course Assessments';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'pssa') return 'Pennsylvania System of School Assessment (PSSA)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'keystone-exams') return 'Pennsylvania Keystone Exams';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'georgia-milestones') return 'Georgia Milestones Assessment System';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'nc-eog-eoc') return 'North Carolina EOG and EOC Tests';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'ohio-state-tests') return 'Ohio’s State Tests';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'm-step') return 'Michigan Student Test of Educational Progress (M-STEP)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'njsla') return 'New Jersey Student Learning Assessments (NJSLA)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'iar-isa') return 'Illinois Assessment of Readiness (IAR) and Illinois Science Assessment (ISA)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'mcas') return 'Massachusetts Comprehensive Assessment System (MCAS)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'tcap') return 'Tennessee Comprehensive Assessment Program (TCAP)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'ilearn') return 'Indiana Learning Evaluation and Assessment Readiness Network (ILEARN)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'aasa-azsci') return 'Arizona’s Academic Standards Assessment (AASA) and Arizona Science Test (AzSCI)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'cmas') return 'Colorado Measures of Academic Success (CMAS)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'sba-wcas') return 'Smarter Balanced Assessment (SBA) and Washington Comprehensive Assessment of Science (WCAS)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'mcap') return 'Maryland Comprehensive Assessment Program (MCAP) and Maryland Integrated Science Assessment (MISA)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'missouri-map') return 'Missouri Assessment Program (MAP)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'wisconsin-forward') return 'Wisconsin Forward Exam';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'mca') return 'Minnesota Comprehensive Assessments (MCA)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'sc-ready') return 'SC READY, SCPASS and the End-of-Course Examination Program (EOCEP)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'acap') return 'Alabama Comprehensive Assessment Program (ACAP)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'leap') return 'Louisiana Educational Assessment Program (LEAP 2025)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'ksa') return 'Kentucky Summative Assessment (KSA)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'ostp') return 'Oklahoma School Testing Program (OSTP)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'osas') return 'Oregon Statewide Assessment System (OSAS)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'rise') return 'Utah RISE (Readiness Improvement Success Empowerment)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'isasp') return 'Iowa Statewide Assessment of Student Progress (ISASP)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'kap') return 'Kansas Assessment Program (KAP)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'nevada-sbac') return 'Nevada Smarter Balanced Assessment (SBAC) and Nevada Science Assessment';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'atlas') return 'Arkansas Teaching and Learning Assessment System (ATLAS)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'maap') return 'Mississippi Academic Assessment Program (MAAP)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'connecticut-sbac') return 'Connecticut Smarter Balanced Assessment and Connecticut NGSS Science Assessment';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'nscas') return 'Nebraska Student-Centered Assessment System (NSCAS)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'nm-mssa') return 'New Mexico Measures of Student Success and Achievement (NM-MSSA) and NM-ASR';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'isat') return 'Idaho Standards Achievement Test (ISAT)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'dessa') return 'Delaware System of Student Assessments (DeSSA)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'hsa') return 'Hawaii Statewide Assessment (HSA)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'wvgsa') return 'West Virginia General Summative Assessment (WVGSA)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'nh-sas') return 'New Hampshire Statewide Assessment System (NH SAS)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'mea') return 'Maine Educational Assessment (MEA)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'vtcap') return 'Vermont Comprehensive Assessment Program (VTCAP)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'ricas') return 'Rhode Island Comprehensive Assessment System (RICAS) and Rhode Island Science Assessment';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'montana-mast') return 'Montana Aligned to Standards Through-Year (MAST) and Montana Science Assessment';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'ndsa') return 'North Dakota State Assessment (NDSA)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'map-growth') return 'NWEA MAP Growth';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'i-ready') return 'i-Ready Diagnostic';
    if ($grade && isset($grade['subject']) && in_array($grade['subject'], array('psat', 'isee', 'ssat', 'hspt'), true)) return array('psat' => 'PSAT/NMSQT', 'isee' => 'ISEE', 'ssat' => 'SSAT', 'hspt' => 'HSPT')[$grade['subject']];
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'sd-saa') return 'South Dakota Smarter Balanced Assessment and South Dakota Science Assessment';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'wy-topp') return 'Wyoming Test of Proficiency and Progress (WY-TOPP)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'ak-star') return 'Alaska System of Academic Readiness (AK STAR) and Alaska Science Assessment';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'dc-cape') return 'DC Comprehensive Assessment of Readiness for Excellence (DC CAPE) and DC Science Assessment';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'virginia-sol') return 'Virginia Standards of Learning (SOL) Tests';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'caaspp') return strpos($grade['slug'], 'science') !== false ? 'California Science Test (CAST)' : 'CAASPP Smarter Balanced Summative Assessments';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'staar') return in_array($grade['slug'], array('algebra-i', 'english-i', 'english-ii', 'biology', 'us-history'), true) ? 'STAAR end-of-course assessments (TEKS)' : 'STAAR Grades 3–8 (TEKS)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'pat') return 'Alberta Provincial Achievement Tests (PAT), Grades 6 and 9';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'diploma-exams') return 'Alberta Diploma Examinations (Grade 12)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'fsa') return 'BC Foundation Skills Assessment (FSA)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'graduation-assessments') return 'BC Graduation Numeracy and Literacy Assessments';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'eqao') return ($grade['slug'] === 'osslt' ? 'Ontario Secondary School Literacy Test (OSSLT, EQAO)' : ($grade['slug'] === 'grade-9-mathematics' ? 'EQAO Grade 9 Assessment of Mathematics' : 'EQAO Assessment of Reading, Writing and Mathematics'));
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'qce') return 'QCAA senior syllabuses (Queensland Certificate of Education)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'wace') return 'SCSA ATAR course syllabuses (Western Australian Certificate of Education)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'o-level') return 'Singapore-Cambridge GCE O-Level syllabuses (SEAB)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'sat') return 'Digital SAT (College Board)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'ap') return 'AP Course and Exam Description (College Board)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'ged') return 'GED test assessment targets (GED Testing Service)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'asvab') return 'ASVAB subtests (Armed Services Vocational Aptitude Battery)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'comptia') return 'CompTIA certification exam objectives';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'dmv') return 'State driver handbooks (DMV written knowledge test)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'theory-test') return 'The Highway Code and the DVSA driving theory test';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'canadian-citizenship-test') return 'The official study guide Discover Canada: The Rights and Responsibilities of Citizenship';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'knm') return 'Kennis van de Nederlandse Maatschappij (KNM), inburgeringsexamen';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'staatsbuergerschaftstest') return 'Staatsbürgerschaftsprüfung: Grundkenntnisse der demokratischen Ordnung, der Geschichte Österreichs und des Bundeslandes';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'examen-civique') return 'Examen civique : connaissance des principes et valeurs de la République, des institutions, des droits et devoirs, de l’histoire et de la société française';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'ccse') return 'Prueba CCSE: conocimientos constitucionales y socioculturales de España (Instituto Cervantes)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'dtz' && in_array(is_array($country) ? $country['code'] : $country, array('uk', 'us', 'au', 'ca-on', 'ie', 'nz', 'sg', 'in', 'za', 'ng', 'ph', 'my'), true)) return 'Deutsch-Test für Zuwanderer (DTZ, A2–B1), framework curriculum for integration courses in Germany';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'goethe-zertifikat-b1' && in_array(is_array($country) ? $country['code'] : $country, array('uk', 'us', 'au', 'ca-on', 'ie', 'nz', 'sg', 'in', 'za', 'ng', 'ph', 'my'), true)) return 'Goethe-Zertifikat B1 (Common European Framework of Reference, level B1)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'dtz' && (is_array($country) ? $country['code'] : $country) === 'vn') return 'Deutsch-Test für Zuwanderer (DTZ, A2–B1), chương trình khung các khóa hội nhập ở Đức';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'goethe-zertifikat-b1' && (is_array($country) ? $country['code'] : $country) === 'vn') return 'Goethe-Zertifikat B1 (Khung tham chiếu chung châu Âu về ngôn ngữ, trình độ B1)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'dtz' && (is_array($country) ? $country['code'] : $country) === 'kr') return 'Deutsch-Test für Zuwanderer (DTZ, A2–B1), 독일 통합 과정 기본 교육과정';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'goethe-zertifikat-b1' && (is_array($country) ? $country['code'] : $country) === 'kr') return 'Goethe-Zertifikat B1 (유럽 언어 공통 기준, B1 수준)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'dtz' && (is_array($country) ? $country['code'] : $country) === 'id') return 'Deutsch-Test für Zuwanderer (DTZ, A2–B1), kurikulum kursus integrasi di Jerman';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'goethe-zertifikat-b1' && (is_array($country) ? $country['code'] : $country) === 'id') return 'Goethe-Zertifikat B1 (Kerangka Acuan Umum Eropa untuk Bahasa, tingkat B1)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'dtz' && (is_array($country) ? $country['code'] : $country) === 'nl') return 'Deutsch-Test für Zuwanderer (DTZ, A2–B1), raamleerplan van de integratiecursussen in Duitsland';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'goethe-zertifikat-b1' && (is_array($country) ? $country['code'] : $country) === 'nl') return 'Goethe-Zertifikat B1 (Europees Referentiekader voor talen, niveau B1)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'dtz' && (is_array($country) ? $country['code'] : $country) === 'br') return 'Deutsch-Test für Zuwanderer (DTZ, A2–B1), programa-quadro dos cursos de integração na Alemanha';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'goethe-zertifikat-b1' && (is_array($country) ? $country['code'] : $country) === 'br') return 'Goethe-Zertifikat B1 (Quadro Europeu Comum de Referência para as Línguas, nível B1)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'dtz' && (is_array($country) ? $country['code'] : $country) === 'it') return 'Deutsch-Test für Zuwanderer (DTZ, A2–B1), programma quadro dei corsi di integrazione in Germania';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'goethe-zertifikat-b1' && (is_array($country) ? $country['code'] : $country) === 'it') return 'Goethe-Zertifikat B1 (Quadro comune europeo di riferimento per le lingue, livello B1)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'dtz' && (is_array($country) ? $country['code'] : $country) === 'fr') return 'Deutsch-Test für Zuwanderer (DTZ, A2–B1), programme-cadre des cours d’intégration en Allemagne';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'goethe-zertifikat-b1' && (is_array($country) ? $country['code'] : $country) === 'fr') return 'Goethe-Zertifikat B1 (Cadre européen commun de référence pour les langues, niveau B1)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'dtz' && (is_array($country) ? $country['code'] : $country) === 'es') return 'Deutsch-Test für Zuwanderer (DTZ, A2–B1), programa marco de los cursos de integración en Alemania';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'goethe-zertifikat-b1' && (is_array($country) ? $country['code'] : $country) === 'es') return 'Goethe-Zertifikat B1 (Marco común europeo de referencia para las lenguas, nivel B1)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'dtz' && (is_array($country) ? $country['code'] : $country) === 'pl') return 'Deutsch-Test für Zuwanderer (DTZ, A2–B1), program ramowy kursów integracyjnych w Niemczech';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'goethe-zertifikat-b1' && (is_array($country) ? $country['code'] : $country) === 'pl') return 'Goethe-Zertifikat B1 (Europejski system opisu kształcenia językowego, poziom B1)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'dtz' && (is_array($country) ? $country['code'] : $country) === 'tr') return 'Deutsch-Test für Zuwanderer (DTZ, A2–B1), Almanya’daki uyum kursları çerçeve programı';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'goethe-zertifikat-b1' && (is_array($country) ? $country['code'] : $country) === 'tr') return 'Goethe-Zertifikat B1 (Avrupa Ortak Dil Referans Çerçevesi, B1 seviyesi)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'dtz') return 'Deutsch-Test für Zuwanderer (DTZ, A2–B1), Rahmencurriculum für Integrationskurse';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'goethe-zertifikat-b1') return 'Goethe-Zertifikat B1 (Gemeinsamer europäischer Referenzrahmen, Niveau B1)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'einbuergerungstest') return 'Rahmencurriculum für den Orientierungskurs (Einbürgerungstest, Test „Leben in Deutschland“)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'australian-citizenship-test') return 'The official book Australian Citizenship: Our Common Bond';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'life-in-the-uk-test') return 'The official handbook Life in the United Kingdom: A Guide for New Residents';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'g1-test') return 'The Official MTO Driver’s Handbook and the Ontario G1 knowledge test';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'dkt') return 'The NSW Road User Handbook and the Driver Knowledge Test (DKT)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'road-code-test') return 'The official New Zealand Road Code and the learner licence theory test';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'code-de-la-route') return 'Code de la route (épreuve théorique générale, permis B)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'driving-test' && $country === 'kr') return '도로교통법과 운전면허 학과시험';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'driving-test' && $country === 'cn') return '道路交通安全法和机动车驾驶人科目一考试';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'driving-test' && $country === 'tw') return '道路交通管理處罰條例與道路交通安全規則';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'driving-test' && $country === 'th') return 'พระราชบัญญัติจราจรทางบก พ.ศ. 2522';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'thi-lai-xe') return 'Luật Trật tự, an toàn giao thông đường bộ năm 2024 và QCVN về báo hiệu đường bộ';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'examen-de-manejo' && $country === 'ar') return 'Ley Nacional de Tránsito 24.449 y Licencia Nacional de Conducir (clase B)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'examen-de-manejo') return 'Ley General de Movilidad y Seguridad Vial y NOM-034-SCT2-2011';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'ehliyet-sinavi') return '2918 sayılı Karayolları Trafik Kanunu ve B sınıfı ehliyet sınavı';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'ujian-sim') return 'UU No. 22 Tahun 2009 dan ujian teori SIM A';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'frsc-driving-test') return 'Nigeria Highway Code and the FRSC driver’s licence test (Class B)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'teoriproeve') return 'Færdselsloven og teoriprøven til kørekort kategori B';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'teoriprove') return 'Trafikkreglene og teoriprøven for førerkort klasse B';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'korkortsteori') return 'Trafikförordningen och kunskapsprovet för körkort B';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'theorie-examen') return 'RVV 1990 en het CBR theorie-examen auto (rijbewijs B)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'prawo-jazdy') return 'Prawo o ruchu drogowym i egzamin teoretyczny na prawo jazdy (kategoria B)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'simulado-detran') return 'Prova teórica do Detran (Código de Trânsito Brasileiro)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'test-dgt') return 'Examen teórico del permiso B (DGT, Reglamento General de Circulación)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'quiz-patente') return 'Esame di teoria per la patente B (Codice della strada)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'fuehrerscheintest') return 'Straßenverkehrsordnung (StVO 1960), Kraftfahrgesetz (KFG 1967) und Führerscheingesetz (FSG)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'rijbewijs') return 'Wegcode (KB 1 december 1975) en wegverkeerswet';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'permis-de-conduire') return 'Code de la route (AR du 1er décembre 1975) et loi relative à la police de la circulation routière';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'theoriepruefung') return 'Strassenverkehrsgesetz (SVG), Verkehrsregelnverordnung (VRV) und Signalisationsverordnung (SSV)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'fuehrerschein') return 'Straßenverkehrs-Ordnung (StVO) und Fahrerlaubnis-Verordnung (FeV)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'kpp-theory-test') return 'The Road Transport Act 1987 and the KPP driver education curriculum of the Road Transport Department (JPJ)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'btt') return 'The Highway Code and the Basic Theory Test (BTT) handbook of the Singapore Traffic Police';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'learners-licence-test') return 'The National Road Traffic Act, 1996 and the K53 learner’s licence test';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'driver-theory-test') return 'The Rules of the Road (Road Safety Authority) and the Driver Theory Test';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'lto-exam') return 'RA 4136, the Land Transportation and Traffic Code, and the LTO written exam';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'll-test') return 'The Motor Vehicles Act, 1988 and the learner’s licence (LL) test';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'knowledge-test') return 'ICBC Learn to Drive Smart and the B.C. knowledge test';
    if ($grade && isset($grade['subject']) && in_array($grade['subject'], array('spanish', 'french', 'german'), true)) {
        if ($country === 'us') return 'ACTFL World-Readiness Standards for Learning Languages';
        if (in_array($grade['slug'], array('year-10', 'year-11'), true)) return 'GCSE modern foreign languages subject content (DfE, England)';
        return 'National Curriculum in England: languages programme of study (Key Stage 3)';
    }
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'citizenship-test') return 'Civics test of the U.S. naturalization interview (USCIS)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'act') return 'The ACT (enhanced ACT)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'naplan') return 'NAPLAN (Years 3, 5, 7 and 9)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'jee-main') return 'JEE Main syllabus (NTA)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'cbse-class-10') return 'CBSE Class 10 board examination (2025-26 syllabus)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'cbse-class-12') return 'CBSE Class 12 board examination (2025-26 syllabus)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'waec') return 'WAEC WASSCE (West African Senior School Certificate Examination) syllabus';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'jamb') return 'JAMB UTME (Unified Tertiary Matriculation Examination) syllabus';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'thpt') return 'Kì thi tốt nghiệp THPT (Chương trình GDPT 2018)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'vao-lop-10') return 'Kì thi tuyển sinh vào lớp 10 (Chương trình GDPT 2018, lớp 9)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'neet') return 'NEET (UG) syllabus (NTA)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'enem') return 'Matriz de Referência do ENEM (INEP)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'suneung') return '대학수학능력시험 (한국교육과정평가원)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'lgs') return 'LGS (Liselere Geçiş Sistemi, MEB)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'yks') return 'YKS (Yükseköğretim Kurumları Sınavı, ÖSYM)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'utbk' && $country['code'] === 'id') return 'UTBK-SNBT (SNPMB)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'brevet' && $country['code'] === 'fr') return 'Diplôme national du brevet : programmes du cycle 4 (BO n° 31 du 30 juillet 2020 et BO n° 10 du 5 mars 2026)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'bac' && $country['code'] === 'fr') return 'Baccalauréat général : programmes de seconde, de première et de terminale (spécialités et épreuves anticipées)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'pau' && $country['code'] === 'es') return 'PAU (Prueba de Acceso a la Universidad): saberes básicos de 2.º de Bachillerato (Real Decreto 243/2022)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'egzamin-osmoklasisty' && $country['code'] === 'pl') return 'Egzamin ósmoklasisty (CKE): wymagania egzaminacyjne z języka polskiego, matematyki i języka angielskiego';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'matura' && $country['code'] === 'pl') return 'Egzamin maturalny (CKE): wymagania egzaminacyjne na poziomie podstawowym';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'eindexamen' && $country['code'] === 'nl') return 'Eindexamen havo/vwo (centraal examen): examenprogramma’s van het CvTE (examenblad.nl)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'exani-ii' && $country['code'] === 'mx') return 'EXANI-II (Ceneval): Pensamiento matemático, Comprensión lectora, Redacción indirecta, Inglés y módulos de conocimientos específicos';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'invalsi' && $country['code'] === 'it') return 'Prove INVALSI (grado 8): Indicazioni nazionali per il curricolo (2012)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'maturita' && $country['code'] === 'it') return 'Esame di Stato (maturità): Indicazioni nazionali per i licei, liceo scientifico (DM 211/2010)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'abitur' && $country['code'] === 'de') return 'Abitur: Bildungsstandards für die Allgemeine Hochschulreife (KMK) und gemeinsame Aufgabenpools der Länder (IQB)';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'tka' && $country['code'] === 'id') return 'Tes Kemampuan Akademik (TKA) SMA/MA';
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'computing' && $country['code'] === 'uk') { $n = (int) substr($grade['slug'], 5); return $n >= 12 ? 'GCE AS and A level subject content for computer science (DfE)' : ($n >= 10 ? 'GCSE computer science subject content (DfE)' : 'National Curriculum in England: computing programmes of study, Key Stage ' . ($n <= 2 ? 1 : ($n <= 6 ? 2 : 3))); }
    if ($grade && isset($grade['subject']) && $grade['subject'] === 'computer-science' && $country['code'] === 'us') { $s = $grade['slug']; return $s === 'ap-computer-science-principles' ? 'AP Computer Science Principles Course and Exam Description' : ($s === 'ap-computer-science-a' ? 'AP Computer Science A Course and Exam Description' : 'CSTA K–12 Computer Science Standards (2017)'); }
    if ($grade && $country['code'] === 'cn' && isset($grade['subject']) && $grade['subject'] === 'informatics') return $grade['slug'] === 'grade-10' ? '普通高中信息技术课程标准（2017年版2020年修订）' : '义务教育信息科技课程标准（2022年版）';
    if ($grade && $country['code'] === 'tw' && isset($grade['subject']) && $grade['subject'] === 'informatics') return '十二年國教課綱 科技領域：資訊科技（' . ($grade['slug'] === 'grade-10' ? '高中部定必修' : '國中') . '）';
    if ($grade && $country['code'] === 'pl' && isset($grade['subject']) && $grade['subject'] === 'polski') return in_array($grade['slug'], array('klasa-1', 'klasa-2', 'klasa-3'), true) ? 'Podstawa programowa: edukacja polonistyczna (klasy I–III)' : 'Podstawa programowa: język polski (klasy IV–VIII)';
    if ($grade && $country['code'] === 'pl' && isset($grade['subject']) && $grade['subject'] === 'informatyka') return strpos($grade['slug'], 'liceum-') === 0 ? 'Podstawa programowa: informatyka (liceum, zakres podstawowy)' : 'Podstawa programowa: informatyka (klasy IV–VIII)';
    if ($grade && $country['code'] === 'pl' && strpos($grade['slug'], 'liceum-') === 0 && (!isset($grade['subject']) || $grade['subject'] !== 'english')) return 'Podstawa programowa kształcenia ogólnego dla liceum ogólnokształcącego (zakres podstawowy)';
    if ($grade && $country['code'] === 'sg' && isset($grade['subject']) && $grade['subject'] === 'english' && strpos($grade['slug'], 'jc-') === 0) return 'Singapore-Cambridge GCE A-Level H1 General Paper (8881)';
    if ($grade && $country['code'] === 'sg' && isset($grade['subject']) && $grade['subject'] === 'maths' && strpos($grade['slug'], 'jc-') === 0) return 'Singapore-Cambridge GCE A-Level H2 Mathematics (9758)';
    if ($grade && $country['code'] === 'sg' && isset($grade['subject']) && $grade['subject'] === 'computer-science') return 'SEC G3 Computing (Syllabus K349, formerly O-Level 7155)';
    if ($grade && $country['code'] === 'sg' && isset($grade['subject']) && $grade['subject'] === 'science') return in_array($grade['slug'], array('secondary-3', 'secondary-4'), true) ? 'Singapore-Cambridge O-Level Physics (6091), Chemistry (6092) and Biology (6093) syllabuses (2023)' : (strpos($grade['slug'], 'secondary-') === 0 ? 'MOE Lower Secondary Science Syllabus (2021)' : 'MOE Primary Science Syllabus (2023)');
    if ($grade && $country['code'] === 'ca-on' && isset($grade['subject']) && $grade['subject'] === 'math' && in_array($grade['slug'], array('grade-9', 'grade-10', 'grade-11', 'grade-12'), true)) return array('grade-9' => 'The Ontario Curriculum: Mathematics, Grade 9 (MTH1W, 2021)', 'grade-10' => 'The Ontario Curriculum, Grades 9 and 10: Mathematics (MPM2D, 2005)', 'grade-11' => 'The Ontario Curriculum, Grades 11 and 12: Mathematics (MCR3U Functions, 2007)', 'grade-12' => 'The Ontario Curriculum, Grades 11 and 12: Mathematics (MHF4U, MCV4U and MDM4U, 2007)')[$grade['slug']];
    if ($grade && $country['code'] === 'ca-on' && isset($grade['subject']) && $grade['subject'] === 'science' && in_array($grade['slug'], array('grade-9', 'grade-10', 'grade-11', 'grade-12'), true)) return $grade['slug'] === 'grade-9' ? 'The Ontario Curriculum, Science, Grade 9: SNC1W (2022)' : ($grade['slug'] === 'grade-10' ? 'The Ontario Curriculum, Grades 9 and 10: Science (2008), SNC2D' : 'The Ontario Curriculum, Grades 11 and 12: Science (2008)');
    if ($grade && $country['code'] === 'ca-bc' && isset($grade['subject']) && $grade['subject'] === 'math' && (strpos($grade['slug'], 'pre-calculus') !== false || $grade['slug'] === 'calculus-12' || strpos($grade['slug'], 'foundations-of-mathematics') === 0)) return "BC's Curriculum: " . $grade['name'];
    if ($grade && $country['code'] === 'ca-bc' && isset($grade['subject']) && $grade['subject'] === 'computer-science') return strpos($grade['slug'], 'grade-') === 0 ? "BC's Curriculum: Applied Design, Skills, and Technologies " . substr($grade['slug'], 6) : "BC's Curriculum: " . $grade['name'];
    if ($grade && $country['code'] === 'ca-bc' && isset($grade['subject']) && $grade['subject'] === 'science' && in_array($grade['slug'], array('grade-11', 'grade-12'), true)) return $grade['slug'] === 'grade-11' ? "BC's Curriculum: Chemistry 11, Life Sciences 11, Physics 11 and Earth Sciences 11" : "BC's Curriculum: Anatomy and Physiology 12, Chemistry 12, Physics 12 and Geology 12";
    if ($grade && $country['code'] === 'ng' && isset($grade['subject']) && $grade['subject'] === 'science') { if (strpos($grade['slug'], 'sss-') === 0) return 'NERDC Senior Secondary Curriculum: Biology, Chemistry and Physics (WAEC and NECO syllabuses)'; if (strpos($grade['slug'], 'jss-') === 0) return 'NERDC Basic Education Curriculum: Intermediate Science'; return (int) substr($grade['slug'], 8) <= 3 ? 'NERDC Basic Education Curriculum: Basic Science' : 'NERDC Basic Education Curriculum: Basic Science and Technology'; }
    if ($grade && $country['code'] === 'ph' && isset($grade['subject']) && $grade['subject'] === 'science') { if ($grade['slug'] === 'grade-11') return 'DepEd Strengthened Senior High School Curriculum: General Science'; if ($grade['slug'] === 'grade-12') return 'DepEd Strengthened Senior High School Curriculum: STEM science electives'; return 'DepEd MATATAG Science Curriculum'; }
    if ($grade && $country['code'] === 'za' && isset($grade['subject']) && $grade['subject'] === 'science') { $n = (int) substr($grade['slug'], 6); if ($n <= 3) return 'CAPS Life Skills: Beginning Knowledge (Foundation Phase)'; return $n <= 6 ? 'CAPS Natural Sciences and Technology (Intermediate Phase)' : ($n <= 9 ? 'CAPS Natural Sciences (Senior Phase)' : 'CAPS Physical Sciences and Life Sciences (FET Phase)'); }
    if ($grade && $country['code'] === 'us-tx' && isset($grade['subject']) && $grade['subject'] === 'computer-science') return strpos($grade['slug'], 'grade-') === 0 || $grade['slug'] === 'kindergarten' ? 'Texas Essential Knowledge and Skills for Technology Applications (19 TAC Chapter 126, adopted 2022)' : 'Texas Essential Knowledge and Skills for ' . $grade['name'] . ' (19 TAC Chapter 127, Subchapter O)';
    if ($grade && $country['code'] === 'us-tx' && isset($grade['subject']) && $grade['subject'] === 'science') return strpos($grade['slug'], 'grade-') === 0 || $grade['slug'] === 'kindergarten' ? 'Texas Essential Knowledge and Skills for Science (19 TAC Chapter 112, adopted 2021)' : 'Texas Essential Knowledge and Skills for ' . $grade['name'] . ' (19 TAC Chapter 112, Subchapter C)';
    if ($grade && $country['code'] === 'my' && preg_match('/^(year|form)-(\d+)$/', $grade['slug'], $mm)) { $n = (int)$mm[2]; $sj = isset($grade['subject']) ? $grade['subject'] : 'maths'; $f = $mm[1] === 'form';
        if ($sj === 'maths') return !$f ? 'KSSR Mathematics (Revised 2017)' : ($n === 6 ? 'STPM Mathematics (T)' : ($n === 5 ? 'KSSM Additional Mathematics' : 'KSSM Mathematics'));
        if ($sj === 'science') return !$f ? 'KSSR Science (Revised 2017)' : ($n >= 4 ? 'KSSM Physics, Chemistry and Biology' : 'KSSM Science');
        if ($sj === 'english') return !$f ? 'KSSR English Language (Revised 2017)' : ($n === 6 ? 'MUET (Malaysian University English Test)' : 'KSSM English Language');
        return $n <= 3 ? 'KSSM Asas Sains Komputer' : 'KSSM Computer Science'; }
    if ($grade && $country['code'] === 'nz' && preg_match('/^year-(\d+)$/', $grade['slug'], $nm)) { $n = (int)$nm[1]; $sj = isset($grade['subject']) ? $grade['subject'] : 'maths';
        $nm2 = array('maths' => 'Mathematics and Statistics', 'english' => 'English', 'science' => 'Science', 'digital-technologies' => 'Digital Technologies');
        $nn = isset($nm2[$sj]) ? $nm2[$sj] : 'Mathematics and Statistics';
        if ($n >= 11) return 'NCEA Level ' . ($n - 10) . ' ' . ($sj === 'science' && $n >= 12 ? 'Biology, Chemistry, Physics and Earth and Space Science' : $nn);
        if ($sj === 'science') return 'The New Zealand Curriculum: Science';
        if ($sj === 'digital-technologies') return 'The New Zealand Curriculum: Technology (digital technologies)';
        return 'The New Zealand Curriculum: ' . $nn . ' (2025), Phase ' . ($n <= 3 ? 1 : ($n <= 6 ? 2 : ($n <= 8 ? 3 : 4))); }
    if ($grade && $country['code'] === 'ie' && isset($grade['subject']) && $grade['subject'] !== 'maths') { $is = $grade['slug']; $p = preg_match('/-class$|infants$/', $is); $sen = in_array($is, array('fifth-year', 'sixth-year'), true);
        $t = array('science' => array('Primary STEM Education Specification (NCCA, 2025)', 'Junior Cycle Science specification (NCCA)', 'Leaving Certificate Biology, Chemistry and Physics specifications (NCCA)'),
                   'english' => array('Primary Language Curriculum (NCCA)', 'Junior Cycle English specification (NCCA)', 'Leaving Certificate English syllabus'),
                   'computing' => array('Primary Curriculum (NCCA)', 'Junior Cycle Coding short course (NCCA)', 'Leaving Certificate Computer Science specification (NCCA)'));
        if (isset($t[$grade['subject']])) return $t[$grade['subject']][$p ? 0 : ($sen ? 2 : 1)]; }
    if ($grade && $country['code'] === 'ie' && (!isset($grade['subject']) || $grade['subject'] === 'maths')) { $is = $grade['slug']; if (preg_match('/-class$|infants$/', $is)) return 'Primary Mathematics Curriculum (NCCA, 2023)'; return in_array($is, array('fifth-year', 'sixth-year'), true) ? 'Leaving Certificate Mathematics syllabus (NCCA)' : 'Junior Cycle Mathematics specification (NCCA)'; }
    if ($grade && $country['code'] === 'at' && preg_match('/^schulstufe-(\d+)$/', $grade['slug'], $am)) { $an = (int) $am[1]; $as = isset($grade['subject']) ? $grade['subject'] : 'mathematik';
        $af = array('mathematik' => array('Mathematik', 'Mathematik', 'Mathematik'), 'science' => array('Sachunterricht', 'Biologie und Umweltbildung, Physik, Chemie', 'Biologie und Umweltbildung, Physik, Chemie'), 'english' => array('Lebende Fremdsprache Englisch', 'Englisch', 'Englisch'), 'informatik' => array('', 'Digitale Grundbildung', 'Informatik'), 'deutsch' => array('Deutsch', 'Deutsch', 'Deutsch'));
        $ax = isset($af[$as]) ? $af[$as] : array('', '', '');
        $ai = $an <= 4 ? 0 : ($an <= 8 ? 1 : 2);
        $base = array('Lehrplan der Volksschule (2023)', 'Lehrplan der Mittelschule und der AHS-Unterstufe (2023)', 'Lehrplan der AHS-Oberstufe')[$ai];
        return $base . ($ax[$ai] !== '' ? ': ' . $ax[$ai] : '') . ($as === 'mathematik' && $ai === 2 ? ' und Grundkompetenzen der standardisierten Reifeprüfung' : ''); }
    if ($grade && $country['code'] === 'ch' && isset($grade['subject']) && $grade['subject'] === 'deutsch') return strpos($grade['slug'], 'gymnasium-') === 0 ? 'Rahmenlehrplan Gymnasiale Maturitätsschulen (EDK 2024): Erstsprache Deutsch' : 'Lehrplan 21: Deutsch';
    if ($grade && $country['code'] === 'ch' && isset($grade['subject']) && $grade['subject'] === 'informatik') return strpos($grade['slug'], 'gymnasium-') === 0 ? 'Rahmenlehrplan Gymnasiale Maturitätsschulen (EDK 2024): Informatik' : 'Lehrplan 21: Modullehrplan Medien und Informatik';
    if ($grade && $country['code'] === 'ch' && isset($grade['subject']) && $grade['subject'] === 'english') return strpos($grade['slug'], 'gymnasium-') === 0 ? 'Rahmenlehrplan Gymnasiale Maturitätsschulen (EDK 2024): Englisch' : 'Lehrplan 21: Englisch';
    if ($grade && $country['code'] === 'ch' && isset($grade['subject']) && $grade['subject'] === 'science') { $cs = $grade['slug']; if (strpos($cs, 'gymnasium-') === 0) return 'Rahmenlehrplan Gymnasiale Maturitätsschulen (EDK 2024): Biologie, Chemie, Physik'; return (int) substr($cs, 8) <= 6 ? 'Lehrplan 21: Natur, Mensch, Gesellschaft (NMG)' : 'Lehrplan 21: Natur und Technik (NT)'; }
    if ($grade && $country['code'] === 'tr' && isset($grade['subject']) && $grade['subject'] === 'science') return (int) $grade['slug'] <= 8 ? 'Türkiye Yüzyılı Maarif Modeli Fen Bilimleri Dersi Öğretim Programı (3–8. sınıflar)' : 'Türkiye Yüzyılı Maarif Modeli Fizik, Kimya ve Biyoloji Dersi Öğretim Programları';
    if ($grade && $country['code'] === 'mx' && isset($grade['subject']) && $grade['subject'] === 'espanol') return strpos($grade['slug'], 'lengua-y-comunicacion') === 0 ? 'MCCEMS: ' . $grade['name'] . ' (progresiones de aprendizaje, SEP 2023)' : 'Nueva Escuela Mexicana: Programa sintético, Lenguajes (Español), ' . (preg_match('/primaria$/', $grade['slug']) ? ((int) $grade['slug'] <= 2 ? 'Fase 3' : ((int) $grade['slug'] <= 4 ? 'Fase 4' : 'Fase 5')) : 'Fase 6');
    if ($grade && $country['code'] === 'mx' && isset($grade['subject']) && $grade['subject'] === 'cultura-digital') return 'MCCEMS: ' . $grade['name'] . ' (progresiones de aprendizaje, SEP 2023)';
    if ($grade && $country['code'] === 'mx' && isset($grade['subject']) && $grade['subject'] === 'english') return substr($grade['slug'], -12) === 'bachillerato' ? 'MCCEMS: inglés (progresiones de aprendizaje, SEP)' : 'Nueva Escuela Mexicana: Programa sintético, Lenguajes (inglés), ' . (preg_match('/primaria$/', $grade['slug']) ? ((int) $grade['slug'] <= 4 ? 'Fase 4' : 'Fase 5') : 'Fase 6');
    if ($grade && $country['code'] === 'id' && isset($grade['subject']) && $grade['subject'] === 'english') { $n = (int) substr($grade['slug'], 6); return 'Capaian Pembelajaran Bahasa Inggris Kurikulum Merdeka (' . ($n <= 4 ? 'Fase B' : ($n <= 6 ? 'Fase C' : ($n <= 9 ? 'Fase D' : ($n == 10 ? 'Fase E' : 'Fase F')))) . ')'; }
    if ($grade && $country['code'] === 'th' && isset($grade['subject']) && $grade['subject'] === 'english') { return (strpos($grade['slug'], 'prathom') === 0 ? 'หลักสูตรแกนกลางฯ ภาษาต่างประเทศ (ภาษาอังกฤษ) ระดับประถมศึกษา' : 'หลักสูตรแกนกลางฯ ภาษาต่างประเทศ (ภาษาอังกฤษ) ระดับมัธยมศึกษา'); }
    if ($grade && $country['code'] === 'vn' && isset($grade['subject']) && $grade['subject'] === 'english') { $n = (int) substr($grade['slug'], 4); return $n <= 5 ? 'Chương trình môn Tiếng Anh GDPT 2018 (tiểu học, bậc 1)' : ($n <= 9 ? 'Chương trình môn Tiếng Anh GDPT 2018 (THCS, bậc 2)' : 'Chương trình môn Tiếng Anh GDPT 2018 (THPT, bậc 3)'); }
    if ($grade && $country['code'] === 'vn' && isset($grade['subject']) && $grade['subject'] === 'science') { $n = (int) substr($grade['slug'], 4); return $n <= 3 ? 'Chương trình GDPT 2018: môn Tự nhiên và Xã hội' : ($n <= 5 ? 'Chương trình GDPT 2018: môn Khoa học' : ($n <= 9 ? 'Chương trình GDPT 2018: môn Khoa học tự nhiên' : 'Chương trình GDPT 2018: môn Vật lí, Hóa học, Sinh học')); }
    if ($grade && $country['code'] === 'tw' && isset($grade['subject']) && $grade['subject'] === 'math' && (int) substr($grade['slug'], 6) >= 10) return '十二年國教課綱 數學領域（普通型高級中等學校）';
    if ($grade && $country['code'] === 'tw' && isset($grade['subject']) && $grade['subject'] === 'science') { $n = (int) substr($grade['slug'], 6); if ($n <= 3) return 'CAPS Life Skills: Beginning Knowledge (Foundation Phase)'; return $n <= 6 ? '十二年國教課綱 自然科學領域（國民小學）' : ($n <= 9 ? '十二年國教課綱 自然科學領域（國民中學）' : '十二年國教課綱 自然科學領域（普通型高級中等學校）'); }
    if ($grade && $country['code'] === 'fr' && isset($grade['subject']) && $grade['subject'] === 'english') { $fe = $grade['slug']; if (in_array($fe, array('cp', 'ce1', 'ce2', 'cm1', 'cm2'), true)) return 'Programmes de langues vivantes étrangères et régionales pour l’école élémentaire (arrêté du 26 février 2026)'; return in_array($fe, array('seconde', 'premiere', 'terminale'), true) ? 'Programmes de langues vivantes étrangères pour le lycée (arrêté du 5 mai 2025)' : 'Programmes de langues vivantes étrangères pour le collège (arrêté du 5 mai 2025)'; }
    if ($grade && $country['code'] === 'tw' && isset($grade['subject']) && $grade['subject'] === 'english') { $n = (int) substr($grade['slug'], 6); if ($n <= 3) return 'CAPS Life Skills: Beginning Knowledge (Foundation Phase)'; return $n <= 6 ? '十二年國教課綱 英語文（國小）' : ($n <= 9 ? '十二年國教課綱 英語文（國中）' : '十二年國教課綱 英語文（高中）'); }
    if ($grade && $country['code'] === 'kr' && isset($grade['subject']) && $grade['subject'] === 'informatics') return $grade['slug'] === 'high-school' ? '2022 개정 정보과 교육과정 (고등학교 정보)' : (in_array($grade['slug'], array('ai-basics', 'data-science'), true) ? '2022 개정 정보과 교육과정 (' . $grade['name'] . ')' : (in_array($grade['slug'], array('grade-5', 'grade-6'), true) ? '2022 개정 실과 교육과정 (디지털 사회와 인공지능)' : '2022 개정 정보과 교육과정 (중학교 정보)'));
    if ($grade && $country['code'] === 'kr' && isset($grade['subject']) && $grade['subject'] === 'english') { $n = (int) substr($grade['slug'], 6); if ($n <= 3) return 'CAPS Life Skills: Beginning Knowledge (Foundation Phase)'; return $n <= 6 ? '2022 개정 영어과 교육과정 (초등학교 3~6학년)' : ($n <= 9 ? '2022 개정 영어과 교육과정 (중학교)' : ($n == 10 ? '2022 개정 영어과 교육과정 (공통영어1·2)' : ($n == 11 ? '2022 개정 영어과 교육과정 (영어Ⅰ·영어Ⅱ)' : '2022 개정 영어과 교육과정 (영어 독해와 작문)'))); }
    if ($grade && $country['code'] === 'cn' && isset($grade['subject']) && $grade['subject'] === 'english') { $n = (int) substr($grade['slug'], 6); return $n >= 10 ? '普通高中英语课程标准（2017年版2020年修订）' : '义务教育英语课程标准（2022年版）'; }
    if ($grade && $country['code'] === 'it' && isset($grade['subject']) && $grade['subject'] === 'english') { $ie = $grade['slug']; if (substr($ie, -6) === '-liceo') return 'Indicazioni nazionali per i licei: lingua e cultura straniera (DM 211/2010; livello B2 del QCER al termine del liceo)'; return substr($ie, -6) === '-media' ? 'Indicazioni nazionali per il curricolo: lingua inglese, scuola secondaria di primo grado (livello A2 del QCER)' : 'Indicazioni nazionali per il curricolo: lingua inglese, scuola primaria (livello A1 del QCER)'; }
    if ($grade && $country['code'] === 'de' && isset($grade['subject']) && $grade['subject'] === 'english') { $kn = (int) substr($grade['slug'], 8); return $kn <= 4 ? 'Lehrpläne Englisch für die Grundschule (Ziel: Niveau A1 des Gemeinsamen europäischen Referenzrahmens)' : ($kn >= 11 ? 'Bildungsstandards für die fortgeführte Fremdsprache Englisch für die Allgemeine Hochschulreife (KMK 2012)' : 'Bildungsstandards für die erste Fremdsprache Englisch für den Ersten und den Mittleren Schulabschluss (KMK 2023)'); }
    if ($grade && $country['code'] === 'br' && isset($grade['subject']) && $grade['subject'] === 'portugues') { if (substr($grade['slug'], -5) === 'serie') return 'BNCC Ensino Médio: Linguagens e suas Tecnologias – Língua Portuguesa'; return 'BNCC: Língua Portuguesa (Ensino Fundamental)'; }
    if ($grade && $country['code'] === 'it' && isset($grade['subject']) && $grade['subject'] === 'italiano') { if (substr($grade['slug'], -6) === '-liceo') return 'Indicazioni nazionali per i licei: lingua e letteratura italiana (DM 211/2010)'; return 'Indicazioni nazionali per il curricolo: italiano'; }
    if ($grade && $country['code'] === 'fr' && isset($grade['subject']) && $grade['subject'] === 'francais') { $g = $grade['slug']; if (in_array($g, array('cp', 'ce1', 'ce2'), true)) return 'Programme de français du cycle 2 (BO n° 41 du 31 octobre 2024)'; if (in_array($g, array('cm1', 'cm2', '6e'), true)) return 'Programme de français du cycle 3 (BO n° 16 du 17 avril 2025)'; if (in_array($g, array('5e', '4e', '3e'), true)) return 'Programme de français du cycle 4 (BO n° 10 du 5 mars 2026)'; return 'Programme de français du lycée général et technologique (seconde et première)'; }
    if ($grade && $country['code'] === 'es' && isset($grade['subject']) && $grade['subject'] === 'lengua') { $g = $grade['slug']; if (substr($g, -9) === 'primaria') return 'Saberes básicos de Lengua Castellana y Literatura, Educación Primaria (LOMLOE, Real Decreto 157/2022)'; if (substr($g, -3) === 'eso') return 'Saberes básicos de Lengua Castellana y Literatura, ESO (LOMLOE, Real Decreto 217/2022)'; return $g === '1-bachillerato' ? 'Lengua Castellana y Literatura I, Bachillerato (LOMLOE, Real Decreto 243/2022)' : 'Lengua Castellana y Literatura II, Bachillerato (LOMLOE, Real Decreto 243/2022)'; }
    if ($grade && $country['code'] === 'de' && isset($grade['subject']) && $grade['subject'] === 'deutsch') { $kn = (int) substr($grade['slug'], 8); return $kn <= 4 ? 'Bildungsstandards im Fach Deutsch für den Primarbereich (KMK 2022)' : ($kn >= 11 ? 'Bildungsstandards im Fach Deutsch für die Allgemeine Hochschulreife (KMK 2012)' : 'Bildungsstandards im Fach Deutsch für den Ersten und den Mittleren Schulabschluss (KMK 2022)'); }
    if ($grade && $country['code'] === 'de' && isset($grade['subject']) && $grade['subject'] === 'mathe' && (int) substr($grade['slug'], 8) >= 11) return 'Bildungsstandards Mathematik für die Allgemeine Hochschulreife (KMK 2012)';
    if ($grade && $country['code'] === 'de' && isset($grade['subject']) && $grade['subject'] === 'science') { $kn = (int) substr($grade['slug'], 8); return $kn <= 4 ? 'Perspektivrahmen Sachunterricht (GDSU, 2013)' : ($kn >= 11 ? 'Bildungsstandards Biologie, Chemie und Physik für die Allgemeine Hochschulreife (KMK 2020)' : 'Bildungsstandards Biologie, Chemie und Physik für den Mittleren Schulabschluss (KMK 2004 i. d. F. von 2024)'); }
    if ($grade && $country['code'] === 'es' && isset($grade['subject']) && $grade['subject'] === 'tecnologia-y-digitalizacion') return $grade['slug'] === '4-eso' ? 'LOMLOE: Digitalización de 4.º de ESO (Real Decreto 217/2022)' : 'LOMLOE: Tecnología y Digitalización de la ESO (Real Decreto 217/2022)';
    if ($grade && $country['code'] === 'es' && isset($grade['subject']) && $grade['subject'] === 'science') { $es = $grade['slug']; if (preg_match('/-primaria$/', $es)) return 'LOMLOE: Conocimiento del Medio Natural, Social y Cultural (Real Decreto 157/2022)'; if (preg_match('/-eso$/', $es)) return 'LOMLOE: Biología y Geología y Física y Química de la ESO (Real Decreto 217/2022)'; return 'LOMLOE: materias de ciencias de Bachillerato (Real Decreto 243/2022)'; }
    if ($grade && $country['code'] === 'mx' && isset($grade['subject']) && $grade['subject'] === 'science') return preg_match('/(primaria|secundaria|preescolar)$/', $grade['slug']) ? 'Nueva Escuela Mexicana: Saberes y Pensamiento Científico (Programa sintético 2024)' : 'MCCEMS: Ciencias Naturales, Experimentales y Tecnología (progresiones de aprendizaje, SEP 2023)';
    if ($grade && $country['code'] === 'dk' && isset($grade['subject'])) { $gy = preg_match('/^\dg$/', $grade['slug']); $sj = $grade['subject']; $n = (int) $grade['slug'];
        if ($sj === 'programmering') return $gy ? 'Læreplan for informatik C (stx)' : 'Fagplan for teknologiforståelse (valgfag)';
        if ($sj === 'science') return $gy ? 'Læreplaner for biologi, fysik og kemi B og A (stx)' : ($n <= 6 ? 'Fagplan for natur/teknologi' : 'Fagplaner for fysik/kemi og biologi');
        if ($sj === 'english') return $gy ? 'Læreplan for engelsk A (stx)' : 'Fagplan for engelsk';
        if ($gy) return 'Læreplaner for matematik B og A (stx)'; return $n === 0 ? 'Fagplan for børnehaveklassen' : 'Fagplan for matematik'; }
    if ($grade && $country['code'] === 'no' && isset($grade['subject'])) { $vg = strpos($grade['slug'], 'vg') === 0; $sj = $grade['subject'];
        if ($sj === 'programmering') return $vg ? 'LK20: Læreplan i programmering og modellering X' : 'LK20: Læreplan i valgfag programmering';
        if ($sj === 'science') return $vg ? 'LK20: Læreplaner i biologi, fysikk og kjemi (programfag)' : 'LK20: Læreplan i naturfag';
        if ($sj === 'english') return 'LK20: Læreplan i engelsk';
        if ($vg) return 'LK20: Læreplaner i matematikk 1T, R1 og R2'; return 'LK20: Læreplan i matematikk 1.–10. trinn'; }
    if ($grade && $country['code'] === 'se' && isset($grade['subject']) && $grade['subject'] === 'svenska') return 'Lgr22: kursplanen i svenska, årskurs ' . array(1 => '1–3', 2 => '1–3', 3 => '1–3', 4 => '4–6', 5 => '4–6', 6 => '4–6', 7 => '7–9', 8 => '7–9', 9 => '7–9')[(int) substr($grade['slug'], 8)];
    if ($grade && $country['code'] === 'se' && isset($grade['subject']) && $grade['subject'] === 'english') { $sg = $grade['slug']; if (strpos($sg, 'engelska-') === 0) return 'Gy25: ämnesplanen i engelska för gymnasieskolan, nivå ' . substr($sg, 9); $n = (int) substr($sg, 8); return 'Lgr22: kursplanen i engelska, centralt innehåll i årskurs ' . ($n <= 3 ? '1–3' : ($n <= 6 ? '4–6' : '7–9')); }
    if ($grade && $country['code'] === 'se' && isset($grade['subject']) && $grade['subject'] === 'programmering') return strpos($grade['slug'], 'programmering-') === 0 ? 'Gy25: ämnet programmering, Programmering nivå ' . substr($grade['slug'], -1) : 'Lgr22: kursplanerna i matematik och teknik, centralt innehåll i årskurs 7–9';
    if ($grade && $country['code'] === 'se' && isset($grade['subject']) && $grade['subject'] === 'science') { $sg = $grade['slug']; if (strpos($sg, 'arskurs-') !== 0) return 'Gy25: ämnesplanen i ' . strtok($sg, '-') . ' för gymnasieskolan'; return (int) substr($sg, 8) <= 3 ? 'Lgr22: centralt innehåll i årskurs 1–3 (biologi, fysik och kemi)' : 'Lgr22: kursplanerna i biologi, fysik och kemi'; }
    if ($grade && $country['code'] === 'tr' && isset($grade['subject']) && $grade['subject'] === 'bilisim') return (int) $grade['slug'] >= 7 ? 'Bilişim Teknolojileri ve Yazılım seçmeli dersi, ' . $grade['name'] : 'Türkiye Yüzyılı Maarif Modeli Bilişim Teknolojileri ve Yazılım Dersi Öğretim Programı, ' . $grade['name'];
    if ($grade && $country['code'] === 'id' && isset($grade['subject']) && $grade['subject'] === 'bahasa-indonesia') { $n = (int) substr($grade['slug'], 6); return 'Capaian Pembelajaran Bahasa Indonesia Kurikulum Merdeka (' . ($n <= 2 ? 'Fase A' : ($n <= 4 ? 'Fase B' : ($n <= 6 ? 'Fase C' : 'Fase D'))) . ')'; }
    if ($grade && $country['code'] === 'id' && isset($grade['subject']) && $grade['subject'] === 'informatika') return 'Capaian Pembelajaran Informatika Kurikulum Merdeka, ' . ((int) substr($grade['slug'], 6) >= 10 ? 'Fase E (SMA)' : 'Fase D (SMP)');
    if ($grade && $country['code'] === 'ar' && isset($grade['subject']) && $grade['subject'] === 'educacion-digital') return 'NAP de Educación Digital, Programación y Robótica (Res. CFE 343/18), educación secundaria, ' . ((int) $grade['slug'] <= 3 ? 'ciclo básico' : 'ciclo orientado');
    if ($grade && $country['code'] === 'ar' && isset($grade['subject']) && $grade['subject'] === 'lengua') { $n = (int) $grade['slug']; return substr($grade['slug'], -5) === 'grado' ? 'NAP de Lengua, ' . ($n <= 3 ? 'primer ciclo de la educación primaria' : 'segundo ciclo de la educación primaria') : ($n <= 3 ? 'NAP de Lengua, ciclo básico de la educación secundaria' : 'NAP de Lengua y Literatura, ciclo orientado de la educación secundaria'); }
    if ($grade && $country['code'] === 'ar' && isset($grade['subject']) && $grade['subject'] === 'english') return strpos($grade['slug'], 'grado') !== false ? 'NAP de Lenguas Extranjeras, primaria (Res. CFE 181/12)' : 'NAP de Lenguas Extranjeras, secundaria (Res. CFE 181/12)';
    if ($grade && $country['code'] === 'es' && isset($grade['subject']) && $grade['subject'] === 'english') return strpos($grade['slug'], 'bachillerato') !== false ? 'LOMLOE, Bachillerato: Lengua Extranjera I y II (Real Decreto 243/2022)' : (strpos($grade['slug'], 'eso') !== false ? 'LOMLOE, ESO: Lengua Extranjera (Real Decreto 217/2022)' : 'LOMLOE, Educación Primaria: Lengua Extranjera (Real Decreto 157/2022)');
    if ($grade && $country['code'] === 'tr' && isset($grade['subject']) && $grade['subject'] === 'turkce') return (int) $grade['slug'] <= 4 ? 'Türkiye Yüzyılı Maarif Modeli İlkokul Türkçe Dersi Öğretim Programı' : 'Türkiye Yüzyılı Maarif Modeli Ortaokul Türkçe Dersi Öğretim Programı';
    if ($grade && $country['code'] === 'tr' && isset($grade['subject']) && $grade['subject'] === 'english') return ((int)$grade['slug'] >= 9) ? 'Türkiye Yüzyılı Maarif Modeli: İngilizce Dersi Öğretim Programı (ortaöğretim 9-12)' : 'Türkiye Yüzyılı Maarif Modeli: İngilizce Dersi Öğretim Programı (temel eğitim)';
    if ($grade && $country['code'] === 'br' && isset($grade['subject']) && $grade['subject'] === 'english') return preg_match('/-serie$/', $grade['slug']) ? 'BNCC: Linguagens e suas Tecnologias, Língua Inglesa (Ensino Médio)' : 'BNCC: Língua Inglesa (Ensino Fundamental – Anos Finais)';
    if ($grade && $country['code'] === 'br' && isset($grade['subject']) && $grade['subject'] === 'science') return preg_match('/-serie$/', $grade['slug']) ? 'BNCC: Ciências da Natureza e suas Tecnologias (Ensino Médio)' : 'BNCC: Ciências (Ensino Fundamental)';
    if ($grade && $country['code'] === 'it' && isset($grade['subject']) && $grade['subject'] === 'science') return preg_match('/-liceo$/', $grade['slug']) ? 'Indicazioni nazionali per i licei: fisica e scienze naturali del liceo scientifico (DM 211/2010)' : 'Indicazioni nazionali per il curricolo: scienze (2012)';
    if ($grade && $country['code'] === 'fr' && isset($grade['subject']) && $grade['subject'] === 'science') { $fs = $grade['slug']; if (in_array($fs, array('cp', 'ce1', 'ce2'), true)) return 'Programme de sciences et technologie du cycle 2 : Questionner le monde (2026)'; if (in_array($fs, array('cm1', 'cm2', '6e'), true)) return 'Programme de sciences et technologie du cycle 3 (2026)'; if (in_array($fs, array('5e', '4e', '3e'), true)) return 'Programmes de physique-chimie et de SVT du cycle 4 (2020)'; return $fs === 'seconde' ? 'Programmes de physique-chimie et de SVT de seconde (2019)' : 'Programmes des enseignements de spécialité physique-chimie et SVT (2019)'; }
    if ($grade && $country['code'] === 'cn' && isset($grade['subject']) && $grade['subject'] === 'science') { $n = (int) substr($grade['slug'], 6); return $n <= 6 ? '义务教育科学课程标准（2022年版）' : ($n <= 9 ? '义务教育物理、化学、生物学、地理课程标准（2022年版）' : '普通高中物理、化学、生物学、地理课程标准（2017年版2020年修订）'); }
    if ($grade && $country['code'] === 'au' && isset($grade['subject']) && $grade['subject'] === 'maths' && in_array($grade['slug'], array('year-11', 'year-12'), true)) return 'Australian Curriculum: Senior Secondary Mathematical Methods and Specialist Mathematics';
    if ($grade && $country['code'] === 'au' && isset($grade['subject']) && $grade['subject'] === 'english' && in_array($grade['slug'], array('year-11', 'year-12'), true)) return 'Australian Curriculum: Senior Secondary English (Units 1–4)';
    if ($grade && $country['code'] === 'au' && isset($grade['subject']) && $grade['subject'] === 'science' && in_array($grade['slug'], array('year-11', 'year-12'), true)) return 'Australian Curriculum: Senior Secondary Biology, Chemistry, Physics and Earth and Environmental Science';
    if ($grade && $country['code'] === 'be-vl' && isset($grade['subject']) && $grade['subject'] === 'nederlands') return strpos($grade['slug'], 'secundair-') === 0 ? 'Eindtermen Nederlands secundair onderwijs (Vlaanderen)' : 'Minimumdoelen Nederlands basisonderwijs (Vlaanderen)';
    if ($grade && $country['code'] === 'be-vl' && isset($grade['subject']) && $grade['subject'] === 'informatica') return 'Eindtermen ' . ((int)substr($grade['slug'], 10) <= 2 ? 'eerste' : 'tweede') . ' graad secundair onderwijs: digitale competentie en mediawijsheid (Vlaanderen)';
    if ($grade && $country['code'] === 'be-vl') { $bs = $grade['slug']; $sci = isset($grade['subject']) && $grade['subject'] === 'science'; if (isset($grade['subject']) && $grade['subject'] === 'english') { $gn = (int)substr($bs, 10); return 'Eindtermen Engels ' . ($gn <= 2 ? 'eerste' : ($gn <= 4 ? 'tweede' : 'derde')) . ' graad secundair onderwijs (Vlaanderen)'; } if (in_array($bs, array('biologie', 'fysica', 'chemie'), true)) return 'Eindtermen derde graad secundair onderwijs: ' . $grade['name'] . ' (Vlaanderen)'; if (strpos($bs, 'secundair-') === 0) return 'Eindtermen ' . array('', 'eerste', 'eerste', 'tweede', 'tweede', 'derde', 'derde')[(int)substr($bs, 10)] . ' graad secundair onderwijs: ' . ($sci ? 'natuurwetenschappen' : 'wiskunde') . ' (Vlaanderen)'; return $sci ? 'Minimumdoelen wetenschap en techniek basisonderwijs (Vlaanderen)' : 'Minimumdoelen wiskunde basisonderwijs (Vlaanderen)'; }
    if ($grade && $country['code'] === 'ar') { $sci = isset($grade['subject']) && $grade['subject'] === 'science'; $n = (int) $grade['slug']; $c = substr($grade['slug'], -5) === 'grado' ? ($n <= 3 ? 'primer ciclo de la educación primaria' : 'segundo ciclo de la educación primaria') : ($n <= 3 ? 'ciclo básico de la educación secundaria' : 'ciclo orientado de la educación secundaria'); return 'NAP de ' . ($sci ? 'Ciencias Naturales' : 'Matemática') . ', ' . $c; }
    if ($grade && $country['code'] === 'pl' && isset($grade['subject']) && $grade['subject'] === 'english') { $ps = $grade['slug']; if (strpos($ps, 'liceum-') === 0) return 'Podstawa programowa: język obcy nowożytny (liceum, wariant III.1)'; return in_array($ps, array('klasa-1', 'klasa-2', 'klasa-3'), true) ? 'Podstawa programowa: język obcy nowożytny (klasy 1–3)' : 'Podstawa programowa: język obcy nowożytny (klasy 4–8, wariant II.1)'; }
    if ($grade && $country['code'] === 'nl' && isset($grade['subject']) && $grade['subject'] === 'english') { $ns = $grade['slug']; if (in_array($ns, array('klas-4', 'klas-5', 'klas-6'), true)) return 'Examenprogramma Engelse taal en cultuur havo/vwo (examenblad.nl)'; return strpos($ns, 'groep-') === 0 ? 'Kerndoelen Engels primair onderwijs (SLO)' : 'Kerndoelen Engels onderbouw vo (SLO)'; }
    if ($grade && $country['code'] === 'be-fr' && isset($grade['subject']) && $grade['subject'] === 'english') return in_array($grade['slug'], array('s4', 's5', 's6'), true) ? 'Compétences terminales et savoirs requis en langues modernes (humanités générales et technologiques)' : 'Référentiel de langues modernes du tronc commun (FWB)';
    if ($grade && $country['code'] === 'be-fr' && isset($grade['subject']) && $grade['subject'] === 'francais') return in_array($grade['slug'], array('s4', 's5', 's6'), true) ? 'Compétences terminales et savoirs requis en français (humanités générales et technologiques)' : 'Référentiel de français et de langues anciennes du tronc commun';
    if ($grade && $country['code'] === 'be-fr' && isset($grade['subject']) && $grade['subject'] === 'informatique') return 'Informatique au secondaire supérieur (Fédération Wallonie-Bruxelles)';
    if ($grade && $country['code'] === 'be-fr') { $bs = $grade['slug']; $sci = isset($grade['subject']) && $grade['subject'] === 'science'; if (in_array($bs, array('s4', 's5', 's6'), true)) return 'Compétences terminales et savoirs requis en ' . ($sci ? 'sciences' : 'mathématiques') . ' (humanités générales et technologiques)'; return $sci ? 'Référentiel de sciences du tronc commun (FWB)' : 'Référentiel de mathématiques du tronc commun (FWB)'; }
    if ($grade && $country['code'] === 'nl' && isset($grade['subject']) && $grade['subject'] === 'nederlands') return strpos($grade['slug'], 'klas-') === 0 ? 'Conceptkerndoelen Nederlands onderbouw vo (SLO)' : 'Kerndoelen Nederlands primair onderwijs (SLO)';
    if ($grade && $country['code'] === 'nl' && isset($grade['subject']) && $grade['subject'] === 'informatica') return $grade['slug'] === 'klas-4' ? 'Examenprogramma informatica havo/vwo' : 'Conceptkerndoelen digitale geletterdheid onderbouw vo (SLO)';
    if ($grade && $country['code'] === 'nl' && in_array($grade['slug'], array('wiskunde-a', 'wiskunde-b', 'biologie', 'natuurkunde', 'scheikunde'), true)) return 'Examenprogramma ' . lcfirst($grade['name']) . ' havo/vwo (examenblad.nl)';
    if ($grade && $country['code'] === 'nl' && strpos($grade['slug'], 'klas-') === 0) return isset($grade['subject']) && $grade['subject'] === 'science' ? 'Conceptkerndoelen mens en natuur onderbouw vo (SLO)' : 'Conceptkerndoelen rekenen-wiskunde onderbouw vo (SLO)';
    if ($country['code'] === 'jp' && $grade) {      // Japan: 小学校・中学校（平成29年告示）、高等学校（平成30年告示）
        $sci = isset($grade['subject']) && $grade['subject'] === 'science';
        $n = strpos($grade['slug'], 'grade-') === 0 ? (int) substr($grade['slug'], 6) : 0;
        if (isset($grade['subject']) && $grade['subject'] === 'japanese') {
            if ($n >= 1 && $n <= 6) return '小学校学習指導要領（平成29年告示）国語';
            if ($n >= 7) return '中学校学習指導要領（平成29年告示）国語';
            return '高等学校学習指導要領（平成30年告示）国語（現代の国語・言語文化）';
        }
        if (isset($grade['subject']) && $grade['subject'] === 'english') {
            if ($n >= 3 && $n <= 4) return '小学校学習指導要領（平成29年告示）外国語活動';
            if ($n >= 5 && $n <= 6) return '小学校学習指導要領（平成29年告示）外国語（英語）';
            if ($n >= 7) return '中学校学習指導要領（平成29年告示）外国語（英語）';
            return '高等学校学習指導要領（平成30年告示）外国語（英語コミュニケーション・論理・表現）';
        }
        if (isset($grade['subject']) && $grade['subject'] === 'home') {
            if ($grade['slug'] === 'elementary') return '小学校学習指導要領（平成29年告示）家庭';
            if ($grade['slug'] === 'chu-home') return '中学校学習指導要領（平成29年告示）技術・家庭（家庭分野）';
            return '高等学校学習指導要領（平成30年告示）家庭（家庭基礎）';
        }
        if (isset($grade['subject']) && $grade['subject'] === 'health') {
            if ($grade['slug'] === 'elementary') return '小学校学習指導要領（平成29年告示）体育（保健領域）';
            if ($grade['slug'] === 'chu-health') return '中学校学習指導要領（平成29年告示）保健体育（保健分野）';
            return '高等学校学習指導要領（平成30年告示）保健体育（科目保健）';
        }
        if (isset($grade['subject']) && $grade['subject'] === 'social') {
            if ($n >= 1 && $n <= 6) return '小学校学習指導要領（平成29年告示）社会';
            if (strpos($grade['slug'], 'chu-') === 0) return '中学校学習指導要領（平成29年告示）社会';
            $gr = in_array($grade['slug'], array('geography-general', 'history-general', 'geography-inquiry'), true) ? '地理歴史' : '公民';
            return '高等学校学習指導要領（平成30年告示）' . $gr . '：' . $grade['name'];
        }
        if ($n >= 1 && $n <= 6) return '小学校学習指導要領（平成29年告示）' . ($sci ? '理科' : '算数');
        if ($n >= 7) return '中学校学習指導要領（平成29年告示）' . ($sci ? '理科' : '数学');
        return '高等学校学習指導要領（平成30年告示）' . ($sci ? '理科' : '数学') . '：' . $grade['name'];
    }
    if ($grade && isset($grade['subject']) && $grade['subject'] !== 'math' && $grade['subject'] !== 'maths') return subject_standard($country, $grade['subject']);
    if ($country['code'] === 'kr' && $grade && $grade['slug'] === 'kindergarten') return '2019 개정 누리과정';
    if ($country['code'] === 'cn' && $grade && $grade['slug'] === 'kindergarten') return '3-6岁儿童学习与发展指南';
    if ($country['code'] === 'tr' && $grade && $grade['slug'] === 'okul-oncesi') return 'Türkiye Yüzyılı Maarif Modeli Okul Öncesi Eğitim Programı';
    if ($country['code'] === 'cn' && $grade && strpos($grade['slug'], 'grade-') !== 0) return '普通高中数学课程标准（2017年版2020年修订）';
    if ($country['code'] === 'ch' && $grade && strpos($grade['slug'], 'gymnasium-') === 0) return 'Rahmenlehrplan Gymnasiale Maturitätsschulen (EDK 2024)';
    if ($country['code'] === 'se' && $grade && strpos($grade['slug'], 'matematik-') === 0) return 'Ämnesplan i matematik för gymnasieskolan (Gy25)';
    if ($country['code'] === 'se' && $grade && $grade['slug'] === 'forskoleklass') return 'Lgr22, förskoleklassen';
    return $country['standard'];
}
function get_grade($c, $s, $g) { return q1('SELECT * FROM ws_grade WHERE country=? AND subject=? AND slug=?', array($c, $s, $g)); }
function get_unit($c, $s, $g, $u) {
    return q1('SELECT * FROM ws_unit WHERE country=? AND subject=? AND grade=? AND slug=?', array($c, $s, $g, $u));
}
function list_units($c, $s, $g, $full = false) {
    $cols = $full ? '*' : 'slug,title,short_title,domain,standard_code,pdf_url,sort,updated';
    return qa("SELECT $cols FROM ws_unit WHERE country=? AND subject=? AND grade=? ORDER BY sort, slug",
              array($c, $s, $g));
}
/* sets_json = the sets of the unit; math units may end with {"more": base64 gzip JSON} =
   extra questions with new numbers for the second time (tools/more_build.py, api/more.php). */
function sets_of($json) {
    $a = json_decode((string)$json, true);
    $out = array();
    if (is_array($a)) foreach ($a as $s) { if (is_array($s) && isset($s['items'])) $out[] = $s; }
    return $out;
}
function more_of($json) {
    $a = json_decode((string)$json, true);
    if (is_array($a)) foreach ($a as $s) { if (is_array($s) && isset($s['more']) && is_string($s['more'])) return $s['more']; }
    return '';
}
function has_more($json) { return strpos((string)$json, '{"more":"') !== false; }
/* "Save to Pinterest" link for a page: the tall pin.png picture, the page URL and a short description.
   A plain link (no Pinterest script), so nothing is loaded until someone clicks it. */
function pin_link($page_path, $desc, $class = 'ws-pin') {
    $img = preview_path($page_path);
    if (!$img) return '';
    $href = 'https://www.pinterest.com/pin/create/button/?url=' . rawurlencode(abs_url($page_path))
          . '&media=' . rawurlencode(abs_url(preg_replace('#preview\.png$#', 'pin.png', $img)))
          . '&description=' . rawurlencode($desc);
    return '<a class="' . $class . '" href="' . h($href) . '" target="_blank" rel="noopener nofollow">'
         . '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a6.5 6.5 0 0 0-6.5 6.5c0 4.6 6.5 13.5 6.5 13.5s6.5-8.9 6.5-13.5A6.5 6.5 0 0 0 12 2zm0 9a2.5 2.5 0 1 1 0-5 2.5 2.5 0 0 1 0 5z"/></svg>' . h(T('pin_save')) . '</a>';
}

/* "Share with your class": the tools teachers use in that country (none that are not used there) */
function share_tools($cc, $page_path, $title, $extra = '') {
    $L = isset($GLOBALS['UI_LANG']) ? $GLOBALS['UI_LANG'] : 'en';
    $W = array(
        'en' => array('Share with your class', 'Copy link', 'Link copied'),
        'zh-TW' => array('分享給班上', '複製連結', '已複製'),
        'zh-CN' => array('分享给班级', '复制链接', '已复制'),
        'de' => array('Mit der Klasse teilen', 'Link kopieren', 'Link kopiert'),
        'tr' => array('Sınıfınla paylaş', 'Bağlantıyı kopyala', 'Kopyalandı'),
        'nl' => array('Delen met de klas', 'Link kopiëren', 'Link gekopieerd'),
        'pl' => array('Udostępnij klasie', 'Kopiuj link', 'Link skopiowany'),
        'sv' => array('Dela med klassen', 'Kopiera länk', 'Länken är kopierad'),
        'nb' => array('Del med klassen', 'Kopier lenke', 'Lenken er kopiert'),
        'da' => array('Del med klassen', 'Kopier link', 'Linket er kopieret'),
        'vi' => array('Chia sẻ với lớp', 'Sao chép liên kết', 'Đã sao chép'),
        'id' => array('Bagikan ke kelas', 'Salin tautan', 'Tautan disalin'),
        'fr' => array('Partager avec la classe', 'Copier le lien', 'Lien copié'),
        'pt-BR' => array('Compartilhar com a turma', 'Copiar link', 'Link copiado'),
        'it' => array('Condividi con la classe', 'Copia il link', 'Link copiato'),
        'es' => array('Compartir con la clase', 'Copiar enlace', 'Enlace copiado'),
        'th' => array('แชร์ให้เพื่อนในห้อง', 'คัดลอกลิงก์', 'คัดลอกแล้ว'),
        'ko' => array('우리 반과 공유하기', '링크 복사', '복사했어요'),
        'ja' => array('クラスで共有する', 'リンクをコピー', 'コピーしました'),
    );
    $w = isset($W[$L]) ? $W[$L] : (isset($W[substr($L, 0, 2)]) ? $W[substr($L, 0, 2)] : $W['en']);
    $u = abs_url($page_path); $eu = rawurlencode($u); $et = rawurlencode($title);
    $wa = array('uk', 'ie', 'nz', 'my', 'in', 'za', 'ng', 'sg', 'de', 'ch', 'at', 'fr', 'it', 'es', 'mx', 'ar', 'br', 'id', 'tr');
    $I = array(   // small line icons (no brand logos)
        'board' => '<path d="M3 5h18v11H3zM8 20h8M12 16v4"/>',
        'team'  => '<circle cx="9" cy="8" r="3"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><circle cx="17" cy="9" r="2.4"/><path d="M16 14.2c2.9.2 5 2.5 5 5.8"/>',
        'chat'  => '<path d="M4 5h16v11H9l-5 4z"/>',
        'bell'  => '<path d="M6 16V11a6 6 0 0 1 12 0v5l2 2H4zM10 21h4"/>',
        'link'  => '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
    );
    $t = array();
    if ($cc !== 'cn') {
        $t[] = array('board', 'Google Classroom', 'https://classroom.google.com/share?url=' . $eu . '&title=' . $et);
        $t[] = array('team', 'Microsoft Teams', 'https://teams.microsoft.com/share?href=' . $eu . '&msgText=' . $et . '&preview=true');
    }
    if ($cc === 'us' || $cc === 'us-tx') $t[] = array('bell', 'Remind', 'https://www.remind.com/v1/share?url=' . $eu . '&referrer=' . rawurlencode(SITE_HOME));
    if (in_array($cc, $wa, true)) $t[] = array('chat', 'WhatsApp', 'https://wa.me/?text=' . rawurlencode($title . ' ' . $u));
    if ($cc === 'tw' || $cc === 'th') $t[] = array('chat', 'LINE', 'https://social-plugins.line.me/lineit/share?url=' . $eu);
    if ($cc === 'kr') $t[] = array('chat', 'BAND', 'https://band.us/plugin/share?body=' . rawurlencode($title . "\n" . $u) . '&route=' . rawurlencode(SITE_HOME));
    if ($cc === 'ph') $t[] = array('chat', 'Facebook', 'https://www.facebook.com/sharer/sharer.php?u=' . $eu);
    $svg = function ($k) use ($I) { return '<svg viewBox="0 0 24 24" aria-hidden="true">' . $I[$k] . '</svg>'; };
    $r = '<div class="ws-tools"><span class="ws-tools-h">' . h($w[0]) . '</span>';
    foreach ($t as $x)
        $r .= '<a href="' . h($x[2]) . '" target="_blank" rel="noopener nofollow">' . $svg($x[0]) . h($x[1]) . '</a>';
    $r .= $extra;   // e.g. Save to Pinterest, in the same row
    $r .= '<button type="button" data-u="' . h($u) . '" data-ok="' . h($w[2]) . '" onclick="var b=this;if(navigator.clipboard){navigator.clipboard.writeText(b.dataset.u).then(function(){b.lastChild.textContent=b.dataset.ok;});}">'
        . $svg('link') . '<span>' . h($w[1]) . '</span></button></div>';
    return $r;
}

/* the same unit in other countries (tools/build_hreflang.py): array(hreflang => path), without the page itself */
function unit_alternates($cc, $subject, $grade, $slug) {
    static $map = array();
    if (!isset($map[$cc])) {
        $f = __DIR__ . '/hreflang/' . basename($cc) . '.json';
        $map[$cc] = is_file($f) ? (json_decode((string)file_get_contents($f), true) ?: array()) : array();
    }
    $k = $subject . '/' . $grade . '/' . $slug;
    return isset($map[$cc][$k]) ? $map[$cc][$k] : array();
}

/* date of the last change to the explanations (tools/build_guide_dates.py): array('subject/grade/slug' => 'YYYY-MM-DD') */
function guide_dates($cc) {
    static $map = array();
    if (!isset($map[$cc])) {
        $f = __DIR__ . '/guide-dates/' . basename($cc) . '.json';
        $map[$cc] = is_file($f) ? (json_decode((string)file_get_contents($f), true) ?: array()) : array();
    }
    return $map[$cc];
}
/* the newer of the unit's own date and the date of its explanation */
function unit_updated($cc, $subject, $grade, $slug, $updated) {
    $g = guide_dates($cc);
    $k = $subject . '/' . $grade . '/' . $slug;
    return isset($g[$k]) && $g[$k] > (string)$updated ? $g[$k] : $updated;
}

/* path of the preview picture for a page path ('' when this server cannot draw it) */
function preview_path($page_path) {
    static $ok = null;
    if ($ok === null) $ok = function_exists('imagecreatetruecolor') && function_exists('imagettftext');
    return $ok ? rtrim($page_path, '/') . '/preview.png' : '';
}

/* rank block: <div data-lv=...>. mode = card | mini | tile */
/* 10-question round first and sets of 10 (trial: US Grade 3 math). Returns [sets, questions per set] */
function ten_mode($c, $s, $g) { return true; }   // every page (US Grade 3 math first, 2026-12-06)
function set_shape($c, $s, $g) { return ten_mode($c, $s, $g) ? array(10, 10) : array(5, 20); }
// exam units: set names are written in English (Starter, Core, Stretch, Challenge, Exam level); show them in the page language
function exam_set_title($t) {
    static $M = array(
        'de' => array('Einstieg', 'Grundlagen', 'Vertiefung', 'Herausforderung', 'Prüfungsniveau'),
        'fr' => array('Échauffement', 'Bases', 'Approfondissement', 'Défi', 'Niveau examen'),
        'it' => array('Riscaldamento', 'Basi', 'Approfondimento', 'Sfida', 'Livello d’esame'),
        'pt-BR' => array('Aquecimento', 'Base', 'Aprofundamento', 'Desafio', 'Nível de prova'),
        'ko' => array('워밍업', '기본', '심화', '도전', '실전'),
        'zh-TW' => array('暖身', '基礎', '進階', '挑戰', '考試程度'),
        'zh-CN' => array('热身', '基础', '进阶', '挑战', '考试水平'),
        'tr' => array('Isınma', 'Temel', 'Pekiştirme', 'Zorlu', 'Sınav düzeyi'),
        'id' => array('Pemanasan', 'Dasar', 'Pendalaman', 'Tantangan', 'Tingkat ujian'),
        'es' => array('Calentamiento', 'Base', 'Profundización', 'Desafío', 'Nivel de examen'),
        'nl' => array('Opwarmen', 'Basis', 'Verdieping', 'Uitdaging', 'Examenniveau'),
        'pl' => array('Rozgrzewka', 'Podstawy', 'Pogłębienie', 'Wyzwanie', 'Poziom egzaminu'),
        'vi' => array('Khởi động', 'Cơ bản', 'Nâng cao', 'Thử thách', 'Mức đề thi'),
        'th' => array('อุ่นเครื่อง', 'พื้นฐาน', 'เสริมความเข้าใจ', 'ท้าทาย', 'ระดับข้อสอบ'),
        'sv' => array('Uppvärmning', 'Grund', 'Fördjupning', 'Utmaning', 'Provnivå'),
        'nb' => array('Oppvarming', 'Grunnlag', 'Fordypning', 'Utfordring', 'Prøvenivå'),
        'da' => array('Opvarmning', 'Grundlag', 'Fordybelse', 'Udfordring', 'Prøveniveau'),
    );
    $lang = isset($GLOBALS['UI_LANG']) ? $GLOBALS['UI_LANG'] : 'en';
    if (!isset($M[$lang]) && strpos($lang, 'es-') === 0) $lang = 'es';
    if (!isset($M[$lang])) return $t;
    $keys = array('Starter', 'Core', 'Stretch', 'Challenge', 'Exam level');
    return preg_replace_callback('/^(Starter|Core|Stretch|Challenge|Exam level)\b/', function ($m) use ($M, $lang, $keys) { return $M[$lang][array_search($m[1], $keys)]; }, $t);
}
function is_exam_subject($s) { return $s === 'dmv' || $s === 'dtz' || $s === 'goethe-zertifikat-b1' || $s === 'einbuergerungstest' || $s === 'examen-civique' || $s === 'ccse' || $s === 'knm' || $s === 'staatsbuergerschaftstest' || $s === 'life-in-the-uk-test' || $s === 'canadian-citizenship-test' || $s === 'australian-citizenship-test' || $s === 'teoriproeve' || $s === 'frsc-driving-test' || $s === 'kpp-theory-test' || $s === 'rijbewijs' || $s === 'permis-de-conduire' || $s === 'theoriepruefung' || $s === 'fuehrerscheintest' || $s === 'thi-lai-xe' || $s === 'examen-de-manejo' || $s === 'ehliyet-sinavi' || $s === 'ujian-sim' || $s === 'driving-test' || $s === 'korkortsteori' || $s === 'teoriprove' || $s === 'code-de-la-route' || $s === 'quiz-patente' || $s === 'test-dgt' || $s === 'simulado-detran' || $s === 'prawo-jazdy' || $s === 'theorie-examen' || $s === 'btt' || $s === 'fuehrerschein' || $s === 'dkt' || $s === 'll-test' || $s === 'lto-exam' || $s === 'road-code-test' || $s === 'driver-theory-test' || $s === 'learners-licence-test' || $s === 'theory-test' || $s === 'g1-test' || $s === 'knowledge-test' || $s === 'psat' || $s === 'isee' || $s === 'ssat' || $s === 'hspt' || $s === 'map-growth' || $s === 'i-ready' || $s === 'ndsa' || $s === 'sd-saa' || $s === 'wy-topp' || $s === 'ak-star' || $s === 'dc-cape' || $s === 'sc-ready' || $s === 'acap' || $s === 'leap' || $s === 'ksa' || $s === 'ostp' || $s === 'osas' || $s === 'rise' || $s === 'isasp' || $s === 'kap' || $s === 'nevada-sbac' || $s === 'atlas' || $s === 'maap' || $s === 'connecticut-sbac' || $s === 'nscas' || $s === 'nm-mssa' || $s === 'isat' || $s === 'dessa' || $s === 'hsa' || $s === 'wvgsa' || $s === 'nh-sas' || $s === 'mea' || $s === 'vtcap' || $s === 'ricas' || $s === 'montana-mast' ||  $s === '11-plus' || $s === 'eqao' || $s === 'fsa' || $s === 'pat' || $s === 'staar' || $s === 'regents' || $s === 'fast' || $s === 'florida-eoc' || $s === 'caaspp' || $s === 'pssa' || $s === 'nc-eog-eoc' || $s === 'ohio-state-tests' || $s === 'virginia-sol' || $s === 'm-step' || $s === 'njsla' || $s === 'iar-isa' || $s === 'mcas' || $s === 'tcap' || $s === 'ilearn' || $s === 'aasa-azsci' || $s === 'cmas' || $s === 'sba-wcas' || $s === 'mcap' || $s === 'missouri-map' || $s === 'wisconsin-forward' || $s === 'mca' || $s === 'keystone-exams' || $s === 'georgia-milestones' || $s === 'diploma-exams' || $s === 'graduation-assessments' || $s === 'ks2-sats' || $s === 'sat' || $s === 'act' || $s === 'naplan' || $s === 'jee-main' || $s === 'neet' || $s === 'enem' || $s === 'suneung' || $s === 'lgs' || $s === 'yks' || $s === 'utbk' || $s === 'tka' || $s === 'abitur' || $s === 'brevet' || $s === 'bac' || $s === 'invalsi' || $s === 'maturita' || $s === 'pau' || $s === 'exani-ii' || $s === 'eindexamen' || $s === 'egzamin-osmoklasisty' || $s === 'matura' || $s === 'cbse-class-10' || $s === 'cbse-class-12' || $s === 'waec' || $s === 'jamb' || $s === 'thpt' || $s === 'vao-lop-10' || $s === 'gcse' || $s === 'ap' || $s === 'ged' || $s === 'asvab' || $s === 'psle' || $s === 'o-level' || $s === 'a-level' || $s === 'hsc' || $s === 'vce' || $s === 'qce' || $s === 'wace'; }   // 1000 questions per unit, exam-stage goals
function rank_attrs($c, $s, $g, $units, $name, $mode) {
    list($sets, $per) = set_shape($c, $s, $g);
    if (is_exam_subject($s)) $sets = 100;
    $list = array();
    foreach ($units as $u) $list[] = $per === 20 ? array(prog_key($c, $s, $g, $u['slug']), $sets) : array(prog_key($c, $s, $g, $u['slug']), $sets, $per);
    return ' data-lv="' . h(prog_key($c, $s, $g)) . '" data-lv-mode="' . h($mode) . '" data-lv-name="' . h($name)
         . '" data-lv-units="' . h(json_encode($list)) . '"' . (is_exam_subject($s) ? ' data-lv-kind="exam"' : '');
}
function prog_key($c, $s, $g, $u = '') {   // localStorage key prefix
    return $c . '-' . $s . '-' . $g . ($u !== '' ? '-' . $u : '');
}
