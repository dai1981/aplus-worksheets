<?php
/* Figure quiz: 3 questions answered by moving the figure, first tab at the top of a geometry unit (the 10-question quiz is the second tab).
   Units: inc/fig/{country}.json ("u": "subject/grade/slug" => question types), words: inc/fig/t/{language}.json. Both are made by
   tools/fig/build.py (edit tools/fig/units.py and tools/fig/t/{language}.txt, not the JSON). Drawing: assets/fig.js + fig.css.
   A country without a file, or a unit that is not in the list, keeps the page as it was. */
define('FIG_VER', '20261231b');            // ?v= of fig.js / fig.css: change it when they change

function fig_unit($cc, $subject, $grade, $slug) {
    static $C = array();
    if (!isset($C[$cc])) {
        $f = __DIR__ . '/fig/' . $cc . '.json';
        $C[$cc] = preg_match('/^[a-z-]{2,6}$/', $cc) && is_file($f) ? json_decode((string)file_get_contents($f), true) : array();
    }
    $k = $subject . '/' . $grade . '/' . $slug;
    if (isset($C[$cc]['u'][$k]) && !isset($C[$cc]['t'])) {          // the words of the language
        $w = json_decode((string)@file_get_contents(__DIR__ . '/fig/t/' . $C[$cc]['lang'] . '.json'), true);
        if (!$w) return null;
        $C[$cc] += $w;
    }
    return isset($C[$cc]['u'][$k]) ? array('t' => $C[$cc]['t'], 'list' => $C[$cc]['u'][$k], 'lab' => lab_text($C[$cc], $k)) : null;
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
    $l = explode('=', isset($c['labs'][$k]) ? $c['labs'][$k] : '');      // "lab", "lab:first mode" or "lab=mode,mode" (only these modes)
    $n = explode(':', $l[0]);
    if ($n[0] === '' || !isset($c['lab'][$n[0]])) return null;
    foreach (array('dec', 'mul', 'div', 'pt', 'pl3') as $x) if (isset($c['t'][$x])) $c['lab']['all'][$x] = $c['t'][$x];
    return array('name' => $n[0], 'mode' => isset($n[1]) ? $n[1] : '', 'modes' => isset($l[1]) ? explode(',', $l[1]) : null, 't' => $c['lab'][$n[0]] + (isset($c['lab']['all']) ? $c['lab']['all'] : array()));
}
function lab_html($f) {
    if (!$f['lab']) return '';
    $t = $f['lab']['t'];
    return '<section class="lb" id="figlab" aria-labelledby="lbt"><h2 class="lb-h" id="lbt">' . h($t['title']) . '</h2><div id="lbx"></div></section>' . "\n"
         . '<script>window.FIGLAB=' . json_encode($f['lab'], JSON_UNESCAPED_UNICODE | JSON_HEX_TAG) . ";</script>\n"
         . '<script src="' . url('assets/fig-lab.js') . '?v=' . FIG_VER . "\" defer></script>\n";
}

/* Number figures: questions of the 10-question quiz that are answered by moving a figure (assets/fig-num.js; ws.js puts 3 of them in every round,
   so they count toward the score and the ranking), and free play under the quiz for the same units.
   Units: inc/fig/num-{country}.json, words: inc/fig/n/{language}.json, both made by tools/fig/build_num.py (edit tools/fig/units_num.py and tools/fig/n/). */
