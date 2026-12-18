<?php
/* =========================================================
   Aplus learning games: anonymous ranking (/worksheets/api/game.php)
   ---------------------------------------------------------
   No name, no email, no cookie. A device keeps a random key (localStorage gm:k); the server keeps only its SHA-256.
   Each device has one best score per game and mode; the ranks are counted from the bests of every device.

   POST JSON {a:"s", g:game, m:mode, s:score, cc:country, rg:area of the country (optional), k:device key}
     -> {b: best of this device, w:[rank, players, average best, best], c:[…] (country), r:[…] (area)}   rank of this score
     nop:1 = the country or the area was changed on the ranking page (the best is sent again; it is not counted as a play)
   GET ?a=b&g=&m=&s=&cc=&rg=  -> same answer without saving (for a best that is already saved)

   Tables (created here when missing; only INSERT and UPDATE, never DELETE):
     gm_best (dk, game, mode, cc, best, plays, updated)       one row per device, game and mode
     gm_hist (game, mode, cc, b, n)                            number of devices whose best is b ('' = world)
     gm_rbest (dk, game, mode, cc, rg, b, updated)            the area a device is counted in (rg '' = none) and its bucket
     gm_rhist (game, mode, cc, rg, b, n)                       number of devices of one area whose best is b
   ========================================================= */
require __DIR__ . '/../inc/core.php';

header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
header('X-Robots-Tag: noindex');
function gm_out($a, $code = 200) { http_response_code($code); echo json_encode($a, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES); exit; }

/* game => [direction (1: higher is better, -1: lower is better), highest score, mode pattern]: inc/games.php (the ranking page reads the same list) */
require __DIR__ . '/../inc/games.php';
$GM = gm_games();
/* least possible score (a lower score cannot be true) */
$MIN = array('nonogram' => 1, 'minesweeper' => 1, 'lights-out' => 1, 'memory-game' => 6, 'tower-of-hanoi' => 7, 'sliding-puzzle' => 1, 'code-breaker' => 1, 'number-guess' => 1);

$in = $_SERVER['REQUEST_METHOD'] === 'POST' ? json_decode((string)file_get_contents('php://input', false, null, 0, 4000), true) : $_GET;
if (!is_array($in) || !isset($in['a'], $in['g'], $in['m'], $in['s'])) gm_out(array('err' => 'request'), 400);
$g = (string)$in['g']; $m = (string)$in['m'];
if (!isset($GM[$g]) || !preg_match($GM[$g][2], $m)) gm_out(array('err' => 'game'), 400);
list($dir, $max) = $GM[$g];
$s = $in['s'];
if (!is_numeric($s) || (int)$s != $s) gm_out(array('err' => 'score'), 400);
$s = (int)$s;
$lo = isset($MIN[$g]) ? $MIN[$g] : 0;
if ($g === 'tower-of-hanoi') $lo = (1 << (int)$m) - 1;
if ($g === 'memory-game') $lo = (int)explode('.', $m)[1] / 2;
if ($s < $lo || $s > $max) gm_out(array('err' => 'score'), 400);
$cc = isset($in['cc']) ? strtolower((string)$in['cc']) : '';
if (!preg_match('/^[a-z]{2}$/', $cc)) $cc = '';
$rg = isset($in['rg']) ? strtoupper((string)$in['rg']) : '';   // area codes of mq-geo.js (prefecture, state, région …)
if ($cc === '' || !preg_match('/^[A-Z0-9]{1,3}$/', $rg)) $rg = '';
$nop = !empty($in['nop']);
$dk = '';
if ($in['a'] === 's') {
    $k = isset($in['k']) ? (string)$in['k'] : '';
    if (!preg_match('/^[A-Za-z0-9_-]{16,64}$/', $k)) gm_out(array('err' => 'key'), 400);
    $dk = hash('sha256', $k, true);
}
$b = $g === '2048-game' ? (int)floor($s / 4) : $s;        // the bucket the score is counted in

