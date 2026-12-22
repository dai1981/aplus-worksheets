<?php
/* =========================================================
   Aplus game room: play short games together (/worksheets/api/gameroom.php, page: /gameroom/)
   ---------------------------------------------------------
   NO DATABASE. Everything is kept in a fixed number of small JSON files in inc/live/gameroom/ (the folder inc/ is
   closed to browsers by .htaccess). The files are used again and again, never deleted, and never grow in number:
     p01–p15.json  public rooms      f01–f20.json  rooms for friends (6-digit code)
     sum.json      people per room   day.json / week.json  points of today and this week (Japan time)

   All rooms follow the same clock, so nobody has to press "start":
     one round = GR_BREAK seconds (results, vote for the next game) + GR_PLAY seconds (everyone plays the same questions)

   No login, no name, no e-mail, no IP address: a device sends a random key (only its hash is kept) and the number of an
   animal + 1–99. Messages are the numbers of set phrases, so nothing free can be written.

   POST (form)  act = beat | leave | say | cheer | new
     id   device key          a, k   animal and number        cc  country (2 letters, optional)
     r    room (p01, f03 …; empty = the server chooses)       code  6 digits (rooms for friends)
     beat:  rd, c, w  right and wrong answers of round rd     v  vote for the next game (0–5)
     say:   x  phrase          cheer:  to  seat
   The points are worked out here from c and w; answers faster than a person can give are not counted.
   ========================================================= */

const GR_ON    = true;      // false = the game room stops (the page goes on as practice for one). Nothing else is touched
const GR_BREAK = 20;        // seconds
const GR_PLAY  = 45;
const GR_LOCK  = 12;        // the vote closes this many seconds into the break
const GR_LATE  = 6;         // the last scores of a round may arrive this late
const GR_SEATS = 20;        // people in one room
const GR_PUB   = 15;        // public rooms
const GR_FRI   = 20;        // rooms for friends
const GR_GONE  = 45;        // seconds without a sign of life: the seat is free again
const GR_KEEP  = 3000;      // people kept in day.json and week.json
const GR_ANIMALS = 30;
const GR_PHRASES = 12;
/* game => [points for a right answer, minus for a wrong one, least milliseconds for one answer]
   0 mental math, 1 make the number, 2 compare fractions, 3 flags, 4 English words, 5 number hunt */
const GR_GAMES = array(array(10, 5, 450), array(10, 5, 550), array(6, 6, 300), array(10, 5, 400), array(10, 5, 400), array(3, 2, 150));

$origin = isset($_SERVER['HTTP_ORIGIN']) ? $_SERVER['HTTP_ORIGIN'] : '';
if (preg_match('#^https://(www\.)?(apu2|eigo-duke)\.com\z#', $origin)) { header('Access-Control-Allow-Origin: ' . $origin); header('Vary: Origin'); }
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
header('X-Robots-Tag: noindex');
header('X-Content-Type-Options: nosniff');
date_default_timezone_set('Asia/Tokyo');               // a new day starts at midnight in Japan, as in the study room

function out($a) { echo json_encode($a, JSON_HEX_TAG | JSON_HEX_AMP); exit; }
function bad($e) { out(array('ok' => false, 'err' => $e)); }
function post($k) { return isset($_POST[$k]) && is_string($_POST[$k]) ? $_POST[$k] : ''; }
function num($k, $lo, $hi, $def) { $v = post($k); return preg_match('/^\d{1,7}\z/', $v) && (int)$v >= $lo && (int)$v <= $hi ? (int)$v : $def; }

if (!GR_ON) bad('off');
if ($_SERVER['REQUEST_METHOD'] !== 'POST') { http_response_code(405); bad('post'); }
$DIR = __DIR__ . '/../inc/live/gameroom';
if (!is_dir($DIR) && !@mkdir($DIR, 0705, true) && !is_dir($DIR)) bad('dir');

/* one file, one lock: read, change, write. $f(&$d) returns the answer; $d['_w'] = 1 asks for a write */
function jfile($name, $f) {
    global $DIR;
    $h = @fopen($DIR . '/' . $name . '.json', 'c+');
    if (!$h) bad('file');
    flock($h, LOCK_EX);
    $d = json_decode((string)stream_get_contents($h), true);
    if (!is_array($d)) $d = array();
    $r = $f($d);
    if (!empty($d['_w'])) {
        unset($d['_w']);
        $s = json_encode($d);
        if ($s !== false) { rewind($h); fwrite($h, $s); ftruncate($h, strlen($s)); fflush($h); }
    }
    flock($h, LOCK_UN); fclose($h);
    return $r;
}
function jread($name) {
    global $DIR;
    $h = @fopen($DIR . '/' . $name . '.json', 'r');
    if (!$h) return array();
    flock($h, LOCK_SH); $d = json_decode((string)stream_get_contents($h), true); flock($h, LOCK_UN); fclose($h);
    return is_array($d) ? $d : array();
}

