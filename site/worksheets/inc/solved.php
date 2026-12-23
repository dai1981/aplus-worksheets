<?php
/* "10 questions with answers": real text in the page HTML (the quiz itself is only data for ws.js, so search engines may not read it).
   Shown on every school-subject unit since 2026-12-23. Not on exam units, not on jp (noindex), and not on the 20 units in
   inc/solved-trial.json "off": those stay as they are to compare how many get indexed. */
function solved_on($path) {
    static $off = null;
    if ($off === null) {
        $j = json_decode((string)@file_get_contents(__DIR__ . '/solved-trial.json'), true);
        $off = is_array($j) && isset($j['off']) ? array_flip($j['off']) : array();
    }
    $p = trim($path, '/'); $s = explode('/', $p);
    return !isset($off[$p]) && $s[0] !== 'jp' && isset($s[1]) && !is_exam_subject($s[1]);
}
/* [heading, lead, "Show answer", "Answer"] */
function solved_text($lang) {
    static $W = array(
        'en' => array('10 questions with answers', 'Work each one out first, then open the answer to see how it is solved.', 'Show answer', 'Answer'),
        'ja' => array('解説つきの10問', 'まず自分で考えてから、答えを開いて解き方を確かめましょう。', '答えを見る', '答え'),
        'zh-TW' => array('10 題附解答', '先自己想一想，再打開答案看解法。', '看答案', '答案'),
        'zh-CN' => array('10 道题附答案', '先自己想一想，再打开答案看解法。', '看答案', '答案'),
        'ko' => array('풀이가 있는 10문제', '먼저 스스로 풀어 보고, 답을 열어 풀이를 확인하세요.', '답 보기', '답'),
        'de' => array('10 Aufgaben mit Lösungen', 'Überlege zuerst selbst und öffne dann die Lösung mit der Erklärung.', 'Lösung anzeigen', 'Lösung'),
        'fr' => array('10 questions corrigées', 'Cherche d’abord, puis ouvre la réponse pour voir l’explication.', 'Voir la réponse', 'Réponse'),
        'it' => array('10 domande con soluzioni', 'Prova prima da solo, poi apri la risposta per vedere la spiegazione.', 'Mostra la risposta', 'Risposta'),
        'es' => array('10 preguntas con respuestas', 'Piensa primero cada una y luego abre la respuesta para ver la explicación.', 'Ver la respuesta', 'Respuesta'),
        'es-AR' => array('10 preguntas con respuestas', 'Pensá primero cada una y después abrí la respuesta para ver la explicación.', 'Ver la respuesta', 'Respuesta'),
        'pt-BR' => array('10 questões com gabarito', 'Tente resolver primeiro e depois abra a resposta para ver a explicação.', 'Ver a resposta', 'Resposta'),
        'nl' => array('10 vragen met antwoorden', 'Denk eerst zelf na en open dan het antwoord met de uitleg.', 'Toon het antwoord', 'Antwoord'),
        'pl' => array('10 pytań z odpowiedziami', 'Najpierw spróbuj samodzielnie, potem otwórz odpowiedź z wyjaśnieniem.', 'Pokaż odpowiedź', 'Odpowiedź'),
        'sv' => array('10 frågor med svar', 'Tänk först själv och öppna sedan svaret med förklaringen.', 'Visa svaret', 'Svar'),
        'nb' => array('10 oppgaver med svar', 'Tenk først selv, og åpne så svaret med forklaringen.', 'Vis svaret', 'Svar'),
        'da' => array('10 opgaver med svar', 'Tænk først selv, og åbn så svaret med forklaringen.', 'Vis svaret', 'Svar'),
        'vi' => array('10 câu hỏi có đáp án', 'Hãy tự làm trước, rồi mở đáp án để xem lời giải.', 'Xem đáp án', 'Đáp án'),
        'th' => array('10 ข้อพร้อมเฉลย', 'ลองคิดเองก่อน แล้วเปิดดูเฉลยพร้อมคำอธิบาย', 'ดูเฉลย', 'คำตอบ'),
        'id' => array('10 soal dengan jawaban', 'Coba kerjakan dulu, lalu buka jawabannya untuk melihat pembahasan.', 'Lihat jawaban', 'Jawaban'),
        'tr' => array('Çözümlü 10 soru', 'Önce kendin düşün, sonra cevabı açıp çözümü gör.', 'Cevabı göster', 'Cevap'),
    );
    if (isset($W[$lang])) return $W[$lang];
    $b = strtok($lang, '-');
    return isset($W[$b]) ? $W[$b] : $W['en'];
}
/* one question from each of the first 10 sets (easy to hard), without a picture when there is one */
function solved_pick($sets) {
    $out = array(); $seen = array();
    foreach (array_slice($sets, 0, 10) as $i => $s) {
        $its = array_values($s['items']); $n = count($its); $best = null;
        for ($pass = 0; $pass < 2 && !$best; $pass++) {
            for ($j = 0; $j < $n; $j++) {
                $it = $its[($i * 3 + $j) % $n];
                if (isset($seen[$it['q'] . '|' . $it['c'][$it['a']]])) continue;   // the same instruction may be used for many questions
                if ($pass === 0 && stripos($it['q'] . implode('', $it['c']), '<svg') !== false) continue;
                $best = $it; break;
            }
        }
        if ($best) { $seen[$best['q'] . '|' . $best['c'][$best['a']]] = 1; $out[] = $best; }
    }
    return $out;
}
/* the right answer is always first in the data: put the choices in a fixed mixed order (picture labels A-D stay in order) */
function solved_choices($it) {
    $c = $it['c']; $lab = true;
    foreach ($c as $x) if (!preg_match('/^\s*(?:[A-H]|[A-Za-z]+ [A-H1-9])\s*$/', strip_tags($x))) $lab = false;
    if ($lab) { usort($c, function ($a, $b) { return strnatcmp(trim(strip_tags($a)), trim(strip_tags($b))); }); return $c; }
    $q = $it['q'];
    usort($c, function ($a, $b) use ($q) { return strcmp(md5($q . $a), md5($q . $b)); });
    return $c;
}
function solved_html($sets, $lang) {
    $w = solved_text($lang); $items = solved_pick($sets);
    if (count($items) < 10) return '';
    $r = '<section class="sn-solved" id="solved"><h2>' . h($w[0]) . '</h2><p>' . h($w[1]) . "</p>\n<ol>\n";
    foreach ($items as $it) {                        // question HTML is ours (content/*.json), as in body_html
        $r .= '<li><div class="q">' . $it['q'] . '</div><ul>';
        foreach (solved_choices($it) as $c) $r .= '<li>' . $c . '</li>';
        $r .= '</ul><details><summary>' . h($w[2]) . '</summary><p><b>' . h($w[3]) . ': ' . $it['c'][$it['a']] . '</b></p>'
            . (empty($it['e']) ? '' : '<div>' . $it['e'] . '</div>') . "</details></li>\n";
    }
    return $r . "</ol></section>\n";
}