function gm_tables() {
    $my = db()->getAttribute(PDO::ATTR_DRIVER_NAME) === 'mysql';
    $e = $my ? ' ENGINE=InnoDB DEFAULT CHARSET=utf8mb4' : '';
    db()->exec('CREATE TABLE IF NOT EXISTS gm_best (dk ' . ($my ? 'BINARY(32)' : 'BLOB') . ' NOT NULL, game VARCHAR(32) NOT NULL, mode VARCHAR(24) NOT NULL,'
        . ' cc CHAR(2) NOT NULL DEFAULT \'\', best INT NOT NULL, plays INT NOT NULL DEFAULT 1, updated DATETIME NOT NULL, PRIMARY KEY (dk, game, mode))' . $e);
    db()->exec('CREATE TABLE IF NOT EXISTS gm_hist (game VARCHAR(32) NOT NULL, mode VARCHAR(24) NOT NULL, cc CHAR(2) NOT NULL, b INT NOT NULL,'
        . ' n INT NOT NULL DEFAULT 0, PRIMARY KEY (game, mode, cc, b))' . $e);
    db()->exec('CREATE TABLE IF NOT EXISTS gm_rbest (dk ' . ($my ? 'BINARY(32)' : 'BLOB') . ' NOT NULL, game VARCHAR(32) NOT NULL, mode VARCHAR(24) NOT NULL,'
        . ' cc CHAR(2) NOT NULL DEFAULT \'\', rg VARCHAR(3) NOT NULL DEFAULT \'\', b INT NOT NULL, updated DATETIME NOT NULL, PRIMARY KEY (dk, game, mode))' . $e);
    db()->exec('CREATE TABLE IF NOT EXISTS gm_rhist (game VARCHAR(32) NOT NULL, mode VARCHAR(24) NOT NULL, cc CHAR(2) NOT NULL, rg VARCHAR(3) NOT NULL, b INT NOT NULL,'
        . ' n INT NOT NULL DEFAULT 0, PRIMARY KEY (game, mode, cc, rg, b))' . $e);
}
function gm_run($f) {                                     // the first request creates the tables
    try { return $f(); }
    catch (PDOException $e) {
        if ($e->getCode() !== '42S02' && stripos($e->getMessage(), 'no such table') === false) throw $e;
        gm_tables();
        return $f();
    }
}
function gm_add($g, $m, $cc, $b, $d) {                    // number of devices with best b: +1 or -1, for the world ('') and the country
    foreach ($cc === '' ? array('') : array('', $cc) as $c) {
        $st = db()->prepare('UPDATE gm_hist SET n = n + ? WHERE game = ? AND mode = ? AND cc = ? AND b = ?');
        $st->execute(array($d, $g, $m, $c, $b));
        if (!$st->rowCount() && $d > 0) db()->prepare('INSERT INTO gm_hist (game, mode, cc, b, n) VALUES (?, ?, ?, ?, 1)')->execute(array($g, $m, $c, $b));
    }
}
function gm_radd($g, $m, $cc, $rg, $b, $d) {             // the same count for one area of a country
    $st = db()->prepare('UPDATE gm_rhist SET n = n + ? WHERE game = ? AND mode = ? AND cc = ? AND rg = ? AND b = ?');
    $st->execute(array($d, $g, $m, $cc, $rg, $b));
    if (!$st->rowCount() && $d > 0) db()->prepare('INSERT INTO gm_rhist (game, mode, cc, rg, b, n) VALUES (?, ?, ?, ?, ?, 1)')->execute(array($g, $m, $cc, $rg, $b));
}
function gm_rank($g, $m, $cc, $b, $dir, $rg = '') {       // [rank of score b, players, average best, best] in the world (''), a country or an area
    $u = gm_unit($g);
    $r = q1('SELECT COALESCE(SUM(CASE WHEN b ' . ($dir > 0 ? '>' : '<') . ' ? THEN n ELSE 0 END), 0) AS better, COALESCE(SUM(n), 0) AS t, COALESCE(SUM(b * n), 0) AS s, '
          . ($dir > 0 ? 'MAX' : 'MIN') . '(b) AS top FROM ' . ($rg === '' ? 'gm_hist' : 'gm_rhist') . ' WHERE game = ? AND mode = ? AND cc = ?' . ($rg === '' ? '' : ' AND rg = ?') . ' AND n > 0',
          $rg === '' ? array($b, $g, $m, $cc) : array($b, $g, $m, $cc, $rg));
    $n = (int)$r['t']; $t = max($n, (int)$r['better'] + 1);
    return array((int)$r['better'] + 1, $t, $n ? round($u * $r['s'] / $n, 1) : $u * $b, $u * ($n ? (int)$r['top'] : $b));
}