/* ---------------------------------------------------------------- the clock */
$NOW = microtime(true); $T = (int)$NOW;
$CYC = GR_BREAK + GR_PLAY;
$RD  = (int)floor($NOW / $CYC);
$POS = $NOW - $RD * $CYC;                              // seconds into this round

/* ---------------------------------------------------------------- who */
$act = post('act');
$key = post('id');
if (!preg_match('/^[A-Za-z0-9_-]{16,64}\z/', $key)) bad('id');
$ID = substr(hash('sha256', 'gr:' . $key), 0, 20);
$cc = strtolower(post('cc')); if (!preg_match('/^[a-z]{2}\z/', $cc)) $cc = '';
$an = num('a', 0, GR_ANIMALS - 1, 0); $kn = num('k', 1, 99, 1);

/* ---------------------------------------------------------------- people per room */
function sum_all() {                                   // [room => people] of the last minute
    global $T; $o = array();
    foreach (jread('sum') as $r => $x) if (is_array($x) && $x[1] > $T - 60 && $x[0] > 0) $o[$r] = $x[0];
    return $o;
}
function sum_set($r, $n) {
    global $T;
    jfile('sum', function (&$d) use ($r, $n, $T) { $d[$r] = array($n, $T); $d['_w'] = 1; });
}
function room_ok($r) {
    return preg_match('/^([pf])(\d\d)\z/', $r, $m) && (int)$m[2] >= 1 && (int)$m[2] <= ($m[1] === 'p' ? GR_PUB : GR_FRI);
}

/* ---------------------------------------------------------------- points of today and this week */
function board_add($name, $period, $add) {             // $add: id => [animal, number, country, points]; answer: top 10, top 10 per country, place of each
    return jfile($name, function (&$d) use ($period, $add) {
        if (!isset($d['t']) || $d['t'] !== $period) $d = array('t' => $period, 'p' => array());
        foreach ($add as $id => $x) {
            $old = isset($d['p'][$id]) ? $d['p'][$id][3] : 0;
            if ($x[3] > 0 || $old) $d['p'][$id] = array($x[0], $x[1], $x[2], $old + $x[3]);
        }
        uasort($d['p'], function ($a, $b) { return $b[3] - $a[3]; });
        if (count($d['p']) > GR_KEEP) $d['p'] = array_slice($d['p'], 0, GR_KEEP, true);
        $d['_w'] = 1;
        $top = array(); $ccs = array(); $me = array(); $i = 0;
        foreach ($add as $x) if ($x[2] !== '') $ccs[$x[2]] = array();
        foreach ($d['p'] as $id => $x) {
            $i++;
            $row = array($x[0], $x[1], $x[2], $x[3], $id);
            if ($i <= 10) $top[] = $row;
            if (isset($ccs[$x[2]]) && count($ccs[$x[2]]) < 10) $ccs[$x[2]][] = $row;
            if (isset($add[$id])) $me[$id] = array($x[3], $i);
        }
        return array('top' => $top, 'cc' => $ccs, 'me' => $me, 'n' => $i);
    });
}

