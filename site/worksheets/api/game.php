<?php
/* =========================================================
   Aplus learning games: anonymous ranking (/worksheets/api/game.php)
   ---------------------------------------------------------
   No name, no email, no cookie. A device keeps a random key (localStorage gm:k); the server keeps only its SHA-256.
   Each device has one best score per game and mode; the ranks are counted from the bests of every device.

   POST JSON {a:"s", g:game, m:mode, s:score, cc:country, k:device key}
     -> {b: best of this device, w:[rank, players], c:[rank, players] (country)}   rank of this score
   GET ?a=b&g=&m=&s=&cc=  -> same answer without saving (for a best that is already saved)

   Tables (created here when missing; only INSERT and UPDATE, never DELETE):
     gm_best (dk, game, mode, cc, best, plays, updated)       one row per device, game and mode
     gm_hist (game, mode, cc, b, n)                            number of devices whose best is b ('' = world)
   ========================================================= */
require __DIR__ . '/../inc/core.php';

header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
header('X-Robots-Tag: noindex');
function gm_out($a, $code = 200) { http_response_code($code); echo json_encode($a, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES); exit; }

/* game => [direction (1: higher is better, -1: lower is better), highest score, mode pattern] */
$GM = array(
    'math-sprint'      => array(1, 400, '/^[0-4]\.[0-2]$/'),
    'world-map-quiz'   => array(1, 999, '/^[qf]\.(world|af|am|as|eu|oc)$/'),
    'fraction-compare' => array(1, 999, '/^0$/'),
    'coordinate-game'  => array(1, 999, '/^[01]$/'),
    'number-line-game' => array(1, 1000, '/^[0-3]$/'),
    'angle-estimate'   => array(1, 1000, '/^[01]$/'),
    'memory-game'      => array(-1, 400, '/^[01]\.(12|16|20)$/'),
    'sliding-puzzle'   => array(-1, 9999, '/^[34]$/'),
    'tower-of-hanoi'   => array(-1, 9999, '/^[3-8]$/'),
    'pattern-memory'   => array(1, 300, '/^0$/'),
    'code-breaker'     => array(-1, 10, '/^[01]$/'),
    'number-guess'     => array(-1, 999, '/^(100|1000)$/'),
    '2048-game'        => array(1, 9999999, '/^0$/'),
);
/* least possible score (a lower score cannot be true) */
$MIN = array('memory-game' => 6, 'tower-of-hanoi' => 7, 'sliding-puzzle' => 1, 'code-breaker' => 1, 'number-guess' => 1);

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
$b = $g === '2048-game' ? (int)floor($s / 4) : $s;        // the bucket the score is counted in

function gm_tables() {
    $my = db()->getAttribute(PDO::ATTR_DRIVER_NAME) === 'mysql';
    $e = $my ? ' ENGINE=InnoDB DEFAULT CHARSET=utf8mb4' : '';
    db()->exec('CREATE TABLE IF NOT EXISTS gm_best (dk ' . ($my ? 'BINARY(32)' : 'BLOB') . ' NOT NULL, game VARCHAR(32) NOT NULL, mode VARCHAR(24) NOT NULL,'
        . ' cc CHAR(2) NOT NULL DEFAULT \'\', best INT NOT NULL, plays INT NOT NULL DEFAULT 1, updated DATETIME NOT NULL, PRIMARY KEY (dk, game, mode))' . $e);
    db()->exec('CREATE TABLE IF NOT EXISTS gm_hist (game VARCHAR(32) NOT NULL, mode VARCHAR(24) NOT NULL, cc CHAR(2) NOT NULL, b INT NOT NULL,'
        . ' n INT NOT NULL DEFAULT 0, PRIMARY KEY (game, mode, cc, b))' . $e);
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
function gm_rank($g, $m, $cc, $b, $dir) {                 // [rank of score b, players]
    $r = q1('SELECT COALESCE(SUM(CASE WHEN b ' . ($dir > 0 ? '>' : '<') . ' ? THEN n ELSE 0 END), 0) AS better, COALESCE(SUM(n), 0) AS t FROM gm_hist WHERE game = ? AND mode = ? AND cc = ?', array($b, $g, $m, $cc));
    $t = max((int)$r['t'], (int)$r['better'] + 1);
    return array((int)$r['better'] + 1, $t);
}

$res = gm_run(function () use ($in, $g, $m, $s, $b, $cc, $dir) {
    $best = $s;
    if ($in['a'] === 's') {
        $k = isset($in['k']) ? (string)$in['k'] : '';
        if (!preg_match('/^[A-Za-z0-9_-]{16,64}$/', $k)) gm_out(array('err' => 'key'), 400);
        $dk = hash('sha256', $k, true); $now = gmdate('Y-m-d H:i:s');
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
                db()->prepare('UPDATE gm_best SET cc = ?, best = ?, plays = plays + 1, updated = ? WHERE dk = ? AND game = ? AND mode = ?')->execute(array($cc, $nb, $now, $dk, $g, $m));
                $best = $nb;
            } else {
                db()->prepare('UPDATE gm_best SET plays = plays + 1, updated = ? WHERE dk = ? AND game = ? AND mode = ?')->execute(array($now, $dk, $g, $m));
                $best = $old;
            }
        }
    }
    $o = array('b' => $best, 'w' => gm_rank($g, $m, '', $b, $dir));
    if ($cc !== '') $o['c'] = gm_rank($g, $m, $cc, $b, $dir);
    return $o;
});
gm_out($res);
