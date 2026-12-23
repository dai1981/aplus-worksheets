<?php
/* Aplus worksheets: router
   /worksheets/                               -> home (countries)
   /worksheets/us/                            -> country (subjects)
   /worksheets/us/math/                       -> subject (grades)
   /worksheets/us/math/grade-3/               -> grade (skills list)
   /worksheets/us/math/grade-3/area/          -> lesson + 100 questions
   /worksheets/us/math/grade-3/area/print/    -> printable worksheet
   /worksheets/us/math/topics/                -> topic list
   /worksheets/us/math/topics/fractions/      -> every skill on one topic (inc/topics.php)
   /worksheets/us/math/topics/fractions/grade-4/ -> one topic in one grade (English-language countries)
   /worksheets/us/math/grade-3/area/preview.png -> preview picture (also grade and topic pages)
   /worksheets/us/math/grade-3/area/pin.png     -> tall picture for Pinterest (also grade and topic pages)
   /worksheets/sitemap.xml                    -> sitemap index (sitemap-pages.xml + sitemap-{country}.xml)
   /worksheets/join/                          -> Quiz together: enter a room code
   /worksheets/ranking/                       -> Quiz together: class accuracy by country and state
   /worksheets/class/                         -> Quiz together: class results for teachers (noindex)
   /worksheets/me/                            -> my progress: scores saved with a transfer code (noindex)
   /worksheets/tools/en/                      -> study tools in one language (inc/tools.php)
   /worksheets/tools/en/timer/                -> one study tool
   /worksheets/tools/en/math-sprint/ranking/  -> ranking of one learning game (countries, your place)
   /worksheets/us/grade-calculator/           -> grade calculator of one country
   /worksheets/us/math/angles-3d/             -> angles in 3D (inc/angle3d.php; de/mathe/winkel-3d/)
*/
require __DIR__ . '/inc/core.php';

$p = isset($_GET['p']) ? (string)$_GET['p'] : '';
$p = trim($p, '/');

if (preg_match('#^sitemap(?:-([a-z][a-z-]{0,9}))?\.xml$#', $p, $SM)) {   // sitemap.xml (index), sitemap-us.xml, sitemap-pages.xml
    $SM = isset($SM[1]) ? $SM[1] : '';
    ob_start();
    register_shutdown_function('etag_finish');
    try { require __DIR__ . '/views/sitemap.php'; }
    catch (PDOException $e) { http_response_code(503); }
    exit;
}

// preview image of a skill, grade or topic: .../preview.png (wide) or .../pin.png (tall, Pinterest)
if (preg_match('#^([a-z0-9/-]{1,200})/(preview|pin)\.png$#', $p, $m)) {
    $pseg = explode('/', $m[1]);
    $ok = (count($pseg) === 4 || count($pseg) === 3);
    foreach ($pseg as $s) { if (!preg_match('/^[a-z0-9-]{1,80}$/', $s)) $ok = false; }
    if (!$ok || (count($pseg) === 3 && $pseg[2] === 'topics')) { http_response_code(404); exit; }
    require __DIR__ . '/inc/preview.php';
    try { preview_route($pseg, $m[2]); }
    catch (PDOException $e) { http_response_code(503); }
    exit;
}

// always end with a slash (one URL per page)
$uri = parse_url($_SERVER['REQUEST_URI'], PHP_URL_PATH);
if ($p !== '' && substr($uri, -1) !== '/') {
    header('Location: ' . url($p . '/'), true, 301);
    exit;
}

// Quiz together: type the 6-digit code from the host's screen
if ($p === 'join') {
    try { require __DIR__ . '/views/join.php'; }
    catch (PDOException $e) { http_response_code(503); }
    exit;
}
// Quiz together: rankings by country and state (drawn by eigo-duke.com /common/js/mq-rank.js)
if ($p === 'ranking') {
    try { require __DIR__ . '/views/ranking.php'; }
    catch (PDOException $e) { http_response_code(503); }
    exit;
}

// My progress: scores saved with a transfer code (api/me.php, assets/me.js)
if ($p === 'me') {
    try { require __DIR__ . '/views/me.php'; }
    catch (PDOException $e) { http_response_code(503); }
    exit;
}