/* ---------------------------------------------------------------- one room */
function pts($g, $c, $w) { $G = GR_GAMES[$g]; return max(0, $c * $G[0] - $w * $G[1]); }
function ev(&$d, $e) {
    global $T;
    $d['en'] = (isset($d['en']) ? $d['en'] : 0) + 1; $e['i'] = $d['en']; $e['t'] = $T;
    $d['ev'][] = $e; if (count($d['ev']) > 14) $d['ev'] = array_slice($d['ev'], -14);
    $d['_w'] = 1;
}
/* bring the room up to now: free the empty seats, move the scores on, close the vote, count the points */
function room_step(&$d, $r) {
    global $T, $RD, $POS;
    foreach (array('p' => array(), 'ev' => array(), 'g' => array(), 'rk' => null, 'fin' => 0) as $k => $v) if (!isset($d[$k])) $d[$k] = $v;
    foreach ($d['p'] as $id => $p) if ($p['t'] < $T - GR_GONE) { unset($d['p'][$id]); $d['_w'] = 1; }
    if (!isset($d['g'][$RD]) && ($POS >= GR_LOCK || !$d['p'])) {
        // points of the round before
        $pr = $RD - 1; $add = array(); $best = 0; $who = array(); $played = 0;
        if ($d['fin'] !== $pr && isset($d['g'][$pr])) {
            foreach ($d['p'] as $id => $p) {
                $s = isset($p['s'][$pr]) ? pts($d['g'][$pr][0], $p['s'][$pr][0], $p['s'][$pr][1]) : 0;
                $add[$id] = array($p['a'], $p['k'], $p['cc'], $s);
                if ($s > 0) $played++;
                if ($s > $best) { $best = $s; $who = array($id); } elseif ($s > 0 && $s === $best) $who[] = $id;
            }
            if ($played) {
                $day = board_add('day', date('Y-m-d'), $add); $week = board_add('week', date('o-W'), $add);
                $d['rk'] = array('d' => $day['top'], 'c' => $day['cc'], 'w' => $week['top'], 'n' => $day['n']);
                foreach ($d['p'] as $id => $p) if (isset($day['me'][$id])) { $d['p'][$id]['td'] = $day['me'][$id]; $d['p'][$id]['wk'] = isset($week['me'][$id]) ? $week['me'][$id] : array(0, 0); }
                if ($played >= 2) foreach ($who as $id) {
                    $p = $d['p'][$id]; $d['p'][$id]['win'] = 1 + (isset($p['win']) ? $p['win'] : 0);
                    ev($d, array('k' => 'win', 'a' => $p['a'], 'n' => $p['k'], 'cc' => $p['cc'], 's' => $p['n'], 'p' => $best, 'id' => $id));
                }
            }
            $d['fin'] = $pr;
        }
        // the next game: most votes; without votes the games take turns
        $n = count(GR_GAMES); $v = array_fill(0, $n, 0);
        foreach ($d['p'] as $id => $p) if (isset($p['v'])) { $v[$p['v']]++; unset($d['p'][$id]['v']); }
        $g = $RD % $n; if (max($v) > 0) { $m = array_keys($v, max($v)); $g = $m[mt_rand(0, count($m) - 1)]; }
        $d['g'] = array_filter($d['g'], function ($k) use ($RD) { return $k >= $RD - 1; }, ARRAY_FILTER_USE_KEY);
        $d['g'][$RD] = array($g, mt_rand(1, 2000000000));
        foreach ($d['p'] as $id => $p) if (!empty($p['s'])) $d['p'][$id]['s'] = array_filter($p['s'], function ($k) use ($RD) { return $k >= $RD - 1; }, ARRAY_FILTER_USE_KEY);
        $d['_w'] = 1;
    }
}
/* right and wrong answers of a round, checked against the clock */
function room_score(&$d, $id, $rd, $c, $w) {
    global $NOW, $RD, $POS, $CYC;
    if (!isset($d['g'][$rd])) return;
    if (!($rd === $RD && $POS >= GR_BREAK) && !($rd === $RD - 1 && $POS <= GR_LATE && $d['fin'] !== $rd)) return;
    $start = $rd * $CYC + GR_BREAK; $gone = min($NOW, $start + GR_PLAY) - $start;
    $old = isset($d['p'][$id]['s'][$rd]) ? $d['p'][$id]['s'][$rd] : array(0, 0, $start);
    if ($c < $old[0] || $w < $old[1] || $c + $w === $old[0] + $old[1]) return;
    $ms = GR_GAMES[$d['g'][$rd][0]][2];
    if ($c + $w > $gone * 1000 / $ms + 2) return;                                             // faster than a person since the start
    if ($c + $w - $old[0] - $old[1] > ($NOW - $old[2] + 1.5) * 1000 / $ms + 2) return;        // … or since the last report
    $d['p'][$id]['s'][$rd] = array($c, $w, round($NOW, 1)); $d['_w'] = 1;
}
function room_view(&$d, $id, $r) {
    global $NOW, $RD, $POS;
    $S = array(); $pr = $RD - 1; $v = array_fill(0, count(GR_GAMES), 0);
    foreach ($d['p'] as $k => $p) {
        if (isset($p['v'])) $v[$p['v']]++;
        $x = array('s' => $p['n'], 'a' => $p['a'], 'k' => $p['k'], 'cc' => $p['cc'], 'td' => isset($p['td']) ? $p['td'][0] : 0, 'w' => isset($p['win']) ? $p['win'] : 0, 'h' => isset($p['h']) ? $p['h'] : 0);
        if (isset($d['g'][$RD]) && isset($p['s'][$RD])) $x['c'] = pts($d['g'][$RD][0], $p['s'][$RD][0], $p['s'][$RD][1]);
        if (isset($d['g'][$pr]) && isset($p['s'][$pr])) $x['l'] = pts($d['g'][$pr][0], $p['s'][$pr][0], $p['s'][$pr][1]);
        if ($k === $id) $x['me'] = 1;
        $S[] = $x;
    }
    usort($S, function ($a, $b) { return $a['s'] - $b['s']; });
    $me = $d['p'][$id];
    $rows = function ($L) use ($id) { $o = array(); foreach ((array)$L as $x) $o[] = array($x[0], $x[1], $x[2], $x[3], $x[4] === $id ? 1 : 0); return $o; };   // the hash is not sent
    $rk = $d['rk'];
    $sum = sum_all(); $tot = array_sum($sum); $rooms = array();
    foreach ($sum as $k => $n) if ($k[0] === 'p') $rooms[] = array($k, $n);
    sort($rooms);
    return array('ok' => true, 'now' => (int)round($NOW * 1000), 'r' => $r, 'code' => isset($d['code']) ? $d['code'] : '', 'rd' => $RD, 'brk' => GR_BREAK, 'play' => GR_PLAY, 'lock' => GR_LOCK,
        'g' => isset($d['g'][$RD]) ? $d['g'][$RD] : null, 'pg' => isset($d['g'][$pr]) ? $d['g'][$pr][0] : null, 'v' => $v, 'mv' => isset($me['v']) ? $me['v'] : null,
        'p' => $S, 'ev' => array_map(function ($e) use ($id) { if (isset($e['id'])) { if ($e['id'] === $id) $e['me'] = 1; unset($e['id']); } return $e; }, $d['ev']),
        'rk' => $rk ? array('d' => $rows($rk['d']), 'w' => $rows($rk['w']), 'c' => $rows(isset($rk['c'][$me['cc']]) ? $rk['c'][$me['cc']] : array()), 'n' => $rk['n']) : null,
        'my' => array(isset($me['td']) ? $me['td'] : array(0, 0), isset($me['wk']) ? $me['wk'] : array(0, 0)),
        'rooms' => $rooms, 'tot' => $tot,
        'next' => $tot < 100 ? 5 : ($tot < 250 ? 8 : 15));                                    // busy: every page asks less often
}
/* do something in a room as the person $ID (who gets a seat when needed) */
function room_do($r, $code, $f, $enter = true) {
    global $ID, $T, $an, $kn, $cc;
    $n = null;
    $res = jfile($r, function (&$d) use ($r, $code, $f, $enter, &$n, $ID, $T, $an, $kn, $cc) {
        if ($r[0] === 'f' && (!isset($d['code']) || !hash_equals($d['code'], $code))) return array('ok' => false, 'err' => 'code');
        room_step($d, $r);
        if (!isset($d['p'][$ID])) {
            if (!$enter) return array('ok' => false, 'err' => 'out');
            if (count($d['p']) >= GR_SEATS) return array('ok' => false, 'err' => 'full');
            $used = array(); foreach ($d['p'] as $p) $used[$p['n']] = 1;
            for ($s = 1; isset($used[$s]); $s++);
            $d['p'][$ID] = array('n' => $s, 'a' => $an, 'k' => $kn, 'cc' => $cc, 't' => $T, 's' => array());
            foreach (array('td' => array('day', date('Y-m-d')), 'wk' => array('week', date('o-W'))) as $k => $b) {   // back again: the points of today are still there
                $x = jread($b[0]);
                if (isset($x['p'][$ID]) && $x['t'] === $b[1]) $d['p'][$ID][$k] = array($x['p'][$ID][3], array_search($ID, array_map('strval', array_keys($x['p'])), true) + 1);
            }
            ev($d, array('k' => 'in', 'a' => $an, 'n' => $kn, 'cc' => $cc, 'id' => $ID)); $n = count($d['p']);
        }
        $p = &$d['p'][$ID];
        if ($p['t'] < $T - 9) { $p['t'] = $T; $d['_w'] = 1; }
        if ($p['a'] !== $an || $p['k'] !== $kn || $p['cc'] !== $cc) { $p['a'] = $an; $p['k'] = $kn; $p['cc'] = $cc; $d['_w'] = 1; }
        unset($p);
        $e = $f($d);
        if ($n === null && (!isset($d['sm']) || $d['sm'] < $T - 20)) $n = count($d['p']);
        if ($n !== null) { $d['sm'] = $T; $d['_w'] = 1; }
        if ($n !== null) sum_set($r, $n);
        $o = room_view($d, $ID, $r); if ($e) $o['err'] = $e;
        return $o;
    });
    return $res;
}