function num_unit($cc, $subject, $grade, $slug) {
    $f = __DIR__ . '/fig/p/' . $cc . '-' . $subject . '-' . $grade . '.json';       // science, social studies, computing: tools/fig/packs.py
    if (preg_match('/^[a-z0-9-]+$/', $cc . $subject . $grade) && is_file($f)) { $p = pack_unit(json_decode((string)file_get_contents($f), true), $slug); if ($p || !preg_match('/^(mat|toan|rekenen|wiskunde)/', $subject)) return $p; }   // maths: a pack for some units, number figures for the others
    $f = __DIR__ . '/fig/num-' . $cc . '.json';
    if (!preg_match('/^[a-z-]{2,6}$/', $cc) || !is_file($f)) return null;
    $c = json_decode((string)file_get_contents($f), true);
    $k = $subject . '/' . $grade . '/' . $slug;
    $q = null;
    if (!isset($c['u'][$k])) {                                       // a geometry unit: its own figures also go into the quiz (not the nets, which are tapped)
        $g = fig_unit($cc, $subject, $grade, $slug);
        if (!$g) return null;
        $q = array_values(array_filter(array_unique($g['list']), function ($x) { return strpos($x, 'net') !== 0; }));
        if (!$q) return null;
    }
    $w = json_decode((string)@file_get_contents(__DIR__ . '/fig/n/' . $c['lang'] . '.json'), true);
    if (!$w) return null;
    $u = $q ? array('q' => $q, 'lab' => '') : $c['u'][$k];
    return array('t' => $w['t'], 'o' => (object)$c['o'], 'q' => $u['q'], 'lab' => lab_text(array('labs' => array($k => $u['lab']), 'lab' => $w['lab'], 't' => $w['t']), $k));
}
/* one unit of a pack: its question types and sets, only the pictures and the words that they use */
function pack_unit($c, $slug) {
    if (!isset($c['u'][$slug])) return null;
    $w = json_decode((string)@file_get_contents(__DIR__ . '/fig/n/' . $c['w'] . '.json'), true);
    if (!$w) return null;
    $u = $c['u'][$slug];
    $p = array();
    $k = array_flip($w['c']);
    foreach ($u['d'] as $d) {
        if (isset($w['k']['s:' . $d['k']])) $k += array_flip($w['k']['s:' . $d['k']]);
        if (isset($d['p_'])) $p[$d['p_']] = $c['p'][$d['p_']];
    }
    if (!empty($u['w'])) $p['#world'] = $c['p']['#world'];          // the world map behind the grid (latitude and longitude)
    foreach ($u['q'] as $q) { $x = explode(':', $q); if ($x[0] !== 's' && isset($w['k'][$x[0]])) $k += array_flip($w['k'][$x[0]]); }
    $x = 'l:' . strtok($u['lab'], ':=');
    if (isset($w['k'][$x])) $k += array_flip($w['k'][$x]);
    $t = array_intersect_key($w['t'], $k + array('pctl' => 1, 'pl3' => 1)); $lt = array();
    if (isset($c['o']['num'])) {                                     // number figures and labs in a pack of this language (o.num), and its way to write numbers
        $m = json_decode((string)@file_get_contents(__DIR__ . '/fig/n/' . $c['o']['num'] . '.json'), true);
        $x = 0; foreach ($u['q'] as $q) if (strpos($q, 's:') !== 0) $x = 1;
        $lt = $m['t']; $t += $x ? $lt : array_intersect_key($lt, array_flip(array('dec', 'mul', 'div', 'pt', 'pct', 'pctl', 'col', 'uhr', 'metric', 'pl3')));
        $w['lab'] += $m['lab'];
    }
    return array('t' => $t, 'o' => (object)$c['o'], 'q' => $u['q'], 'd' => (object)$u['d'], 'p' => (object)$p, 'js' => $c['js'],
        'lab' => lab_text(array('labs' => array('x' => $u['lab']), 'lab' => $w['lab'], 't' => $lt), 'x'));
}
/* before the quiz: the data and the scripts (fig = the page also has the geometry figures, which load the same files) */
function num_open($n, $fig) {
    $v = '?v=' . FIG_VER;
    return ($fig ? '' : '<link rel="stylesheet" href="' . url('assets/fig.css') . $v . "\">\n")
         . '<script>window.FIGN=' . json_encode(array('t' => $n['t'], 'o' => $n['o'], 'q' => $n['q']) + (isset($n['js']) ? array('d' => $n['d'], 'p' => $n['p']) : array()), JSON_UNESCAPED_UNICODE | JSON_HEX_TAG) . ";</script>\n"
         . ($fig ? '' : '<script src="' . url('assets/fig.js') . $v . "\" defer></script>\n")
         . '<script src="' . url('assets/fig-num.js') . $v . "\" defer></script>\n"
         . implode('', array_map(function ($j) use ($v) { return '<script src="' . url('assets/' . $j . '.js') . $v . "\" defer></script>\n"; }, isset($n['js']) ? $n['js'] : array()));
}