// Quiz together: class results for teachers (drawn by eigo-duke.com /common/js/mq-class.js)
if ($p === 'class') {
    try { require __DIR__ . '/views/class.php'; }
    catch (PDOException $e) { http_response_code(503); }
    exit;
}

// ETag on every page: when the HTML has not changed since the last visit, answer 304 (no body).
// Crawlers then spend their visits on pages they have not read yet.
ob_start();
register_shutdown_function('etag_finish');

$seg = $p === '' ? array() : explode('/', $p);
foreach ($seg as $s) {
    if (!preg_match('/^[a-z0-9-]{1,80}$/', $s)) not_found();
}

// study tools (inc/tools.php)
if ($seg && $seg[0] === 'tools') {
    require_once __DIR__ . '/inc/tools.php';
    $TL = tool_langs();
    if (count($seg) === 1 && tools_live('en')) { header('Location: ' . url('tools/en/'), true, 302); exit; }
    if (count($seg) === 1 || !isset($TL[$seg[1]]) || !tools_live($seg[1]) || count($seg) > 4) not_found();
    if (count($seg) >= 3) { $TX = tool_text($seg[1]); if (!isset($TX['tools'][$seg[2]])) not_found(); }
    if (count($seg) === 4) {                               // ranking of one learning game: tools/en/math-sprint/ranking/
        require_once __DIR__ . '/inc/games.php';
        $GMS = gm_games();
        if ($seg[3] !== 'ranking' || !isset($GMS[$seg[2]])) not_found();
    }
    try { require __DIR__ . (count($seg) === 2 ? '/views/tools.php' : (count($seg) === 4 ? '/views/game_rank.php' : '/views/tool.php')); }
    catch (PDOException $e) { http_response_code(503); header('Retry-After: 120'); echo 'Temporarily unavailable. Please try again in a moment.'; }
    exit;
}
if (count($seg) === 2 && $seg[1] === 'grade-calculator') {
    require_once __DIR__ . '/inc/tools.php';
    $TOOL_CC = grade_tool_country($seg[0]);
    if (!$TOOL_CC) not_found();
    if ($TOOL_CC !== $seg[0]) { header('Location: ' . url($TOOL_CC . '/grade-calculator/'), true, 301); exit; }
    try { require __DIR__ . '/views/tool.php'; }
    catch (PDOException $e) { http_response_code(503); header('Retry-After: 120'); echo 'Temporarily unavailable. Please try again in a moment.'; }
    exit;
}

// angles in 3D (inc/angle3d.php)
if (count($seg) === 3) {
    require_once __DIR__ . '/inc/angle3d.php';
    $A3 = angle3d($seg[0]);
    if ($A3 && $seg[1] === $A3['subject'] && $seg[2] === $A3['slug']) {
        try { require __DIR__ . '/views/angle3d.php'; }
        catch (PDOException $e) { http_response_code(503); header('Retry-After: 120'); echo 'Temporarily unavailable. Please try again in a moment.'; }
        exit;
    }
}

try {
    switch (count($seg)) {
        case 0: require __DIR__ . '/views/home.php'; break;
        case 1: require __DIR__ . '/views/country.php'; break;
        case 2: require __DIR__ . '/views/subject.php'; break;
        case 3:
            if ($seg[2] === 'topics') { require __DIR__ . '/views/topics.php'; break; }
            require __DIR__ . '/views/grade.php'; break;
        case 4:
            if ($seg[2] === 'topics') { require __DIR__ . '/views/topic.php'; break; }
            require __DIR__ . '/views/unit.php'; break;
        case 5:
            if ($seg[2] === 'topics') { require __DIR__ . '/views/topic_grade.php'; break; }   // one topic in one grade
            if ($seg[4] !== 'print') not_found();
            require __DIR__ . '/views/print.php';
            break;
        default: not_found();
    }
} catch (PDOException $e) {
    http_response_code(503);
    header('Retry-After: 120');
    echo 'Temporarily unavailable. Please try again in a moment.';
}
