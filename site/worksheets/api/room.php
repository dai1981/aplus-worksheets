<?php
/* =========================================================
   Aplus learning games: play together (/worksheets/api/room.php)
   ---------------------------------------------------------
   A teacher makes a room and shows the code; players join with the code and a nickname, then everyone plays
   the same questions (one seed) for the same time, and the scores show live. The pages ask for the state about
   every 2 seconds (no WebSocket on this server).

   POST JSON
     {a:"new", g, m}                 -> {code, ht (host token), seed, dur}
     {a:"join", code, name}          -> {pid, pt (player token), g, m, seed, dur, st}
     {a:"start", code, ht}           -> {ok:1}   the game starts 4 seconds later for everyone
     {a:"score", code, pid, pt, s, d} -> {ok:1}  s = score now, d = 1 when the player has finished
     {a:"state", code}               -> {st (0 waiting, 1 playing), at (start, ms), now (ms), dur, g, m, p:[[name, score, done, pid]…]}
   Tables (created here when missing; only INSERT and UPDATE, never DELETE):
     gm_room   (code, game, mode, seed, st, ht, at, dur, created)
     gm_player (code, pid, pt, name, score, done, seen)
   ========================================================= */
require __DIR__ . '/../inc/core.php';

header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
header('X-Robots-Tag: noindex');
function rm_out($a, $code = 200) { http_response_code($code); echo json_encode($a, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES); exit; }
if ($_SERVER['REQUEST_METHOD'] !== 'POST') rm_out(array('err' => 'post'), 405);
$in = json_decode((string)file_get_contents('php://input', false, null, 0, 4000), true);
if (!is_array($in) || !isset($in['a'])) rm_out(array('err' => 'request'), 400);

/* games that can be played together: game => [mode pattern, seconds, highest score] */
$RM = array(
    'math-sprint'      => array('/^[0-4]\.[0-2]$/', 60, 400),
    'fraction-compare' => array('/^0$/', 60, 200),
    'coordinate-game'  => array('/^[01]$/', 60, 200),
    'world-map-quiz'   => array('/^[qf]\.(world|af|am|as|eu|oc)$/', 60, 200),
    'make-ten'         => array('/^(10|20|100)$/', 60, 300),
    'equation-sprint'  => array('/^[0-2]$/', 60, 300),
);
const RM_MAX = 60;                                       // players in one room

function rm_tables() {
    $my = db()->getAttribute(PDO::ATTR_DRIVER_NAME) === 'mysql';
    $e = $my ? ' ENGINE=InnoDB DEFAULT CHARSET=utf8mb4' : '';
    db()->exec('CREATE TABLE IF NOT EXISTS gm_room (code CHAR(6) NOT NULL PRIMARY KEY, game VARCHAR(32) NOT NULL, mode VARCHAR(24) NOT NULL,'
        . ' seed INT NOT NULL, st TINYINT NOT NULL DEFAULT 0, ht CHAR(64) NOT NULL, at BIGINT NOT NULL DEFAULT 0, dur INT NOT NULL, created DATETIME NOT NULL)' . $e);
    db()->exec('CREATE TABLE IF NOT EXISTS gm_player (code CHAR(6) NOT NULL, pid INT NOT NULL, pt CHAR(64) NOT NULL, name VARCHAR(40) NOT NULL,'
        . ' score INT NOT NULL DEFAULT 0, done TINYINT NOT NULL DEFAULT 0, seen DATETIME NOT NULL, PRIMARY KEY (code, pid))' . $e);
}
function rm_run($f) {
    try { return $f(); }
    catch (PDOException $e) {
        if ($e->getCode() !== '42S02' && stripos($e->getMessage(), 'no such table') === false) throw $e;
        rm_tables();
        return $f();
    }
}
function rm_ms() { return (int)round(microtime(true) * 1000); }
function rm_tok() { return bin2hex(random_bytes(16)); }
function rm_room($code) {
    if (!preg_match('/^\d{6}$/', (string)$code)) rm_out(array('err' => 'code'), 400);
    $r = q1('SELECT * FROM gm_room WHERE code = ? AND created > ?', array($code, gmdate('Y-m-d H:i:s', time() - 86400)));
    if (!$r) rm_out(array('err' => 'noroom'), 404);
    return $r;
}
function rm_name($s) {
    $s = preg_replace('/[\x00-\x1F<>&"\'\\\\]/u', '', (string)$s);
    $s = trim(preg_replace('/\s+/u', ' ', $s));
    return mb_substr($s, 0, 16, 'UTF-8');
}

