<?php
/* =========================================================
   Aplus worksheets: my progress (scores saved on the server)
   ---------------------------------------------------------
   No name, no email, no cookie. A device keeps a secret key (localStorage ws:me),
   the server keeps only its SHA-256. A transfer code (12 letters) lets another device
   show the same progress.

   POST JSON, answers JSON (Cache-Control: no-store)
     {a:"new", imp:{s:[[pkey,set,best,n,plays]…], d:[[day,ok]…]}}   -> {k, c}   a new learner (with the scores already on this device)
     {a:"save", k, ev:[[pkey,set,ok,n,full,day]…]}                    -> {ok:1}   finished quizzes (set 0 = 10-question challenge)
     {a:"get", k, lang}                                                -> {c, units:[…], days:[…]}
     {a:"link", code, k?}                                              -> {k, c}   this device joins the learner with that code
                                                                                   (its own scores are added to that learner)
   pkey = country-subject-grade-slug (prog_key in core.php); the unit is stored by its fixed number (inc/app-ids.json).

   Tables (created here when missing; only INSERT and UPDATE, never DELETE):
     ws_user   (id, code, created, seen)
     ws_device (dkey = SHA-256 of the device key, user_id, created, seen)
     ws_score  (user_id, unit, setno, best, best_n, last, last_n, plays, ok_sum, n_sum, updated)
     ws_day    (user_id, day, ok, q)
   A later login adds a table ws_login (provider, sub, user_id) and points devices at the same user_id;
   nothing here has to change for that.
   ========================================================= */
require __DIR__ . '/../inc/core.php';

header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
header('X-Robots-Tag: noindex');

function me_out($a, $code = 200) { http_response_code($code); echo json_encode($a, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES); exit; }
if ($_SERVER['REQUEST_METHOD'] !== 'POST') me_out(array('err' => 'post'), 405);
$raw = file_get_contents('php://input', false, null, 0, 400000);
$in = json_decode($raw, true);
if (!is_array($in) || !isset($in['a'])) me_out(array('err' => 'request'), 400);

const ME_ABC = '23456789ABCDEFGHJKLMNPQRSTUVWXYZ';     // no 0 O 1 I (easy to read and type)

function me_tables() {
    $e = ' ENGINE=InnoDB DEFAULT CHARSET=utf8mb4';
    db()->exec('CREATE TABLE IF NOT EXISTS ws_user (id BIGINT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,'
        . ' code CHAR(12) NOT NULL, created DATETIME NOT NULL, seen DATETIME NOT NULL, UNIQUE KEY code (code))' . $e);
    db()->exec('CREATE TABLE IF NOT EXISTS ws_device (dkey BINARY(32) NOT NULL PRIMARY KEY, user_id BIGINT UNSIGNED NOT NULL,'
        . ' created DATETIME NOT NULL, seen DATETIME NOT NULL, KEY user_id (user_id))' . $e);
    db()->exec('CREATE TABLE IF NOT EXISTS ws_score (user_id BIGINT UNSIGNED NOT NULL, unit INT UNSIGNED NOT NULL,'
        . ' setno SMALLINT UNSIGNED NOT NULL, best SMALLINT UNSIGNED NOT NULL DEFAULT 0, best_n SMALLINT UNSIGNED NOT NULL DEFAULT 0,'
        . ' last SMALLINT UNSIGNED NOT NULL DEFAULT 0, last_n SMALLINT UNSIGNED NOT NULL DEFAULT 0, plays INT UNSIGNED NOT NULL DEFAULT 0,'
        . ' ok_sum INT UNSIGNED NOT NULL DEFAULT 0, n_sum INT UNSIGNED NOT NULL DEFAULT 0, updated DATETIME NOT NULL,'
        . ' PRIMARY KEY (user_id, unit, setno))' . $e);
    db()->exec('CREATE TABLE IF NOT EXISTS ws_day (user_id BIGINT UNSIGNED NOT NULL, day DATE NOT NULL,'
        . ' ok INT UNSIGNED NOT NULL DEFAULT 0, q INT UNSIGNED NOT NULL DEFAULT 0, PRIMARY KEY (user_id, day))' . $e);
    me_tables_sub();
}
function me_tables_sub() {                     // each day by subject: answers and study time (seconds)
    db()->exec('CREATE TABLE IF NOT EXISTS ws_day_sub (user_id BIGINT UNSIGNED NOT NULL, day DATE NOT NULL, subj VARCHAR(80) NOT NULL,'
        . ' ok INT UNSIGNED NOT NULL DEFAULT 0, q INT UNSIGNED NOT NULL DEFAULT 0, okx INT UNSIGNED NOT NULL DEFAULT 0, sec INT UNSIGNED NOT NULL DEFAULT 0,'
        . ' PRIMARY KEY (user_id, day, subj)) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4');
}
function me_run($f) {                         // the first request creates the tables
    try { return $f(); }
    catch (PDOException $e) {
        if ($e->getCode() !== '42S02') throw $e;
        me_tables();
        return $f();
    }
}

