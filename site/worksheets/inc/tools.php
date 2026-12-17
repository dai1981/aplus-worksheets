<?php
/* Study tools: /worksheets/tools/{lang}/ and /worksheets/tools/{lang}/{slug}/, plus one grade calculator per country
   /worksheets/{country}/grade-calculator/.  Words: inc/tools/{lang}.json and grades.json, made by tools/study_tools/build.py.
   tools_section() and finder_box() put the tool buttons and the search bar on the country and home pages. */

// Where the tools and the search bar are live. '' = everywhere. Add codes with commas, then run tools/apu2_top/patch_tools.py.
define('TOOLS_LIVE_LANG', '');            // path codes of tool_langs()
define('TOOLS_LIVE_CC', '');              // countries with the grade calculator
define('TOOLS_VER', '20261218a');         // ?v= of find.css/js and tools.css/js: change it when they change
define('TOOLS_UPDATED', '2026-12-17');   // lastmod in the sitemap: change it when the tools change

/* path code => array(language of T(), html lang, hreflang) */
function tool_langs() {
    return array(
        'en' => array('en', 'en', 'en'), 'de' => array('de', 'de', 'de'), 'fr' => array('fr', 'fr', 'fr'), 'it' => array('it', 'it', 'it'),
        'es' => array('es', 'es', 'es'), 'pt' => array('pt-BR', 'pt-BR', 'pt'), 'nl' => array('nl', 'nl', 'nl'), 'pl' => array('pl', 'pl', 'pl'),
        'sv' => array('sv', 'sv', 'sv'), 'nb' => array('nb', 'nb', 'nb'), 'da' => array('da', 'da', 'da'), 'tr' => array('tr', 'tr', 'tr'),
        'id' => array('id', 'id', 'id'), 'vi' => array('vi', 'vi', 'vi'), 'th' => array('th', 'th', 'th'), 'ko' => array('ko', 'ko', 'ko'),
        'zh-cn' => array('zh-CN', 'zh-CN', 'zh-cn'), 'zh-tw' => array('zh-TW', 'zh-TW', 'zh-tw'),
    );
}
/* language of a country or page (en-GB, pt-BR, es-MX …) -> path code; null = no tools in this language (Japanese: eigo-duke.com has them) */
function tool_lang_of($lang) {
    $l = strtolower((string)$lang); $L = tool_langs();
    if (isset($L[$l])) return $l;
    $b = strtok($l, '-');
    return isset($L[$b]) ? $b : null;
}
function tools_live($code) { return $code && (TOOLS_LIVE_LANG === '' || in_array($code, explode(',', TOOLS_LIVE_LANG), true)); }
function tools_live_cc($cc) { return TOOLS_LIVE_CC === '' || in_array($cc, explode(',', TOOLS_LIVE_CC), true); }
function tool_json($name) {
    static $C = array();
    if (!isset($C[$name])) $C[$name] = json_decode((string)@file_get_contents(__DIR__ . '/tools/' . $name . '.json'), true);
    return $C[$name];
}
function tool_text($code) { return tool_json($code); }
function grade_tools() { return tool_json('grades'); }
/* Texas uses the page of the United States, British Columbia the page of Canada */
function grade_tool_country($cc) {
    static $A = array('us-tx' => 'us', 'ca-bc' => 'ca-on');
    $cc = isset($A[$cc]) ? $A[$cc] : $cc; $G = grade_tools();
    return isset($G[$cc]) && tools_live_cc($cc) ? $cc : null;
}
function tool_icon($slug) {
    static $P = array(
        'tools' => '<path d="M14.7 6.3a4 4 0 0 0-5.3 5L3 17.7 6.3 21l6.4-6.4a4 4 0 0 0 5-5.3l-2.6 2.6-2.6-.8-.8-2.6z"/>',
        'timer' => '<circle cx="12" cy="13.500" r="7.500"/><path d="M12 13.500V9.500M9.500 2.500h5M12 2.500v3.500"/>',
        'stopwatch' => '<circle cx="12" cy="13.500" r="7.500"/><path d="M12 13.500l3-3M9.500 2.500h5M12 2.500V6M18.500 6l1.500 1.500"/>',
        'random-name-picker' => '<circle cx="12" cy="13" r="8.500"/><path d="M12 13V4.500M12 13l7.500 4M12 13l-7.500 4M9.800 1.800h4.400L12 5z"/>',
        'random-group-generator' => '<circle cx="7" cy="7" r="2.800"/><circle cx="17" cy="7" r="2.800"/><path d="M2.500 18c0-3.200 2-5 4.500-5s4.500 1.800 4.500 5M12.500 18c0-3.200 2-5 4.500-5s4.500 1.800 4.500 5M2.500 21h9M12.500 21h9"/>',
        'dice-roller' => '<rect x="3" y="3" width="18" height="18" rx="4"/><path d="M8 8h.01M16 8h.01M12 12h.01M8 16h.01M16 16h.01" stroke-width="3"/>',
        'times-tables-practice' => '<path d="M3 3h18v18H3zM3 9h18M3 15h18M9 3v18M15 3v18"/><path d="M4.700 4.700l2.600 2.600M7.300 4.700L4.700 7.300"/>',
        'math-worksheet-generator' => '<path d="M5 2.500h10l4 4v15H5z"/><path d="M8 9h4M10 7v4M14 9h2.500M8 15l3 3M11 15l-3 3M14 15.500h2.500M14 18h2.500"/>',
        'flashcard-maker' => '<rect x="3" y="7" width="14" height="13" rx="2"/><path d="M7 7V4h14v13h-4M7 12h6M7 15.500h4"/>',
        'percentage-calculator' => '<path d="M19 5L5 19"/><circle cx="7" cy="7" r="3"/><circle cx="17" cy="17" r="3"/>',
        'word-counter' => '<path d="M4 4h16M4 8.500h16M4 13h9"/><path d="M5 18l1.500-1v5M10 17.500c2-1 3 1 1.500 2.500L10 22h3M16 17h3l-1.700 2c2.500 0 2 3-.8 3"/>',
        'grade-calculator' => '<rect x="4" y="2.500" width="16" height="19" rx="2"/><path d="M8 6.500h8M8 11h.01M12 11h.01M16 11h.01M8 15h.01M12 15h.01M8 18.500h.01M12 18.500h.01" stroke-width="2.200"/><path d="M16 14.500v4"/>',
    );
    return '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">' . (isset($P[$slug]) ? preg_replace('/(\.\d*?[1-9])0+(?=\D)/', '$1', $P[$slug]) : '') . '</svg>';
}
/* cards: array(href, icon slug, name) */
function tool_cards_of($code, $ccs = array(), $skip = '') {
    $X = tool_text($code); $G = grade_tools(); $o = array(); $seen = array();
    foreach ($ccs as $cc) {
        $g = grade_tool_country($cc);
        if (!$g || isset($seen[$g]) || $skip === 'g:' . $g) continue;
        $seen[$g] = 1;
        $o[] = array(url($g . '/grade-calculator/'), 'grade-calculator', $G[$g]['n'], $g);
    }
    foreach ($X['tools'] as $s => $t) if ($s !== $skip) $o[] = array(url('tools/' . $code . '/' . $s . '/'), $s, $t['n'], '');
    return $o;
}
function tool_cards_html($cards, $flags = false) {
    $h = '<ul class="apt">';
    foreach ($cards as $c) $h .= '<li><a href="' . h($c[0]) . '">' . tool_icon($c[1]) . '<b>' . h($c[2]) . '</b>' . ($flags && $c[3] !== '' ? '<i>' . flag_img($c[3]) . h(($k = get_country($c[3])) ? $k['name'] : '') . '</i>' : '') . '</a></li>';
    return $h . '</ul>';
}
/* tool buttons under the subjects and above the FAQ (learning first, tools after) */
function tools_section($lang, $ccs = array()) {
    $code = tool_lang_of($lang);
    if (!tools_live($code)) return '';
    $X = tool_text($code); $cards = tool_cards_of($code, $ccs); $n = 0;
    foreach ($cards as $c) if ($c[3] !== '') $n++;
    return '<section class="apt-s" id="tools"><h2><a href="' . url('tools/' . $code . '/') . '">' . h($X['btn']) . '</a></h2>' . tool_cards_html($cards, $n > 1) . "</section>\n";
}
/* search bar (a click opens the list of everything on the page, typing narrows it) and the button to the tools: subjects, grades, skills (api/find.php, loaded when the box is used) and tools */
function finder_box($lang, $ccs) {
    $code = tool_lang_of($lang);
    if (!tools_live($code) && TOOLS_LIVE_LANG !== '') return '';
    $X = $code ? tool_text($code) : array('ph' => '単元・学年・教科をさがす', 'none' => '見つかりませんでした。短いことばで試してください。', 'all' => '一覧');
    $o = '<div class="apf" data-cc="' . h(implode(',', $ccs)) . '" data-none="' . h($X['none']) . '"><div class="apf-r"><label><svg viewBox="0 0 24 24" width="26" height="26" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2.6"/><path d="M15.5 15.5L21 21" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"/></svg>'
       . '<input type="search" placeholder="' . h($X['ph']) . '" aria-label="' . h($X['ph']) . '" autocomplete="off" autocapitalize="none" spellcheck="false" role="combobox" aria-expanded="false" aria-controls="apf-l" enterkeyhint="search"></label>'
       . '<button type="button" class="apf-x" aria-label="×" hidden><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 7l10 10M17 7L7 17"/></svg></button><button type="button" class="apf-a" aria-controls="apf-l">' . h($X['all']) . '</button></div><div id="apf-l" class="apf-l" role="listbox" hidden></div></div>' . "\n";
    if (!$code || !$ccs) return $o;
    $n = array(); foreach (array_slice(tool_cards_of($code, array_slice($ccs, 0, 1)), 0, 3) as $c) $n[] = $c[2];      // button that goes down to the tools
    return $o . '<a class="apf-t" href="#tools"><span class="apf-ti">' . tool_icon('tools') . '</span><span class="apf-tt"><b>' . h($X['btn']) . '</b><span>' . h(implode(' · ', $n)) . '</span></span><svg class="apf-d" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg></a>' . "\n";
}
/* with a language: nothing on the pages where the tools are not live */
function tools_css($lang = null) { if ($lang !== null && finder_box($lang, array()) === '') return ''; return '<link rel="stylesheet" href="' . url('assets/find.css') . '?v=' . TOOLS_VER . "\">\n"; }
function finder_js($lang = null) { if ($lang !== null && finder_box($lang, array()) === '') return ''; return '<script src="' . url('assets/find.js') . '?v=' . TOOLS_VER . "\" defer></script>\n"; }

function tool_alternates($slug = '') {
    $a = array();
    foreach (tool_langs() as $c => $l) if (tools_live($c)) $a[$l[2]] = 'tools/' . $c . '/' . ($slug !== '' ? $slug . '/' : '');
    if (isset($a['en'])) $a['x-default'] = $a['en'];
    return $a;
}
function tool_faq_ld($q, $lang) {
    $f = array();
    foreach ($q as $x) $f[] = array('@type' => 'Question', 'name' => $x[0], 'acceptedAnswer' => array('@type' => 'Answer', 'text' => $x[1]));
    return jsonld(array('@context' => 'https://schema.org', '@type' => 'FAQPage', 'inLanguage' => $lang, 'mainEntity' => $f));
}
