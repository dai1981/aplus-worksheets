<?php
/* Study tools: /worksheets/tools/{lang}/ and /worksheets/tools/{lang}/{slug}/, plus one grade calculator per country
   /worksheets/{country}/grade-calculator/.  Words: inc/tools/{lang}.json and grades.json, made by tools/study_tools/build.py.
   tools_section() and finder_box() put the tool buttons and the search bar on the country and home pages. */

// Where the tools and the search bar are live. '' = everywhere. Add codes with commas, then run tools/apu2_top/patch_tools.py.
define('TOOLS_LIVE_LANG', '');            // path codes of tool_langs()
define('TOOLS_LIVE_CC', '');              // countries with the grade calculator
define('TOOLS_VER', '20261219f');         // ?v= of find.css/js and tools.css/js: change it when they change
define('TOOLS_UPDATED', '2026-12-18');   // lastmod in the sitemap: change it when the tools change

/* path code => array(language of T(), html lang, hreflang) */
function tool_langs() {
    return array(
        'en' => array('en', 'en', 'en'), 'de' => array('de', 'de', 'de'), 'fr' => array('fr', 'fr', 'fr'), 'it' => array('it', 'it', 'it'),
        'es' => array('es', 'es', 'es'), 'pt' => array('pt-BR', 'pt-BR', 'pt'), 'nl' => array('nl', 'nl', 'nl'), 'pl' => array('pl', 'pl', 'pl'),
        'sv' => array('sv', 'sv', 'sv'), 'nb' => array('nb', 'nb', 'nb'), 'da' => array('da', 'da', 'da'), 'tr' => array('tr', 'tr', 'tr'),
        'id' => array('id', 'id', 'id'), 'vi' => array('vi', 'vi', 'vi'), 'th' => array('th', 'th', 'th'), 'ko' => array('ko', 'ko', 'ko'),
        'zh-cn' => array('zh-CN', 'zh-CN', 'zh-cn'), 'zh-tw' => array('zh-TW', 'zh-TW', 'zh-tw'), 'ja' => array('ja', 'ja', 'ja'),
    );
}
/* language of a country or page (en-GB, pt-BR, es-MX …) -> path code; null = no tools in this language */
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
    static $A = array('us-tx' => 'us', 'ca-bc' => 'ca-on', 'ca-ab' => 'ca-on');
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
        'fraction-calculator' => '<path d="M8 12h8M4 12h.01M20 12h.01"/><path d="M10 4.5l2-1.500V9M10.200 15.500c1.800-1.200 3.800 0 2.600 1.900L10 21h4"/>',
        'exam-countdown' => '<rect x="3" y="4.500" width="18" height="16.500" rx="2"/><path d="M3 9.500h18M8 2.500v4M16 2.500v4M8 15.500l2.700 2.700L16 13"/>',
        'seating-chart-maker' => '<path d="M6 3h12"/><rect x="3" y="7" width="5" height="5" rx="1"/><rect x="9.500" y="7" width="5" height="5" rx="1"/><rect x="16" y="7" width="5" height="5" rx="1"/><rect x="3" y="15" width="5" height="5" rx="1"/><rect x="9.500" y="15" width="5" height="5" rx="1"/><rect x="16" y="15" width="5" height="5" rx="1"/>',
        'bingo-card-generator' => '<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M9 3v18M15 3v18M3 9h18M3 15h18"/><path d="M5.200 5.200l1.600 1.600M11.200 11.200l1.600 1.600M17.200 17.200l1.600 1.600" stroke-width="2.600"/>',
        'weekly-study-planner' => '<rect x="3" y="4" width="18" height="17" rx="2"/><path d="M3 9h18M8 9v12M8 2.500V6M16 2.500V6"/><path d="M11 12.500h3M16 12.500h2M11 16.500h2M15.500 16.500H18" stroke-width="2.400"/>',
        'study-timer' => '<circle cx="12" cy="13" r="8.500"/><path d="M12 13V8M12 13l3.500 2M9 2h6M4 20.500l1.500-1.500M20 20.500L18.500 19"/>',
        'printable-paper' => '<path d="M5 2.500h14v19H5z"/><path d="M8 7h8M8 10.500h8M8 14h8M8 17.500h8"/>',
        'word-search-maker' => '<path d="M3 3.500h4M5 3.500V9M10 9l2-5.500L14 9M10.600 7.500h2.800M3.500 13v5.500M3.500 13H7M3.500 15.600h2.700"/><circle cx="14.500" cy="15" r="4.500"/><path d="M18 18.500l3 3" stroke-width="2.400"/>',
        'metronome' => '<path d="M8.500 3h7L19 21H5zM6.200 15.500h11.600"/><path d="M12 15.500L18.500 5"/><circle cx="16.300" cy="8.600" r="1.300"/>',
        'unit-converter' => '<path d="M2.500 4h19v6h-19zM6 4v2.500M9.500 4v3.500M13 4v2.500M16.500 4v3.500"/><path d="M4 16h15M16 13l3 3-3 3M20 20.500H7"/>',
        'average-calculator' => '<path d="M3 21h18M5.500 21v-6M10 21V8M14.500 21v-9M19 21V5"/><path d="M2.500 11.500h19" stroke-dasharray="2.400 2.600"/>',
        'noise-meter' => '<path d="M3.500 17a8.500 8.500 0 0 1 17 0"/><path d="M12 17l4-5.500M3.500 17h17M12 4.500v2M5 8l1.300 1.300M19 8l-1.300 1.300"/><path d="M8 20.500h8"/>',
        'qr-code-generator' => '<path d="M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3z"/><path d="M6.500 6.500h.01M17.500 6.500h.01M6.500 17.500h.01M14.500 14.500h.01M20.500 14.500h.01M17.500 17.500h.01M14.500 20.500h.01M20.500 20.500h.01" stroke-width="2.600"/>',
        'stroop-test' => '<path d="M4 6.500h7M7.500 6.500V15"/><circle cx="17" cy="7" r="3.500"/><rect x="13.500" y="14" width="7" height="6.500" rx="1.500"/><path d="M3 19.500h7"/>',
        'reaction-time-test' => '<path d="M13 2.500L5 13.500h6l-1 8 8-11h-6z"/>',
        'typing-test' => '<rect x="2.500" y="6" width="19" height="12" rx="2"/><path d="M6 9.500h.01M9.500 9.500h.01M13 9.500h.01M16.500 9.500h.01M6 12.500h.01M9.500 12.500h.01M13 12.500h.01M16.500 12.500h.01" stroke-width="2.200"/><path d="M7.500 15.500h9"/>',
        'clock-practice' => '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.500 2"/><path d="M12 3.500v1M20.500 12h-1M12 20.500v-1M3.500 12h1"/>',
        'flash-mental-math' => '<rect x="3" y="4" width="18" height="13" rx="2"/><path d="M9 20.500h6M12 17v3.500"/><path d="M9.500 10.500h5M12 8v5" stroke-width="2.200"/>',
        'world-map-quiz' => '<circle cx="12" cy="12" r="9.500"/><path d="M2.500 12h19M12 2.500c2.800 2.700 4 6 4 9.500s-1.200 6.800-4 9.500c-2.800-2.700-4-6-4-9.500s1.200-6.800 4-9.500z"/>',
        'periodic-table' => '<rect x="2.500" y="3.500" width="5" height="5" rx="1"/><rect x="16.500" y="3.500" width="5" height="5" rx="1"/><rect x="2.500" y="10" width="5" height="5" rx="1"/><rect x="9.500" y="10" width="5" height="5" rx="1"/><rect x="16.500" y="10" width="5" height="5" rx="1"/><path d="M5 19.500h14"/>',
        'sudoku' => '<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M9 3v18M15 3v18M3 9h18M3 15h18"/>',
        '24-game' => '<rect x="3" y="4" width="11" height="15" rx="2"/><path d="M10 4.500 17.500 3 20.500 18l-6.500 1.300"/><path d="M6 9h1.600a1.200 1.200 0 0 1 0 2.400H6.500a.900.900 0 0 0-.900.900V14H8.500"/>',
        '2048-game' => '<rect x="3" y="3" width="8" height="8" rx="1.500"/><rect x="13" y="3" width="8" height="8" rx="1.500"/><rect x="3" y="13" width="8" height="8" rx="1.500"/><rect x="13" y="13" width="8" height="8" rx="1.500"/><path d="M16 7h2"/>',
        'graphing-calculator' => '<path d="M3 3v18h18"/><path d="M5.500 17c3-9 5-11 7-6s4 3 7-7"/>',
        'scientific-calculator' => '<rect x="4.500" y="2.500" width="15" height="19" rx="2"/><rect x="7" y="5" width="10" height="4" rx="1"/><path d="M8 12.500h.01M12 12.500h.01M16 12.500h.01M8 16h.01M12 16h.01M16 16h.01M8 19h.01M12 19h8.01" stroke-width="2.200"/>',
        'math-sprint' => '<circle cx="12" cy="13" r="8"/><path d="M12 9v4l2.500 2.500M10 2.500h4M19 6l1.500-1.500"/>',
        'memory-game' => '<rect x="3" y="5" width="8" height="12" rx="1.500" transform="rotate(-8 7 11)"/><rect x="13" y="6" width="8" height="12" rx="1.500" transform="rotate(8 17 12)"/><path d="M16.500 10.500l1 1.500-1 1.500-1-1.500z"/>',
        'tower-of-hanoi' => '<path d="M2.500 20.500h19M6 20V8M12 20V8M18 20V8"/><rect x="2.500" y="16" width="7" height="2.500" rx="1"/><rect x="3.500" y="12.500" width="5" height="2.500" rx="1"/><rect x="15" y="16" width="6" height="2.500" rx="1"/>',
        'sliding-puzzle' => '<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M9 3v18M15 3v12M3 9h18M3 15h12"/>',
        'number-guess' => '<circle cx="12" cy="12" r="9.500"/><path d="M9.500 9.500a2.500 2.500 0 1 1 3.500 2.300c-.700.300-1 .800-1 1.500v.700M12 17h.01"/>',
        'games' => '<rect x="2.500" y="7" width="19" height="11" rx="5.500"/><path d="M7.500 10.500v4M5.500 12.500h4"/><path d="M15.500 11.500h.01M18 13.500h.01" stroke-width="2.600"/>',
        'fraction-compare' => '<circle cx="7.500" cy="12" r="5"/><path d="M7.500 7v5h5"/><circle cx="17.500" cy="12" r="4"/><path d="M17.500 8v8"/>',
        'number-line-game' => '<path d="M2 14h20M4 11v6M12 11v6M20 11v6"/><path d="M9 4l3 4 3-4"/>',
        'coordinate-game' => '<path d="M4 3v17h17"/><path d="M4 9h17M4 14.500h17M9.500 3v17M15 3v17" stroke-width="1" opacity=".55"/><circle cx="15" cy="9" r="2.200" fill="currentColor"/>',
        'angle-estimate' => '<path d="M4 19h16M4 19L15 5"/><path d="M10 19a6 6 0 0 0-2.400-4.800"/>',
        'pattern-memory' => '<rect x="3" y="3" width="8" height="8" rx="2"/><rect x="13" y="3" width="8" height="8" rx="2" fill="currentColor"/><rect x="3" y="13" width="8" height="8" rx="2"/><rect x="13" y="13" width="8" height="8" rx="2"/>',
        'code-breaker' => '<circle cx="5" cy="8" r="2.500"/><circle cx="12" cy="8" r="2.500" fill="currentColor"/><circle cx="19" cy="8" r="2.500"/><path d="M3 15h18"/><circle cx="8" cy="19" r="1.200" fill="currentColor"/><circle cx="12" cy="19" r="1.200"/>',
        'nonogram' => '<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 9h18M3 15h18M9 3v18M15 3v18"/><rect x="3" y="3" width="6" height="6" fill="currentColor"/><rect x="9" y="9" width="6" height="6" fill="currentColor"/><rect x="15" y="15" width="6" height="6" fill="currentColor"/>',
        'minesweeper' => '<circle cx="12" cy="13" r="6"/><path d="M12 3v3M12 20v1M3 13h3M18 13h3M5.600 6.600l2 2M16.400 17.400l1.500 1.500M18.400 6.600l-2 2M7.600 17.400l-1.500 1.500"/><circle cx="10" cy="11" r="1.200" fill="currentColor"/>',
        'lights-out' => '<path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 0 0-3.500 10.900c.600.500 1 1.200 1 2.100h5c0-.900.400-1.600 1-2.100A6 6 0 0 0 12 3z"/>',
        'make-ten' => '<rect x="2.500" y="6" width="8" height="12" rx="2"/><rect x="13.500" y="6" width="8" height="12" rx="2"/><path d="M6.500 9.500v5M15.500 12h4"/>',
        'time-sense' => '<circle cx="12" cy="13" r="8"/><path d="M12 9v4M9.500 2.500h5"/><path d="M12 13l2.500 2.500"/>',
        'equation-sprint' => '<path d="M4 8l5 8M9 8l-5 8M12.500 10h7M12.500 14h7"/>',
        'whiteboard' => '<rect x="2.500" y="3.500" width="19" height="13" rx="1.500"/><path d="M8 21l2.500-4.500M16 21l-2.500-4.500"/><path d="M6.500 12.500c2-3 3.500-4 5-2.500s3 .5 5-2.500"/>',
        'money' => '<circle cx="12" cy="12" r="9.5"/><path d="M8.5 6.5L12 11l3.5-4.5M12 11v6.5M9 12.5h6M9 15h6"/>',
        'compound-interest' => '<path d="M3.5 20.5h17"/><path d="M6 17v-2.5M10 17v-4.5M14 17v-7M18 17V6.5"/><path d="M5 10l5-4 3.5 2.5L19 3.5M15.5 3.5H19V7"/>',
        'savings-plan' => '<ellipse cx="12" cy="6" rx="7" ry="2.5"/><path d="M5 6v4c0 1.4 3.1 2.5 7 2.5s7-1.1 7-2.5V6M5 10v4c0 1.4 3.1 2.5 7 2.5s7-1.1 7-2.5v-4M5 14v4c0 1.4 3.1 2.5 7 2.5s7-1.1 7-2.5v-4"/>',
        'loan-calculator' => '<path d="M3 11l9-7 9 7"/><path d="M5.5 9.5V20h13V9.5"/><path d="M10 20v-5h4v5"/>',
        'revolving-payment' => '<rect x="2.5" y="5" width="19" height="13" rx="2"/><path d="M2.5 9.5h19M6 14.5h4"/><path d="M14.5 15a2.5 2.5 0 1 0 1-2"/><path d="M15.5 11v2h2"/>',
        'inflation-calculator' => '<path d="M3 4h2l2.2 10.5h10.3L20 7H6.3"/><circle cx="9" cy="19" r="1.5"/><circle cx="17" cy="19" r="1.5"/>',
        'take-home-pay' => '<rect x="3" y="6.5" width="18" height="14" rx="2.5"/><path d="M3 10.5h18M16 15.5h2"/><path d="M6 6.5l9-3 1.5 3"/>',
        'furusato-nozei' => '<rect x="3.5" y="9" width="17" height="11.5" rx="1.5"/><path d="M2.5 6h19v3h-19z"/><path d="M12 6v14.5"/><path d="M12 6c-2-3.5-6-3.5-5.5-1S12 6 12 6zM12 6c2-3.5 6-3.5 5.5-1S12 6 12 6z"/>',
        'nisa-ideco' => '<path d="M12 2.5l8 3v6c0 5-3.5 8.5-8 10-4.5-1.5-8-5-8-10v-6z"/><path d="M9 8l3 4 3-4M12 12v5M9.5 13h5M9.5 15.5h5"/>',
        'consumption-tax' => '<path d="M6 2.5h12v19l-3-2-3 2-3-2-3 2z"/><path d="M9 14l6-6"/><circle cx="9.5" cy="8.5" r="1"/><circle cx="14.5" cy="13.5" r="1"/>',
        'credit-card-payoff' => '<rect x="2.5" y="5" width="19" height="13" rx="2"/><path d="M2.5 9.5h19M6 14.5h4"/><path d="M14.5 15a2.5 2.5 0 1 0 1-2"/><path d="M15.5 11v2h2"/>',
        'paycheck-calculator' => '<rect x="3" y="6.5" width="18" height="14" rx="2.5"/><path d="M3 10.5h18M16 15.5h2"/><path d="M6 6.5l9-3 1.5 3"/>',
        'retirement-savings' => '<path d="M12 2.5l8 3v6c0 5-3.5 8.5-8 10-4.5-1.5-8-5-8-10v-6z"/><path d="M14.5 8.5c-.5-.8-1.4-1.2-2.5-1.2-1.4 0-2.5.8-2.5 1.9 0 2.6 5 1.4 5 4 0 1.1-1.1 1.9-2.5 1.9-1.1 0-2.1-.5-2.6-1.3M12 6v1.3M12 15.1v1.4"/>',
        'sales-tax' => '<path d="M6 2.5h12v19l-3-2-3 2-3-2-3 2z"/><path d="M9 14l6-6"/><circle cx="9.5" cy="8.5" r="1"/><circle cx="14.5" cy="13.5" r="1"/>',
        'tip-calculator' => '<path d="M4 3.5h16v17H4z"/><path d="M8 8h8M8 12h3"/><path d="M15.5 11c-.4-.6-1-.9-1.7-.9-1 0-1.8.6-1.8 1.4 0 1.9 3.6 1 3.6 2.9 0 .8-.8 1.4-1.8 1.4-.8 0-1.5-.4-1.9-1M13.8 9.2v.9M13.8 15.8v.9"/>',
        'money-usd' => '<circle cx="12" cy="12" r="9.5"/><path d="M15 8.6c-.6-.9-1.7-1.4-3-1.4-1.7 0-3 .9-3 2.2 0 3.1 6 1.7 6 4.8 0 1.3-1.3 2.3-3 2.3-1.3 0-2.5-.6-3.1-1.6M12 5.5v1.7M12 16.5v2"/>',
        'uk-take-home-pay' => '<rect x="3" y="6.5" width="18" height="14" rx="2.5"/><path d="M3 10.5h18M16 15.5h2"/><path d="M6 6.5l9-3 1.5 3"/>',
        'isa-pension-calculator' => '<path d="M12 2.5l8 3v6c0 5-3.5 8.5-8 10-4.5-1.5-8-5-8-10v-6z"/><path d="M14.5 8.5c-.4-.8-1.2-1.3-2.2-1.3-1.4 0-2.3 1-2.3 2.3v4.5c0 .8-.4 1.5-1 2h6M9 12h4"/>',
        'student-loan-repayment' => '<path d="M2.5 9L12 4.5 21.5 9 12 13.5z"/><path d="M6.5 11v4.5c1.5 1.5 3.5 2.2 5.5 2.2s4-.7 5.5-2.2V11M21.5 9v5"/>',
        'stamp-duty-calculator' => '<path d="M3 11l9-7 9 7"/><path d="M5.5 9.5V20h13V9.5"/><path d="M10 20v-5h4v5"/>',
        'vat-calculator' => '<path d="M6 2.5h12v19l-3-2-3 2-3-2-3 2z"/><path d="M9 14l6-6"/><circle cx="9.5" cy="8.5" r="1"/><circle cx="14.5" cy="13.5" r="1"/>',
        'money-gbp' => '<circle cx="12" cy="12" r="9.5"/><path d="M14.8 8.2c-.4-.9-1.3-1.5-2.4-1.5-1.5 0-2.6 1.1-2.6 2.6v4.8c0 .9-.4 1.7-1.1 2.2h6.8M8.3 12.2h4.6"/>',
        'au-take-home-pay' => '<rect x="3" y="6.5" width="18" height="14" rx="2.5"/><path d="M3 10.5h18M16 15.5h2"/><path d="M6 6.5l9-3 1.5 3"/>',
        'ca-take-home-pay' => '<rect x="3" y="6.5" width="18" height="14" rx="2.5"/><path d="M3 10.5h18M16 15.5h2"/><path d="M6 6.5l9-3 1.5 3"/>',
        'super-calculator' => '<path d="M3.5 20.5h17"/><path d="M6 17v-2.5M10 17v-4.5M14 17v-7M18 17V6.5"/><path d="M5 10l5-4 3.5 2.5L19 3.5M15.5 3.5H19V7"/>',
        'tfsa-rrsp-calculator' => '<path d="M12 2.5l8 3v6c0 5-3.5 8.5-8 10-4.5-1.5-8-5-8-10v-6z"/><path d="M14.5 8.5c-.5-.8-1.4-1.2-2.5-1.2-1.4 0-2.5.8-2.5 1.9 0 2.6 5 1.4 5 4 0 1.1-1.1 1.9-2.5 1.9-1.1 0-2.1-.5-2.6-1.3M12 6v1.3M12 15.1v1.4"/>',
        'help-repayment' => '<path d="M2.5 9L12 4.5 21.5 9 12 13.5z"/><path d="M6.5 11v4.5c1.5 1.5 3.5 2.2 5.5 2.2s4-.7 5.5-2.2V11M21.5 9v5"/>',
        'gst-calculator' => '<path d="M6 2.5h12v19l-3-2-3 2-3-2-3 2z"/><path d="M9 14l6-6"/><circle cx="9.5" cy="8.5" r="1"/><circle cx="14.5" cy="13.5" r="1"/>',
        'gst-hst-calculator' => '<path d="M6 2.5h12v19l-3-2-3 2-3-2-3 2z"/><path d="M9 14l6-6"/><circle cx="9.5" cy="8.5" r="1"/><circle cx="14.5" cy="13.5" r="1"/>',
        'brutto-netto-rechner' => '<rect x="3" y="6.5" width="18" height="14" rx="2.5"/><path d="M3 10.5h18M16 15.5h2"/><path d="M6 6.5l9-3 1.5 3"/>',
        'mehrwertsteuer-rechner' => '<path d="M6 2.5h12v19l-3-2-3 2-3-2-3 2z"/><path d="M9 14l6-6"/><circle cx="9.5" cy="8.5" r="1"/><circle cx="14.5" cy="13.5" r="1"/>',
        'etf-sparplan-rechner' => '<path d="M3.5 20.5h17"/><path d="M6 17v-2.5M10 17v-4.5M14 17v-7M18 17V6.5"/><path d="M5 10l5-4 3.5 2.5L19 3.5M15.5 3.5H19V7"/>',
        'money-eur' => '<circle cx="12" cy="12" r="9.5"/><path d="M15.5 8a4.5 4.5 0 1 0 0 8M7 10.5h6M7 13.5h6"/>',
        'salaire-brut-net' => '<rect x="3" y="6.5" width="18" height="14" rx="2.5"/><path d="M3 10.5h18M16 15.5h2"/><path d="M6 6.5l9-3 1.5 3"/>',
        'calcul-tva' => '<path d="M6 2.5h12v19l-3-2-3 2-3-2-3 2z"/><path d="M9 14l6-6"/><circle cx="9.5" cy="8.5" r="1"/><circle cx="14.5" cy="13.5" r="1"/>',
        'impot-sur-le-revenu' => '<path d="M7 2.5h8l4 4v15H7z"/><path d="M15 2.5v4h4M10 11h6M10 14.5h6M10 18h3"/>',
        'stipendio-netto' => '<rect x="3" y="6.5" width="18" height="14" rx="2.5"/><path d="M3 10.5h18M16 15.5h2"/><path d="M6 6.5l9-3 1.5 3"/>',
        'calcolo-iva' => '<path d="M6 2.5h12v19l-3-2-3 2-3-2-3 2z"/><path d="M9 14l6-6"/><circle cx="9.5" cy="8.5" r="1"/><circle cx="14.5" cy="13.5" r="1"/>',
        'sueldo-neto' => '<rect x="3" y="6.5" width="18" height="14" rx="2.5"/><path d="M3 10.5h18M16 15.5h2"/><path d="M6 6.5l9-3 1.5 3"/>',
        'calculadora-iva' => '<path d="M6 2.5h12v19l-3-2-3 2-3-2-3 2z"/><path d="M9 14l6-6"/><circle cx="9.5" cy="8.5" r="1"/><circle cx="14.5" cy="13.5" r="1"/>',
        'salario-liquido' => '<rect x="3" y="6.5" width="18" height="14" rx="2.5"/><path d="M3 10.5h18M16 15.5h2"/><path d="M6 6.5l9-3 1.5 3"/>',
        'money-brl' => '<circle cx="12" cy="12" r="9.5"/><path d="M6.5 16.5v-9h2.5a2.2 2.2 0 0 1 0 4.4H6.5M9 11.9l2 4.6M17 8.6c-.4-.6-1-1-1.8-1-1 0-1.8.6-1.8 1.4 0 2 3.8 1.1 3.8 3.2 0 .8-.8 1.5-1.9 1.5-.8 0-1.5-.4-1.9-1M15.2 6.2v1.4M15.2 13.7v1.6"/>',
        'sueldo-neto-mx' => '<rect x="3" y="6.5" width="18" height="14" rx="2.5"/><path d="M3 10.5h18M16 15.5h2"/><path d="M6 6.5l9-3 1.5 3"/>',
        'netto-salaris' => '<rect x="3" y="6.5" width="18" height="14" rx="2.5"/><path d="M3 10.5h18M16 15.5h2"/><path d="M6 6.5l9-3 1.5 3"/>',
        'wynagrodzenie-netto' => '<rect x="3" y="6.5" width="18" height="14" rx="2.5"/><path d="M3 10.5h18M16 15.5h2"/><path d="M6 6.5l9-3 1.5 3"/>',
        'net-maas-hesaplama' => '<rect x="3" y="6.5" width="18" height="14" rx="2.5"/><path d="M3 10.5h18M16 15.5h2"/><path d="M6 6.5l9-3 1.5 3"/>',
        'calculadora-iva-mexico' => '<path d="M6 2.5h12v19l-3-2-3 2-3-2-3 2z"/><path d="M9 14l6-6"/><circle cx="9.5" cy="8.5" r="1"/><circle cx="14.5" cy="13.5" r="1"/>',
        'btw-calculator' => '<path d="M6 2.5h12v19l-3-2-3 2-3-2-3 2z"/><path d="M9 14l6-6"/><circle cx="9.5" cy="8.5" r="1"/><circle cx="14.5" cy="13.5" r="1"/>',
        'kalkulator-vat' => '<path d="M6 2.5h12v19l-3-2-3 2-3-2-3 2z"/><path d="M9 14l6-6"/><circle cx="9.5" cy="8.5" r="1"/><circle cx="14.5" cy="13.5" r="1"/>',
        'kdv-hesaplama' => '<path d="M6 2.5h12v19l-3-2-3 2-3-2-3 2z"/><path d="M9 14l6-6"/><circle cx="9.5" cy="8.5" r="1"/><circle cx="14.5" cy="13.5" r="1"/>',
        'salary-calculator-kr' => '<rect x="3" y="6.5" width="18" height="14" rx="2.5"/><path d="M3 10.5h18M16 15.5h2"/><path d="M6 6.5l9-3 1.5 3"/>',
        'salary-calculator-tw' => '<rect x="3" y="6.5" width="18" height="14" rx="2.5"/><path d="M3 10.5h18M16 15.5h2"/><path d="M6 6.5l9-3 1.5 3"/>',
        'salary-calculator-cn' => '<rect x="3" y="6.5" width="18" height="14" rx="2.5"/><path d="M3 10.5h18M16 15.5h2"/><path d="M6 6.5l9-3 1.5 3"/>',
        'kalkulator-gaji-bersih' => '<rect x="3" y="6.5" width="18" height="14" rx="2.5"/><path d="M3 10.5h18M16 15.5h2"/><path d="M6 6.5l9-3 1.5 3"/>',
        'tinh-luong-net' => '<rect x="3" y="6.5" width="18" height="14" rx="2.5"/><path d="M3 10.5h18M16 15.5h2"/><path d="M6 6.5l9-3 1.5 3"/>',
        'salary-calculator-th' => '<rect x="3" y="6.5" width="18" height="14" rx="2.5"/><path d="M3 10.5h18M16 15.5h2"/><path d="M6 6.5l9-3 1.5 3"/>',
        'vat-calculator-kr' => '<path d="M6 2.5h12v19l-3-2-3 2-3-2-3 2z"/><path d="M9 14l6-6"/><circle cx="9.5" cy="8.5" r="1"/><circle cx="14.5" cy="13.5" r="1"/>',
        'vat-calculator-tw' => '<path d="M6 2.5h12v19l-3-2-3 2-3-2-3 2z"/><path d="M9 14l6-6"/><circle cx="9.5" cy="8.5" r="1"/><circle cx="14.5" cy="13.5" r="1"/>',
        'vat-calculator-cn' => '<path d="M6 2.5h12v19l-3-2-3 2-3-2-3 2z"/><path d="M9 14l6-6"/><circle cx="9.5" cy="8.5" r="1"/><circle cx="14.5" cy="13.5" r="1"/>',
        'kalkulator-ppn' => '<path d="M6 2.5h12v19l-3-2-3 2-3-2-3 2z"/><path d="M9 14l6-6"/><circle cx="9.5" cy="8.5" r="1"/><circle cx="14.5" cy="13.5" r="1"/>',
        'tinh-thue-gtgt' => '<path d="M6 2.5h12v19l-3-2-3 2-3-2-3 2z"/><path d="M9 14l6-6"/><circle cx="9.5" cy="8.5" r="1"/><circle cx="14.5" cy="13.5" r="1"/>',
        'vat-calculator-th' => '<path d="M6 2.5h12v19l-3-2-3 2-3-2-3 2z"/><path d="M9 14l6-6"/><circle cx="9.5" cy="8.5" r="1"/><circle cx="14.5" cy="13.5" r="1"/>',
        'money-coin' => '<ellipse cx="12" cy="7" rx="7.5" ry="3"/><path d="M4.5 7v5c0 1.7 3.4 3 7.5 3s7.5-1.3 7.5-3V7M4.5 12v5c0 1.7 3.4 3 7.5 3s7.5-1.3 7.5-3v-5"/>',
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
    $GM = array_flip(array_merge(isset($X['games']) ? $X['games'] : array(), isset($X['money']) ? $X['money'] : array()));
    foreach ($X['tools'] as $s => $t) if ($s !== $skip && !isset($GM[$s])) $o[] = array(url('tools/' . $code . '/' . $s . '/'), $s, $t['n'], '');
    return $o;
}
/* learning games (inc/tools/{lang}.json games): shown above the study tools */
function game_cards_of($code) {
    $X = tool_text($code); $o = array();
    foreach (isset($X['games']) ? $X['games'] : array() as $s) $o[] = array(url('tools/' . $code . '/' . $s . '/'), $s, $X['tools'][$s]['n'], '');
    return $o;
}
/* money simulators (inc/tools/{lang}.json mgroups: the tools of some countries, each with its currency). The first group's currency is the default; links to the others carry ?c=gbp */
function money_group($code, $ccs = array(), $cur = '', $slug = '') {
    $X = tool_text($code); $gs = isset($X['mgroups']) ? $X['mgroups'] : array();
    foreach ($gs as $g) if (array_intersect($ccs, $g['cc'])) return $g;
    if ($cur !== '') foreach ($gs as $g) if ($g['cur'] === $cur && ($slug === '' || in_array($slug, $g['tools'], true))) return $g;
    if ($slug !== '') foreach ($gs as $g) if (in_array($slug, $g['tools'], true)) return $g;
    return $ccs ? null : ($gs ? $gs[0] : null);
}
function money_cards_of($code, $g) {
    $X = tool_text($code); $o = array(); if (!$g) return $o;
    $q = $g['cur'] !== $X['mgroups'][0]['cur'] ? '?c=' . $g['cur'] : '';
    foreach ($g['tools'] as $s) $o[] = array(url('tools/' . $code . '/' . $s . '/') . $q, $s, $X['tools'][$s]['n'], '');
    return $o;
}
function money_section($lang, $ccs = array()) {          // only on the pages of the countries the simulators are made for
    $code = tool_lang_of($lang);
    if (!tools_live($code) || !$ccs) return '';
    $X = tool_text($code); $g = money_group($code, $ccs); if (!$g) return '';
    return '<section class="apt-s" id="money" data-more="' . h($X['more_m']) . '" data-less="' . h($X['less']) . '"><h2><a href="' . url('tools/' . $code . '/#money') . '">' . h($X['mbtn']) . '</a></h2>' . tool_cards_html(money_cards_of($code, $g)) . "</section>\n";
}
function games_section($lang) {
    $code = tool_lang_of($lang);
    if (!tools_live($code)) return '';
    $X = tool_text($code); if (empty($X['games'])) return '';
    return '<section class="apt-s" id="games" data-more="' . h($X['more_g']) . '" data-less="' . h($X['less']) . '"><h2><a href="' . url('tools/' . $code . '/#games') . '">' . h($X['gbtn']) . '</a></h2>' . tool_cards_html(game_cards_of($code)) . "</section>\n";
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
    return '<section class="apt-s" id="tools" data-more="' . h($X['more_t']) . '" data-less="' . h($X['less']) . '"><h2><a href="' . url('tools/' . $code . '/') . '">' . h($X['btn']) . '</a></h2>' . tool_cards_html($cards, $n > 1) . "</section>\n";
}
/* search bar (a click opens the list of everything on the page, typing narrows it): subjects, grades, skills (api/find.php, loaded when the box is used) and tools */
function finder_box($lang, $ccs) {
    $code = tool_lang_of($lang);
    if (!tools_live($code) && TOOLS_LIVE_LANG !== '') return '';
    $X = $code ? tool_text($code) : array('ph' => '単元・学年・教科をさがす', 'none' => '見つかりませんでした。短いことばで試してください。', 'all' => '一覧', 'close' => '閉じる');
    $o = '<div class="apf" data-cc="' . h(implode(',', $ccs)) . '" data-none="' . h($X['none']) . '"><div class="apf-r"><label><svg viewBox="0 0 24 24" width="26" height="26" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2.6"/><path d="M15.5 15.5L21 21" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"/></svg>'
       . '<input type="search" placeholder="' . h($X['ph']) . '" aria-label="' . h($X['ph']) . '" autocomplete="off" autocapitalize="none" spellcheck="false" role="combobox" aria-expanded="false" aria-controls="apf-l" enterkeyhint="search"></label>'
       . '<button type="button" class="apf-x" aria-label="×" hidden><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 7l10 10M17 7L7 17"/></svg></button><button type="button" class="apf-a" aria-controls="apf-l" data-close="' . h($X['close']) . '">' . h($X['all']) . '</button></div><div class="apf-p" hidden><div id="apf-l" class="apf-l" role="listbox"></div><button type="button" class="apf-c"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 7l10 10M17 7L7 17"/></svg>' . h($X['close']) . '</button></div></div>' . "\n";
    return $o;
}
/* with a language: nothing on the pages where the tools are not live */
function tools_css($lang = null) { if ($lang !== null && finder_box($lang, array()) === '') return ''; return '<link rel="stylesheet" href="' . url('assets/find.css') . '?v=' . TOOLS_VER . "\">\n"; }
function finder_js($lang = null) { if ($lang !== null && finder_box($lang, array()) === '') return ''; return '<script src="' . url('assets/find.js') . '?v=' . TOOLS_VER . "\" defer></script>\n"; }

function tool_alternates($slug = '') {
    $a = array();
    foreach (tool_langs() as $c => $l) if (tools_live($c) && ($slug === '' || isset(tool_text($c)['tools'][$slug]))) $a[$l[2]] = 'tools/' . $c . '/' . ($slug !== '' ? $slug . '/' : '');
    if (isset($a['en'])) $a['x-default'] = $a['en'];
    return $a;
}
function tool_faq_ld($q, $lang) {
    $f = array();
    foreach ($q as $x) $f[] = array('@type' => 'Question', 'name' => $x[0], 'acceptedAnswer' => array('@type' => 'Answer', 'text' => $x[1]));
    return jsonld(array('@context' => 'https://schema.org', '@type' => 'FAQPage', 'inLanguage' => $lang, 'mainEntity' => $f));
}
