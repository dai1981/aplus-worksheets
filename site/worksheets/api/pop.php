<?php
/* =========================================================
   How often each game and tool page is opened (/worksheets/api/pop.php): the lists show the popular ones first
   ---------------------------------------------------------
   GET ?a=o&g=slug   one more opening today (a page counts once per visit: sessionStorage in tools.js)
   GET ?a=p          {slug: openings in the last 30 days} (cached by the browser for 10 minutes)
   Table (created here when missing; only INSERT and UPDATE, never DELETE): gm_pop (game, day, n)
   No name, no cookie, no IP is stored.
   ========================================================= */
require __DIR__ . '/../inc/core.php';
require_once __DIR__ . '/../inc/tools.php';
header('Content-Type: application/json; charset=utf-8');
header('X-Robots-Tag: noindex');
function pp_out($a, $code = 200) { http_response_code($code); echo json_encode($a, JSON_UNESCAPED_SLASHES); exit; }
function pp_tables() {
    $my = db()->getAttribute(PDO::ATTR_DRIVER_NAME) === 'mysql';
    db()->exec('CREATE TABLE IF NOT EXISTS gm_pop (game VARCHAR(40) NOT NULL, day DATE NOT NULL, n INT NOT NULL DEFAULT 0, PRIMARY KEY (game, day))' . ($my ? ' ENGINE=InnoDB DEFAULT CHARSET=utf8mb4' : ''));
}
function pp_run($f) {
    try { return $f(); }
    catch (PDOException $e) {
        if ($e->getCode() !== '42S02' && stripos($e->getMessage(), 'no such table') === false) throw $e;
        pp_tables(); return $f();
    }
}
$a = isset($_GET['a']) ? $_GET['a'] : '';
if ($a === 'o') {
    header('Cache-Control: no-store');
    $g = isset($_GET['g']) ? (string)$_GET['g'] : '';
    if (!preg_match('/^[a-z0-9-]{2,40}$/', $g)) pp_out(array('err' => 'game'), 400);
    $X = tool_text('en');                                 // only real tool pages are counted
    if (!isset($X['tools'][$g]) && !isset(tool_text('ja')['tools'][$g])) pp_out(array('err' => 'game'), 400);
    pp_run(function () use ($g) {
        $d = gmdate('Y-m-d');
        $st = db()->prepare('UPDATE gm_pop SET n = n + 1 WHERE game = ? AND day = ?'); $st->execute(array($g, $d));
        if (!$st->rowCount()) db()->prepare('INSERT INTO gm_pop (game, day, n) VALUES (?, ?, 1)')->execute(array($g, $d));
    });
    pp_out(array('ok' => 1));
}
if ($a === 'p') {
    header('Cache-Control: public, max-age=600');
    $o = pp_run(function () {
        $o = array();
        foreach (qa('SELECT game, SUM(n) AS n FROM gm_pop WHERE day >= ? GROUP BY game', array(gmdate('Y-m-d', time() - 30 * 86400))) as $r) $o[$r['game']] = (int)$r['n'];
        return $o;
    });
    pp_out((object)$o);
}
pp_out(array('err' => 'action'), 400);