$res = gm_run(function () use ($in, $g, $m, $s, $b, $cc, $dir, $dk, $nop) {
    $best = $s; $add = $nop ? 0 : 1;
    if ($in['a'] === 's') {
        $now = gmdate('Y-m-d H:i:s');
        $row = q1('SELECT cc, best FROM gm_best WHERE dk = ? AND game = ? AND mode = ?', array($dk, $g, $m));
        if (!$row) {
            db()->prepare('INSERT INTO gm_best (dk, game, mode, cc, best, plays, updated) VALUES (?, ?, ?, ?, ?, 1, ?)')->execute(array($dk, $g, $m, $cc, $s, $now));
            gm_add($g, $m, $cc, $b, 1);
        } else {
            $old = (int)$row['best']; $ob = $g === '2048-game' ? (int)floor($old / 4) : $old;
            $better = $dir > 0 ? $s > $old : $s < $old;
            if ($better || $row['cc'] !== $cc) {           // a better score, or the same device in another country: move it in the counts
                $nb = $better ? $s : $old;
                gm_add($g, $m, $row['cc'], $ob, -1);
                gm_add($g, $m, $cc, $g === '2048-game' ? (int)floor($nb / 4) : $nb, 1);
                db()->prepare('UPDATE gm_best SET cc = ?, best = ?, plays = plays + ?, updated = ? WHERE dk = ? AND game = ? AND mode = ?')->execute(array($cc, $nb, $add, $now, $dk, $g, $m));
                $best = $nb;
            } else {
                db()->prepare('UPDATE gm_best SET plays = plays + ?, updated = ? WHERE dk = ? AND game = ? AND mode = ?')->execute(array($add, $now, $dk, $g, $m));
                $best = $old;
            }
        }
    }
    $o = array('b' => $best, 'w' => gm_rank($g, $m, '', $b, $dir));
    if ($cc !== '') $o['c'] = gm_rank($g, $m, $cc, $b, $dir);
    return $o;
});
// the area: its own two tables (made on the first request with an area), so the tables above stay as they are
if ($in['a'] === 's') gm_run(function () use ($g, $m, $cc, $rg, $dk, $res) {
    $nb = (int)floor($res['b'] / gm_unit($g)); $now = gmdate('Y-m-d H:i:s');
    $row = q1('SELECT cc, rg, b FROM gm_rbest WHERE dk = ? AND game = ? AND mode = ?', array($dk, $g, $m));
    if (!$row) {
        if ($rg === '') return;
        db()->prepare('INSERT INTO gm_rbest (dk, game, mode, cc, rg, b, updated) VALUES (?, ?, ?, ?, ?, ?, ?)')->execute(array($dk, $g, $m, $cc, $rg, $nb, $now));
        gm_radd($g, $m, $cc, $rg, $nb, 1);
        return;
    }
    if ($row['cc'] === $cc && $row['rg'] === $rg && (int)$row['b'] === $nb) return;
    if ($row['rg'] !== '') gm_radd($g, $m, $row['cc'], $row['rg'], (int)$row['b'], -1);   // moved to another area, or a better score
    if ($rg !== '') gm_radd($g, $m, $cc, $rg, $nb, 1);
    db()->prepare('UPDATE gm_rbest SET cc = ?, rg = ?, b = ?, updated = ? WHERE dk = ? AND game = ? AND mode = ?')->execute(array($cc, $rg, $nb, $now, $dk, $g, $m));
});
if ($rg !== '') $res['r'] = gm_run(function () use ($g, $m, $cc, $rg, $b, $dir) { return gm_rank($g, $m, $cc, $b, $dir, $rg); });
gm_out($res);