function me_ids($what = 'id') {               // pkey -> unit number ('id'), pkey -> subject ('subj'), grade key -> subject ('grade')
    static $m = null;
    if ($m === null) {
        $m = array('id' => array(), 'subj' => array(), 'grade' => array());
        $ids = json_decode((string)@file_get_contents(__DIR__ . '/../inc/app-ids.json'), true);
        if (is_array($ids)) foreach ($ids as $p => $id) {
            $k = str_replace('/', '-', $p);
            $x = explode('/', $p);
            $m['id'][$k] = (int)$id;
            $m['subj'][$k] = $x[0] . '/' . $x[1];
            $m['grade'][$x[0] . '-' . $x[1] . '-' . $x[2]] = $x[0] . '/' . $x[1];
        }
    }
    return $m[$what];
}
/* study time of one quiz: the time spent on the questions (ms, at most 60 s each, from ws.js) and about 5 s
   to read each explanation; without a time, about 25 s a question */
function me_sec($ms, $q) {
    $s = $ms > 0 ? (int)round($ms / 1000) + 5 * $q : 25 * $q;
    return max(2 * $q, min(150 * $q, $s));
}
/* $ok of $q right; $okx = right answers whose number of questions is not known (kept on the device before saving) */
function me_sub_add($uid, $day, $subj, $ok, $q, $sec, $okx = 0) {
    if ($subj === '' || strlen($subj) > 80) return;
    $f = function () use ($uid, $day, $subj, $ok, $q, $sec, $okx) {
        db()->prepare('INSERT INTO ws_day_sub (user_id, day, subj, ok, q, okx, sec) VALUES (?,?,?,?,?,?,?)'
            . ' ON DUPLICATE KEY UPDATE ok = ok + VALUES(ok), q = q + VALUES(q), okx = okx + VALUES(okx), sec = sec + VALUES(sec)')
            ->execute(array($uid, $day, $subj, $ok, $q, $okx, $sec));
    };
    try { $f(); } catch (PDOException $e) { if ($e->getCode() !== '42S02') throw $e; me_tables_sub(); $f(); }
}
function me_hash($k) { return hash('sha256', (string)$k, true); }
function me_user($k) {
    if (!is_string($k) || !preg_match('/^[A-Za-z0-9_-]{43}$/', $k)) return 0;
    $r = q1('SELECT user_id FROM ws_device WHERE dkey=?', array(me_hash($k)));
    if (!$r) return 0;
    db()->prepare('UPDATE ws_device SET seen=NOW() WHERE dkey=?')->execute(array(me_hash($k)));
    db()->prepare('UPDATE ws_user SET seen=NOW() WHERE id=?')->execute(array($r['user_id']));
    return (int)$r['user_id'];
}
function me_newkey() { return rtrim(strtr(base64_encode(random_bytes(32)), '+/', '-_'), '='); }
function me_device($uid) {
    $k = me_newkey();
    db()->prepare('INSERT INTO ws_device (dkey, user_id, created, seen) VALUES (?, ?, NOW(), NOW())')->execute(array(me_hash($k), $uid));
    return $k;
}
function me_code_of($uid) { $r = q1('SELECT code FROM ws_user WHERE id=?', array($uid)); return $r ? $r['code'] : ''; }
function me_day($d) {                         // the learner's own date; nothing far from today
    if (!is_string($d) || !preg_match('/^\d{4}-\d{2}-\d{2}$/', $d)) return gmdate('Y-m-d');
    $t = strtotime($d . ' 00:00:00 UTC');
    if ($t === false || abs($t - time()) > 2 * 86400) return gmdate('Y-m-d');
    return $d;
}