$res = rm_run(function () use ($in, $RM) {
    $a = $in['a'];
    if ($a === 'new') {
        $g = isset($in['g']) ? (string)$in['g'] : ''; $m = isset($in['m']) ? (string)$in['m'] : '';
        if (!isset($RM[$g]) || !preg_match($RM[$g][0], $m)) rm_out(array('err' => 'game'), 400);
        $ht = rm_tok(); $seed = random_int(1, 2000000000); $now = gmdate('Y-m-d H:i:s');
        for ($i = 0; $i < 20; $i++) {                    // a code that is not used by a room of the last day
            $code = sprintf('%06d', random_int(100000, 999999));
            $old = q1('SELECT created FROM gm_room WHERE code = ?', array($code));
            if ($old && strtotime($old['created'] . ' UTC') > time() - 86400) continue;
            if ($old) db()->prepare('UPDATE gm_room SET game = ?, mode = ?, seed = ?, st = 0, ht = ?, at = 0, dur = ?, created = ? WHERE code = ?')->execute(array($g, $m, $seed, hash('sha256', $ht), $RM[$g][1], $now, $code));
            else db()->prepare('INSERT INTO gm_room (code, game, mode, seed, st, ht, at, dur, created) VALUES (?, ?, ?, ?, 0, ?, 0, ?, ?)')->execute(array($code, $g, $m, $seed, hash('sha256', $ht), $RM[$g][1], $now));
            return array('code' => $code, 'ht' => $ht, 'seed' => $seed, 'dur' => $RM[$g][1]);
        }
        rm_out(array('err' => 'busy'), 503);
    }
    $r = rm_room(isset($in['code']) ? $in['code'] : '');
    if ($a === 'join') {
        $name = rm_name(isset($in['name']) ? $in['name'] : '');
        $n = q1('SELECT COUNT(*) AS n, COALESCE(MAX(pid), 0) AS mx FROM gm_player WHERE code = ?', array($r['code']));
        if ((int)$n['n'] >= RM_MAX) rm_out(array('err' => 'full'), 409);
        $pid = (int)$n['mx'] + 1; if ($name === '') $name = '#' . $pid;
        $pt = rm_tok();
        db()->prepare('INSERT INTO gm_player (code, pid, pt, name, score, done, seen) VALUES (?, ?, ?, ?, 0, 0, ?)')->execute(array($r['code'], $pid, hash('sha256', $pt), $name, gmdate('Y-m-d H:i:s')));
        return array('pid' => $pid, 'pt' => $pt, 'name' => $name, 'g' => $r['game'], 'm' => $r['mode'], 'seed' => (int)$r['seed'], 'dur' => (int)$r['dur'], 'st' => (int)$r['st']);
    }
    if ($a === 'start') {
        if (!isset($in['ht']) || !hash_equals($r['ht'], hash('sha256', (string)$in['ht']))) rm_out(array('err' => 'host'), 403);
        $seed = (int)$r['st'] ? random_int(1, 2000000000) : (int)$r['seed'];   // a new round gets new questions
        db()->prepare('UPDATE gm_room SET st = 1, at = ?, seed = ? WHERE code = ?')->execute(array(rm_ms() + 4000, $seed, $r['code']));
        db()->prepare('UPDATE gm_player SET score = 0, done = 0 WHERE code = ?')->execute(array($r['code']));
        return array('ok' => 1);
    }
    if ($a === 'score') {
        $pid = isset($in['pid']) ? (int)$in['pid'] : 0; $s = isset($in['s']) ? (int)$in['s'] : 0;
        if ($s < 0 || $s > $RM[$r['game']][2]) rm_out(array('err' => 'score'), 400);
        $p = q1('SELECT pt FROM gm_player WHERE code = ? AND pid = ?', array($r['code'], $pid));
        if (!$p || !isset($in['pt']) || !hash_equals($p['pt'], hash('sha256', (string)$in['pt']))) rm_out(array('err' => 'player'), 403);
        if ((int)$r['st'] !== 1 || rm_ms() > (int)$r['at'] + (int)$r['dur'] * 1000 + 8000) rm_out(array('err' => 'late'), 409);
        db()->prepare('UPDATE gm_player SET score = ?, done = ?, seen = ? WHERE code = ? AND pid = ?')->execute(array($s, empty($in['d']) ? 0 : 1, gmdate('Y-m-d H:i:s'), $r['code'], $pid));
        return array('ok' => 1);
    }
    if ($a === 'state') {
        $p = array();
        foreach (qa('SELECT pid, name, score, done FROM gm_player WHERE code = ? ORDER BY score DESC, pid', array($r['code'])) as $x) $p[] = array($x['name'], (int)$x['score'], (int)$x['done'], (int)$x['pid']);
        return array('st' => (int)$r['st'], 'at' => (int)$r['at'], 'now' => rm_ms(), 'dur' => (int)$r['dur'], 'g' => $r['game'], 'm' => $r['mode'], 'seed' => (int)$r['seed'], 'p' => $p);
    }
    rm_out(array('err' => 'action'), 400);
});
rm_out($res);