/* ---------------------------------------------------------------- requests */
$r = post('r'); $code = post('code');
if ($code !== '') {                                    // 6 digits: the first two are the room
    if (!preg_match('/^\d{6}\z/', $code) || !room_ok('f' . substr($code, 0, 2))) bad('code');
    $r = 'f' . substr($code, 0, 2);
}
if ($r !== '' && !room_ok($r)) bad('room');

if ($act === 'new') {                                  // a room for friends: the first one that has been empty for 10 minutes
    for ($i = 1; $i <= GR_FRI; $i++) {
        $f = sprintf('f%02d', $i);
        $c = jfile($f, function (&$d) use ($i, $T, $f) {
            foreach (isset($d['p']) ? $d['p'] : array() as $p) if ($p['t'] > $T - 600) return '';
            if (isset($d['made']) && $d['made'] > $T - 600) return '';
            $d = array('code' => sprintf('%02d%04d', $i, random_int(0, 9999)), 'made' => $T, '_w' => 1);
            return $d['code'];
        });
        if ($c !== '') out(array('ok' => true, 'code' => $c));
    }
    bad('busy');
}
if ($act === 'leave') {
    if ($r === '') bad('room');
    $n = jfile($r, function (&$d) use ($ID) {
        if (!isset($d['p'][$ID])) return null;
        $p = $d['p'][$ID]; unset($d['p'][$ID]); ev($d, array('k' => 'out', 'a' => $p['a'], 'n' => $p['k'], 'cc' => $p['cc']));
        return count($d['p']);
    });
    if ($n !== null) sum_set($r, $n);
    out(array('ok' => true));
}
if ($act === 'say') {
    if ($r === '') bad('room');
    $x = num('x', 0, GR_PHRASES - 1, -1); if ($x < 0) bad('x');
    out(room_do($r, $code, function (&$d) use ($ID, $T, $x) {
        $p = $d['p'][$ID];
        if (isset($p['sy']) && $p['sy'] > $T - 4) return 'fast';
        $d['p'][$ID]['sy'] = $T;
        ev($d, array('k' => 'say', 'a' => $p['a'], 'n' => $p['k'], 'cc' => $p['cc'], 's' => $p['n'], 'x' => $x, 'id' => $ID));
    }, false));
}
if ($act === 'cheer') {
    if ($r === '') bad('room');
    $to = num('to', 1, GR_SEATS, 0);
    out(room_do($r, $code, function (&$d) use ($ID, $T, $to) {
        $p = $d['p'][$ID];
        if (isset($p['cy']) && $p['cy'] > $T - 5) return 'fast';
        foreach ($d['p'] as $id => $q) if ($q['n'] === $to && $id !== $ID) {
            $d['p'][$id]['h'] = 1 + (isset($q['h']) ? $q['h'] : 0); $d['p'][$ID]['cy'] = $T;
            ev($d, array('k' => 'cheer', 'a' => $p['a'], 'n' => $p['k'], 'cc' => $p['cc'], 'to' => $to, 'id' => $ID));
        }
    }, false));
}
if ($act === 'beat') {
    $rd = post('rd'); $rd = preg_match('/^\d{1,10}\z/', $rd) ? (int)$rd : 0;
    $c = num('c', 0, 999, 0); $w = num('w', 0, 999, 0); $v = num('v', 0, count(GR_GAMES) - 1, -1);
    $f = function (&$d) use ($ID, $rd, $c, $w, $v, $RD, $POS) {
        if ($rd && $c + $w > 0) room_score($d, $ID, $rd, $c, $w);
        // votes: any time until the vote of the next round closes
        if ($v >= 0 && (!isset($d['p'][$ID]['v']) || $d['p'][$ID]['v'] !== $v)) { $d['p'][$ID]['v'] = $v; $d['_w'] = 1; }
    };
    if ($r !== '') { $o = room_do($r, $code, $f); if (!empty($o['ok']) || $r[0] === 'f') out($o); }
    // the server chooses: the first room that still has space, so that people meet
    $sum = sum_all(); $skip = $r;
    for ($i = 1; $i <= GR_PUB; $i++) {
        $q = sprintf('p%02d', $i);
        if ($q === $skip || (isset($sum[$q]) && $sum[$q] >= GR_SEATS)) continue;
        $o = room_do($q, '', $f); if (!empty($o['ok'])) out($o);
    }
    bad('full');
}
bad('act');