/* one finished quiz: plays, answers and the day always count; the best only for a whole set (full).
   $sum = [plays, ok_sum, n_sum] to add; $t = when (merging two learners keeps the newer "last") */
function me_add($uid, $unit, $set, $ok, $n, $full, $sum = null, $t = null) {
    if ($sum === null) $sum = array(1, $ok, $n);
    $old = q1('SELECT best, best_n, UNIX_TIMESTAMP(updated) AS t FROM ws_score WHERE user_id=? AND unit=? AND setno=?', array($uid, $unit, $set));
    $better = $full && $n > 0 && (!$old || (int)$old['best_n'] === 0 || $ok * (int)$old['best_n'] > (int)$old['best'] * $n) ? 1 : 0;
    $newer = (!$old || $t === null || $t >= (int)$old['t']) ? 1 : 0;
    $when = $t === null ? time() : max(1, (int)$t);
    db()->prepare('INSERT INTO ws_score (user_id, unit, setno, best, best_n, last, last_n, plays, ok_sum, n_sum, updated)'
        . ' VALUES (?,?,?,?,?,?,?,?,?,?,FROM_UNIXTIME(?)) ON DUPLICATE KEY UPDATE'
        . ' best = IF(?, ?, best), best_n = IF(?, ?, best_n), last = IF(?, ?, last), last_n = IF(?, ?, last_n),'
        . ' plays = plays + ?, ok_sum = ok_sum + ?, n_sum = n_sum + ?, updated = GREATEST(updated, FROM_UNIXTIME(?))')
        ->execute(array($uid, $unit, $set, $better ? $ok : 0, $better ? $n : 0, $ok, $n, $sum[0], $sum[1], $sum[2], $when,
                         $better, $ok, $better, $n, $newer, $ok, $newer, $n, $sum[0], $sum[1], $sum[2], $when));
}
function me_day_add($uid, $day, $ok, $q) {
    db()->prepare('INSERT INTO ws_day (user_id, day, ok, q) VALUES (?,?,?,?) ON DUPLICATE KEY UPDATE ok = ok + VALUES(ok), q = q + VALUES(q)')
        ->execute(array($uid, $day, $ok, $q));
}
function me_ev($uid, $ev) {
    $ids = me_ids(); $sub = me_ids('subj');
    $n = 0;
    foreach (array_slice((array)$ev, 0, 300) as $e) {
        if (!is_array($e) || count($e) < 5 || !is_string($e[0]) || !isset($ids[$e[0]])) continue;
        $set = (int)$e[1]; $ok = (int)$e[2]; $q = (int)$e[3];
        if ($set < 0 || $set > 100 || $q < 1 || $q > 100 || $ok < 0 || $ok > $q) continue;
        me_add($uid, $ids[$e[0]], $set, $ok, $q, !empty($e[4]));
        $day = me_day(isset($e[5]) ? $e[5] : '');
        me_day_add($uid, $day, $ok, $q);
        me_sub_add($uid, $day, $sub[$e[0]], $ok, $q, me_sec(isset($e[6]) ? max(0, (int)$e[6]) : 0, $q));
        $n++;
    }
    return $n;
}
/* scores already on the device (from before saving on the server): best of each set, 10-question rounds, days */
function me_import($uid, $imp) {
    if (!is_array($imp)) return;
    $ids = me_ids();
    foreach (array_slice(isset($imp['s']) ? (array)$imp['s'] : array(), 0, 3000) as $e) {
        if (!is_array($e) || count($e) < 5 || !is_string($e[0]) || !isset($ids[$e[0]])) continue;
        $set = (int)$e[1]; $ok = (int)$e[2]; $q = (int)$e[3]; $pl = max(1, min(10000, (int)$e[4]));
        if ($set < 0 || $set > 100 || $q < 1 || $q > 100 || $ok < 0 || $ok > $q) continue;
        me_add($uid, $ids[$e[0]], $set, $ok, $q, true, array($pl, $ok, $q));
    }
    foreach (array_slice(isset($imp['d']) ? (array)$imp['d'] : array(), 0, 600) as $e) {
        if (!is_array($e) || count($e) < 2 || !is_string($e[0]) || !preg_match('/^\d{4}-\d{2}-\d{2}$/', $e[0])) continue;
        $ok = max(0, min(100000, (int)$e[1]));
        if (!$ok) continue;
        me_day_add($uid, $e[0], $ok, 0);             // only correct answers were kept on the device
        $gk = me_ids('grade');                         // [day, correct, grade key]: the subject of those answers
        if (isset($e[2]) && is_string($e[2]) && isset($gk[$e[2]])) me_sub_add($uid, $e[0], $gk[$e[2]], 0, 0, (int)round($ok * 31), $ok);
    }
}
function me_newuser() {
    for ($t = 0; $t < 5; $t++) {
        $c = '';
        for ($i = 0; $i < 12; $i++) $c .= ME_ABC[random_int(0, 31)];
        try {
            db()->prepare('INSERT INTO ws_user (code, created, seen) VALUES (?, NOW(), NOW())')->execute(array($c));
            return array((int)db()->lastInsertId(), $c);
        } catch (PDOException $e) {
            if ($e->getCode() !== '23000') throw $e;   // the same code by chance: try another
        }
    }
    me_out(array('err' => 'busy'), 503);
}

