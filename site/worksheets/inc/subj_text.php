<?php
/* 教科ページの上の短い紹介（アイコンつき 3 つの特長）。言語ごとの文言。ないときは同じ言語の基本形、それもなければ英語 */
function subj_feats($lang) {
    static $F = array(
        'en'    => array('Short lessons', '100 questions per skill', 'Worksheets with answers'),
        'zh-TW' => array('簡短講解', '每單元 100 題練習', '學習單附答案'),
        'zh-CN' => array('简短讲解', '每单元 100 道练习', '练习单附答案'),
        'ja'    => array('短いレッスン', '1単元100問', '答えつきプリント'),
        'ko'    => array('짧은 설명', '단원마다 100문제 연습', '정답이 있는 학습지'),
        'de'    => array('Kurze Erklärungen', '100 Aufgaben pro Thema', 'Arbeitsblätter mit Lösungen'),
        'fr'    => array('Leçons courtes', '100 exercices par notion', 'Fiches avec corrigés'),
        'it'    => array('Spiegazioni brevi', '100 esercizi per argomento', 'Schede con soluzioni'),
        'es'    => array('Explicaciones breves', '100 ejercicios por tema', 'Fichas con soluciones'),
        'es-MX' => array('Explicaciones breves', '100 ejercicios por tema', 'Fichas con respuestas'),
        'es-AR' => array('Explicaciones breves', '100 ejercicios por tema', 'Fichas con respuestas'),
        'pt-BR' => array('Explicações curtas', '100 exercícios por conteúdo', 'Atividades com gabarito'),
        'nl'    => array('Korte uitleg', '100 vragen per onderwerp', 'Werkbladen met antwoorden'),
        'pl'    => array('Krótkie wyjaśnienia', '100 zadań w każdym temacie', 'Karty pracy z odpowiedziami'),
        'sv'    => array('Korta genomgångar', '100 uppgifter per område', 'Arbetsblad med facit'),
        'nb'    => array('Korte gjennomganger', '100 oppgaver per emne', 'Arbeidsark med fasit'),
        'da'    => array('Korte gennemgange', '100 opgaver per emne', 'Arbejdsark med facit'),
        'tr'    => array('Kısa konu anlatımı', 'Her konuda 100 soru', 'Cevaplı çalışma kâğıtları'),
        'id'    => array('Penjelasan singkat', '100 soal per materi', 'Lembar kerja dengan kunci jawaban'),
        'vi'    => array('Bài giảng ngắn', '100 câu luyện tập mỗi bài', 'Phiếu bài tập có đáp án'),
        'th'    => array('บทเรียนสั้น ๆ', 'แบบฝึก 100 ข้อต่อเรื่อง', 'ใบงานพร้อมเฉลย'),
    );
    if (isset($F[$lang])) return $F[$lang];
    $b = substr($lang, 0, 2);
    foreach ($F as $k => $v) if (substr($k, 0, 2) === $b) return $v;
    return $F['en'];
}
/* アイコン（線画の SVG。ロゴは使わない） */
function subj_icon($k, $sz = 22) {
    static $I = array(
        'range' => '<path d="M4 19V9M10 19V5M16 19v-7M22 19H2"/>',
        'lesson' => '<path d="M4 5.5C6.5 4 9.5 4 12 5.5v14C9.5 18 6.5 18 4 19.5zM20 5.5C17.5 4 14.5 4 12 5.5v14c2.5-1.5 5.5-1.5 8 0z"/>',
        'quiz' => '<circle cx="12" cy="12" r="9"/><path d="M8 12.5l2.8 2.8L16.5 9.5"/>',
        'print' => '<path d="M7 9V3h10v6M7 17H4v-7h16v7h-3M7 14h10v7H7z"/>',
        'free' => '<path d="M20 12l-8 8-9-9V3h8z"/><circle cx="7.5" cy="7.5" r="1.5"/>',
        'pencil' => '<path d="M15.5 4.5l4 4L8 20H4v-4zM13 7l4 4"/>',
        'book' => '<path d="M5 4h11a3 3 0 0 1 3 3v13H8a3 3 0 0 1-3-3zM5 17a3 3 0 0 1 3-3h11"/>',
        'cap' => '<path d="M2 9l10-5 10 5-10 5zM6 11v5c0 1.7 2.7 3 6 3s6-1.3 6-3v-5M22 9v6"/>',
        'list' => '<path d="M9 6h11M9 12h11M9 18h11M4.5 6h.01M4.5 12h.01M4.5 18h.01"/>',
    );
    return '<svg viewBox="0 0 24 24" width="' . $sz . '" height="' . $sz . '" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' . $I[$k] . '</svg>';
}

/* 学年ボタンのアイコン：並びの前のほうは鉛筆、まん中は本、後ろのほうは卒業帽 */
function grade_icon($i, $n) {
    $f = $n > 1 ? $i / ($n - 1) : 0;
    return subj_icon($f < 0.34 ? 'pencil' : ($f < 0.67 ? 'book' : 'cap'), 22);
}
