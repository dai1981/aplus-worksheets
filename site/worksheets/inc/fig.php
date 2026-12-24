<?php
/* Figure quiz: 3 questions answered by moving the figure, first tab at the top of a geometry unit (the 10-question quiz is the second tab).
   Words and units: inc/fig/{country}.json ("units": "subject/grade/slug" => question types). Drawing: assets/fig.js + fig.css.
   A country without a file, or a unit that is not in the list, keeps the page as it was. */
define('FIG_VER', '20261224b');            // ?v= of fig.js / fig.css: change it when they change

function fig_unit($cc, $subject, $grade, $slug) {
    static $C = array();
    if (!isset($C[$cc])) {
        $f = __DIR__ . '/fig/' . $cc . '.json';
        $C[$cc] = preg_match('/^[a-z-]{2,6}$/', $cc) && is_file($f) ? json_decode((string)file_get_contents($f), true) : array();
    }
    $k = $subject . '/' . $grade . '/' . $slug;
    return isset($C[$cc]['units'][$k]) ? array('t' => $C[$cc]['t'], 'list' => $C[$cc]['units'][$k], 'lab' => lab_text($C[$cc], $k)) : null;
}
/* tabs + the figure box; the quiz follows inside <div id="figquiz"> (closed by the caller) */
function fig_open($f, $pkey) {
    $t = $f['t'];
    return '<link rel="stylesheet" href="' . url('assets/fig.css') . '?v=' . FIG_VER . "\">\n"
         . '<div class="fg-tabs" role="tablist"><button type="button" class="fg-tab" role="tab" data-tab="fig" aria-selected="true" aria-controls="fig"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 20h18L12 5z" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round"/><circle cx="12" cy="5" r="3.4" fill="#f08a24"/></svg>' . h($t['tabFig'])
         . '</button><button type="button" class="fg-tab" role="tab" data-tab="quiz" aria-selected="false" aria-controls="figquiz" tabindex="-1">' . h($t['tabQuiz']) . "</button></div>\n"
         . '<section class="fg" id="fig" role="tabpanel" aria-label="' . h($t['tabFig']) . "\"></section>\n"
         . '<script>window.FIG=' . json_encode(array('key' => $pkey, 'list' => $f['list'], 't' => $t), JSON_UNESCAPED_UNICODE | JSON_HEX_TAG) . ";</script>\n"
         . '<script src="' . url('assets/fig.js') . '?v=' . FIG_VER . "\" defer></script>\n"
         . '<div id="figquiz" role="tabpanel" hidden>' . "\n";
}

/* Free play under the quiz: assets/fig-lab.js. "labs": unit => lab name, "lab": words (common "all" + one block for each lab) */
function lab_text($c, $k) {
    $n = isset($c['labs'][$k]) ? $c['labs'][$k] : '';
    return $n !== '' && isset($c['lab'][$n]) ? array('name' => $n, 't' => $c['lab'][$n] + $c['lab']['all']) : null;
}
function lab_html($f) {
    if (!$f['lab']) return '';
    $t = $f['lab']['t'];
    return '<section class="lb" id="figlab" aria-labelledby="lbt"><h2 class="lb-h" id="lbt">' . h($t['title']) . '</h2><div id="lbx"></div></section>' . "\n"
         . '<script>window.FIGLAB=' . json_encode($f['lab'], JSON_UNESCAPED_UNICODE | JSON_HEX_TAG) . ";</script>\n"
         . '<script src="' . url('assets/fig-lab.js') . '?v=' . FIG_VER . "\" defer></script>\n";
}