$a = (string)$in['a'];
try {
    if ($a === 'new') {
        me_out(me_run(function () use ($in) {
            list($uid, $c) = me_newuser();
            $k = me_device($uid);
            me_import($uid, isset($in['imp']) ? $in['imp'] : null);
            return array('k' => $k, 'c' => $c);
        }));
    }
    if ($a === 'save') {
        me_out(me_run(function () use ($in) {
            $uid = me_user(isset($in['k']) ? $in['k'] : '');
            if (!$uid) return array('err' => 'key');
            return array('ok' => 1, 'n' => me_ev($uid, isset($in['ev']) ? $in['ev'] : array()));
        }));
    }
    if ($a === 'link') {
        $code = strtoupper(preg_replace('/[^A-Za-z0-9]/', '', isset($in['code']) ? (string)$in['code'] : ''));
        if (!preg_match('/^[' . ME_ABC . ']{12}$/', $code)) { usleep(500000); me_out(array('err' => 'code')); }
        me_out(me_run(function () use ($in, $code) {
            $to = q1('SELECT id FROM ws_user WHERE code=?', array($code));
            if (!$to) { sleep(1); return array('err' => 'code'); }   // slow down guessing
            $to = (int)$to['id'];
            $k = isset($in['k']) ? $in['k'] : '';
            $from = me_user($k);
            if ($from && $from !== $to) {                            // add this device's scores to the learner with the code
                foreach (qa('SELECT unit, setno, best, best_n, last, last_n, plays, ok_sum, n_sum, UNIX_TIMESTAMP(updated) AS t FROM ws_score WHERE user_id=?', array($from)) as $r) {
                    if ((int)$r['best_n'] > 0) me_add($to, (int)$r['unit'], (int)$r['setno'], (int)$r['best'], (int)$r['best_n'], true, array(0, 0, 0), 1);
                    me_add($to, (int)$r['unit'], (int)$r['setno'], (int)$r['last'], max(1, (int)$r['last_n']), false,
                           array((int)$r['plays'], (int)$r['ok_sum'], (int)$r['n_sum']), (int)$r['t']);
                }
                foreach (qa('SELECT day, ok, q FROM ws_day WHERE user_id=?', array($from)) as $r) me_day_add($to, $r['day'], (int)$r['ok'], (int)$r['q']);
                try {
                    foreach (qa('SELECT day, subj, ok, q, okx, sec FROM ws_day_sub WHERE user_id=?', array($from)) as $r)
                        me_sub_add($to, $r['day'], $r['subj'], (int)$r['ok'], (int)$r['q'], (int)$r['sec'], (int)$r['okx']);
                } catch (PDOException $e) { if ($e->getCode() !== '42S02') throw $e; }
                db()->prepare('UPDATE ws_device SET user_id=? WHERE dkey=?')->execute(array($to, me_hash($k)));
                return array('k' => $k, 'c' => $code, 'merged' => 1);
            }
            if ($from === $to) return array('k' => $k, 'c' => $code);
            return array('k' => me_device($to), 'c' => $code);
        }));
    }
    if ($a === 'get') {
        $lang = isset($in['lang']) && is_string($in['lang']) ? $in['lang'] : 'en';
        T(array($lang));
        me_out(me_run(function () use ($in) {
            $uid = me_user(isset($in['k']) ? $in['k'] : '');
            if (!$uid) return array('err' => 'key');
            $rows = qa('SELECT unit, setno, best, best_n, last, last_n, plays, ok_sum, n_sum, UNIX_TIMESTAMP(updated) AS t'
                     . ' FROM ws_score WHERE user_id=? ORDER BY updated DESC LIMIT 5000', array($uid));
            $byid = array();
            foreach (json_decode((string)@file_get_contents(__DIR__ . '/../inc/app-ids.json'), true) ?: array() as $p => $id) $byid[(int)$id] = $p;
            $units = array();
            foreach ($rows as $r) {
                $id = (int)$r['unit'];
                if (!isset($byid[$id])) continue;
                if (!isset($units[$id])) $units[$id] = array('p' => $byid[$id], 'sc' => array());
                $units[$id]['sc'][] = array((int)$r['setno'], (int)$r['best'], (int)$r['best_n'], (int)$r['last'], (int)$r['last_n'],
                                            (int)$r['plays'], (int)$r['ok_sum'], (int)$r['n_sum'], (int)$r['t']);
            }
            // names of the units, grades, subjects and countries
            $keys = array();
            foreach ($units as $u) $keys[] = explode('/', $u['p']);
            $names = array(); $grades = array();
            foreach (array_chunk($keys, 200) as $ch) {
                $w = implode(' OR ', array_fill(0, count($ch), '(country=? AND subject=? AND grade=? AND slug=?)'));
                foreach (qa('SELECT country, subject, grade, slug, title, short_title FROM ws_unit WHERE ' . $w, call_user_func_array('array_merge', $ch)) as $x)
                    $names[$x['country'] . '/' . $x['subject'] . '/' . $x['grade'] . '/' . $x['slug']] = $x['short_title'] !== '' ? $x['short_title'] : $x['title'];
                foreach ($ch as $s) $grades[$s[0] . '/' . $s[1] . '/' . $s[2]] = $s;
            }
            $glab = array();
            foreach (array_chunk(array_values($grades), 200) as $ch) {
                $w = implode(' OR ', array_fill(0, count($ch), '(g.country=? AND g.subject=? AND g.slug=?)'));
                $args = array();
                foreach ($ch as $s) { $args[] = $s[0]; $args[] = $s[1]; $args[] = $s[2]; }
                foreach (qa('SELECT g.country, g.subject, g.slug, g.name, g.sort, s.name AS sname, s.sort AS ssort, c.name AS cname, c.sort AS csort, c.lang'
                          . ' FROM ws_grade g JOIN ws_subject s ON s.country=g.country AND s.slug=g.subject JOIN ws_country c ON c.code=g.country WHERE ' . $w, $args) as $x) {
                    T(array($x['lang']));                                // the grade name in the unit's own language
                    $glab[$x['country'] . '/' . $x['subject'] . '/' . $x['slug']] = array(gs($x['name'], $x['sname']), $x['cname'],
                        (int)$x['csort'] * 1000000 + (int)$x['ssort'] * 1000 + (int)$x['sort'], is_exam_subject($x['subject']) ? 100 : 10);
                }
            }
            $out = array();
            foreach ($units as $u) {
                $g = substr($u['p'], 0, strrpos($u['p'], '/'));
                if (!isset($names[$u['p']], $glab[$g])) continue;     // a unit that is not on the site any more
                $u['t'] = $names[$u['p']];
                $u['g'] = $g;
                $out[] = $u;
            }
            $days = array();
            foreach (qa('SELECT day, ok, q FROM ws_day WHERE user_id=? AND day >= ? ORDER BY day', array($uid, gmdate('Y-m-d', time() - 400 * 86400))) as $d)
                $days[] = array($d['day'], (int)$d['ok'], (int)$d['q']);
            // by subject: [day, subject, correct, questions, seconds, correct with the questions not known];
            // what a day has beyond them is "other" (subject '')
            $from = gmdate('Y-m-d', time() - 400 * 86400);
            $sd = array(); $have = array();
            try {
                foreach (qa('SELECT day, subj, ok, q, okx, sec FROM ws_day_sub WHERE user_id=? AND day >= ?', array($uid, $from)) as $r) {
                    $sd[] = array($r['day'], $r['subj'], (int)$r['ok'], (int)$r['q'], (int)$r['sec'], (int)$r['okx']);
                    if (!isset($have[$r['day']])) $have[$r['day']] = array(0, 0);
                    $have[$r['day']][0] += (int)$r['ok'] + (int)$r['okx']; $have[$r['day']][1] += (int)$r['q'];
                }
            } catch (PDOException $e) { if ($e->getCode() !== '42S02') throw $e; }
            foreach ($days as $d) {
                $h = isset($have[$d[0]]) ? $have[$d[0]] : array(0, 0);
                $q = max(0, $d[2] - $h[1]); $ok = min($q, max(0, $d[1] - $h[0])); $okx = max(0, $d[1] - $h[0] - $ok);
                if ($q || $okx) $sd[] = array($d[0], '', $ok, $q, 25 * $q + 31 * $okx, $okx);
            }
            $subs = array();
            foreach ($sd as $r) if ($r[1] !== '') $subs[$r[1]] = explode('/', $r[1]);
            $slab = array();
            foreach (array_chunk(array_values($subs), 200) as $ch) {
                $w = implode(' OR ', array_fill(0, count($ch), '(s.country=? AND s.slug=?)'));
                foreach (qa('SELECT s.country, s.slug, s.name, c.name AS cname, c.lang FROM ws_subject s JOIN ws_country c ON c.code=s.country WHERE ' . $w,
                            call_user_func_array('array_merge', $ch)) as $x) {
                    T(array($x['lang']));
                    $slab[$x['country'] . '/' . $x['slug']] = array($x['name'], $x['cname']);
                }
            }
            return array('c' => me_code_of($uid), 'units' => $out, 'grades' => $glab, 'days' => $days, 'sub' => $sd, 'subs' => $slab);
        }));
    }
    me_out(array('err' => 'action'), 400);
} catch (PDOException $e) {
    me_out(array('err' => 'db'), 503);
}
