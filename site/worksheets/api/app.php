<?php
/* =========================================================
   Aplus worksheets: data for the science app (read only)
   ---------------------------------------------------------
   The app shows these units with its own quiz screens (bunpo screens), not with a WebView.
   Each unit is downloaded only when it is opened, and kept in the app's QuizDB
   under bunpoCategory{id} (id = fixed number from 500001, inc/app-ids.json, tools/build_app_ids.py).

   GET ?a=countries&lang=xx     countries and subjects (small): s, name, n = units, q = questions in one unit, st / stc = US state
   GET ?a=list&c=us&s=math      grades and units of one subject
   GET ?a=unit&p=us/math/grade-3/area   one unit in the bunpo format:
         items: [{no, question, answer:[{dat: correct}, {dat}, {dat}, {dat}], description, blocks?}]
         question  plain text (fractions 3/4, x², tables as lines). Used by the card and list screens.
         blocks    only when the question has pictures or tables: [{t}, {fig, w, h}, {tbl, hd}]
   GET ?a=ui&lang=xx            words for the app's unit menu in that language

   Only reads ws_country / ws_subject / ws_grade / ws_unit. Writes nothing.
   ========================================================= */
require __DIR__ . '/../inc/core.php';

header('Content-Type: application/json; charset=utf-8');
header('X-Robots-Tag: noindex');
header('Access-Control-Allow-Origin: *');
if (!ob_start('ob_gzhandler')) ob_start();

function app_out($data, $max_age) {
    $body = json_encode($data, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
    $etag = '"app-' . md5($body) . '"';
    header('ETag: ' . $etag);
    header('Cache-Control: public, max-age=' . $max_age);
    $inm = isset($_SERVER['HTTP_IF_NONE_MATCH']) ? preg_replace('/-(gzip|br)"$/', '"', preg_replace('/^W\//', '', trim($_SERVER['HTTP_IF_NONE_MATCH']))) : '';
    if ($inm === $etag) { http_response_code(304); exit; }
    echo $body;
    exit;
}
function app_fail($msg, $code = 400) { http_response_code($code); echo json_encode(array('err' => $msg)); exit; }

function app_ids() {
    static $ids = null;
    if ($ids === null) {
        $f = __DIR__ . '/../inc/app-ids.json';
        $ids = is_file($f) ? json_decode(file_get_contents($f), true) : array();
        if (!is_array($ids)) $ids = array();
    }
    return $ids;
}

/* ---------------------------------------------------------------- HTML -> app text */
const APP_SUP = array('0'=>'⁰','1'=>'¹','2'=>'²','3'=>'³','4'=>'⁴','5'=>'⁵','6'=>'⁶','7'=>'⁷','8'=>'⁸','9'=>'⁹',
    '+'=>'⁺','−'=>'⁻','-'=>'⁻','='=>'⁼','('=>'⁽',')'=>'⁾','n'=>'ⁿ','i'=>'ⁱ','x'=>'ˣ','a'=>'ᵃ','b'=>'ᵇ','c'=>'ᶜ','d'=>'ᵈ',
    'e'=>'ᵉ','k'=>'ᵏ','m'=>'ᵐ','t'=>'ᵗ','y'=>'ʸ','T'=>'ᵀ','°'=>'°','′'=>'′','*'=>'*');
const APP_SUB = array('0'=>'₀','1'=>'₁','2'=>'₂','3'=>'₃','4'=>'₄','5'=>'₅','6'=>'₆','7'=>'₇','8'=>'₈','9'=>'₉',
    '+'=>'₊','−'=>'₋','-'=>'₋','='=>'₌','('=>'₍',')'=>'₎','a'=>'ₐ','e'=>'ₑ','o'=>'ₒ','x'=>'ₓ','n'=>'ₙ','i'=>'ᵢ',
    'k'=>'ₖ','m'=>'ₘ','t'=>'ₜ','r'=>'ᵣ','p'=>'ₚ','s'=>'ₛ','h'=>'ₕ','j'=>'ⱼ','l'=>'ₗ','u'=>'ᵤ','v'=>'ᵥ');

function app_script($s, $map, $mark) {
    $s = trim($s);
    if ($s === '') return '';
    $out = '';
    foreach (preg_split('//u', $s, -1, PREG_SPLIT_NO_EMPTY) as $ch) {
        if (!isset($map[$ch])) return $mark . (mb_strlen($s) > 1 ? '(' . $s . ')' : $s);
        $out .= $map[$ch];
    }
    return $out;
}
function app_each($s, $mark) {           // put a combining mark on every letter or digit
    $out = '';
    foreach (preg_split('//u', $s, -1, PREG_SPLIT_NO_EMPTY) as $ch) $out .= $ch . ($ch === ' ' ? '' : $mark);
    return $out;
}
function app_frac($n, $d) {
    // a lone number, letter or root stays as it is; anything longer (2√x, x + 1, 3a) gets brackets
    $p = function ($x) { $x = trim($x); return mb_strlen($x) > 1 && !preg_match('/^[−\-]?([\d.,]+|\p{L}[\x{00B2}\x{00B3}\x{2070}-\x{2079}]?|√\p{L}|√\d+)$/u', $x) ? '(' . $x . ')' : $x; };
    return $p($n) . '/' . $p($d);
}
function app_cls($el) { return ' ' . $el->getAttribute('class') . ' '; }

/* $ctx: the tables and pictures found so far (blocks mode). Returns text; tables and pictures become \x01T0\x01 / \x01F0\x01 */
function app_walk($node, &$ctx) {
    if ($node->nodeType === XML_TEXT_NODE) {
        return preg_replace('/[ \t\r\n]+/u', ' ', $node->nodeValue);
    }
    if ($node->nodeType !== XML_ELEMENT_NODE) return '';
    $tag = strtolower($node->nodeName);
    $cls = app_cls($node);
    $kids = function () use ($node, &$ctx) { $s = ''; foreach ($node->childNodes as $c) $s .= app_walk($c, $ctx); return $s; };
    if ($tag === 'br') return "\n";
    if ($tag === 'script' || $tag === 'style') return '';
    if ($tag === 'rt' || $tag === 'rp') return '';            // ruby: keep the kanji, drop the reading (Japan)
    if ($tag === 'sup') return app_script($kids(), APP_SUP, '^');
    if ($tag === 'sub') return app_script($kids(), APP_SUB, '_');
    if ($tag === 'table') {
        $rows = array(); $hd = 0;
        foreach ($node->getElementsByTagName('tr') as $i => $tr) {
            $cells = array(); $allth = true;
            foreach ($tr->childNodes as $td) {
                if ($td->nodeType !== XML_ELEMENT_NODE) continue;
                $t = strtolower($td->nodeName);
                if ($t !== 'td' && $t !== 'th') continue;
                if ($t !== 'th') $allth = false;
                $dummy = null;
                $cells[] = app_clean(app_walk($td, $dummy));
            }
            if ($cells) { $rows[] = $cells; if ($i === 0 && $allth) $hd = 1; }
        }
        if (is_array($ctx)) { $ctx[] = array('tbl' => $rows, 'hd' => $hd); return "\x01T" . (count($ctx) - 1) . "\x01"; }
        $lines = array(); foreach ($rows as $r) $lines[] = implode(' | ', $r);
        return "\n" . implode("\n", $lines) . "\n";
    }
    if ($tag === 'span') {
        if (strpos($cls, ' fr ') !== false) {
            $n = ''; $d = '';
            foreach ($node->childNodes as $c) {
                if ($c->nodeType !== XML_ELEMENT_NODE) continue;
                if (strpos(app_cls($c), ' fn ') !== false) $n = app_walk($c, $ctx);
                if (strpos(app_cls($c), ' fd ') !== false) $d = app_walk($c, $ctx);
            }
            return "\x02" . app_frac($n, $d) . "\x04";       // \x02 / \x04: a space before or after it next to a digit, letter or root (2 1/2, 1/2 x)
        }
        if (strpos($cls, ' jmt ') !== false || strpos($cls, ' jmt3 ') !== false) {      // Japan: 2×2 / 3×3 matrix
            $cells = array();
            foreach ($node->childNodes as $c) if ($c->nodeType === XML_ELEMENT_NODE) $cells[] = trim(app_walk($c, $ctx));
            $txt = array(); foreach (array_chunk($cells, strpos($cls, ' jmt3 ') !== false ? 3 : 2) as $r) $txt[] = implode(' ', $r);
            return '[' . implode('; ', $txt) . ']';
        }
        if (strpos($cls, ' jrn ') !== false) { $k = trim($kids()); return preg_match('/^[\d.\p{L}]+$/u', $k) ? $k : '(' . $k . ')'; }   // Japan: √2, √(a + b)
        if (strpos($cls, ' mx ') !== false) {
            $cells = array();
            foreach ($node->childNodes as $c) if ($c->nodeType === XML_ELEMENT_NODE) $cells[] = trim(app_walk($c, $ctx));
            $m = preg_match('/ m(\d) /', $cls, $mm) ? (int)$mm[1] : 1;
            if (strpos($cls, ' det ') !== false) $m = (int)round(sqrt(count($cells)));
            if ($m < 1) $m = 1;
            $rows = array_chunk($cells, $m);
            $txt = array(); foreach ($rows as $r) $txt[] = implode(' ', $r);
            if (strpos($cls, ' det ') !== false) return '|' . implode('; ', $txt) . '|';
            if ($m === 1) return '(' . implode(', ', $cells) . ')';
            return '[' . implode('; ', $txt) . ']';
        }
        if (strpos($cls, ' ov ') !== false || stripos($node->getAttribute('style'), 'overline') !== false) return app_each($kids(), "\u{0305}");
        if (strpos($cls, ' rd ') !== false) return app_each($kids(), "\u{0307}");
        if (strpos($cls, ' vec ') !== false) return $kids() . "\u{20D7}";
        if (strpos($cls, ' sys ') !== false) return "\n" . $kids() . "\n";
    }
    if (in_array($tag, array('div', 'p', 'figure', 'figcaption', 'li', 'tr'), true)) return "\n" . $kids() . "\n";
    return $kids();
}
function app_clean($s) {
    $s = preg_replace('/(\d)\x02/u', '$1 ', $s);
    $s = str_replace("\x02", '', $s);
    $s = preg_replace('/\x04(?=[\p{L}\d√(])/u', ' ', $s);
    $s = str_replace("\x04", '', $s);
    $s = preg_replace('/[ \t]+/u', ' ', $s);
    $s = preg_replace('/ *\n */u', "\n", $s);
    $s = preg_replace('/\n{2,}/u', "\n", $s);
    return trim($s);
}
function app_dom($html) {
    $doc = new DOMDocument();
    libxml_use_internal_errors(true);
    $doc->loadHTML('<?xml encoding="UTF-8"><body>' . $html . '</body>', LIBXML_NOERROR | LIBXML_NOWARNING);
    libxml_clear_errors();
    return $doc->getElementsByTagName('body')->item(0);
}
/* one line of text (choices, explanations) */
function app_text($html) {
    if ($html === '' || $html === null) return '';
    $html = preg_replace('/<svg\b.*?<\/svg>/s', '', $html);
    $body = app_dom($html);
    if (!$body) return '';
    $ctx = null; $s = '';
    foreach ($body->childNodes as $c) $s .= app_walk($c, $ctx);
    return app_clean(html_entity_decode($s, ENT_QUOTES | ENT_HTML5, 'UTF-8'));
}
/* a picture for react-native-svg (SvgXml): double quotes, px instead of rem, no page-only attributes */
function app_svg($svg, &$w, &$h) {
    $svg = preg_replace('/\s(role|aria-label|aria-hidden|data-[\w-]+|class)=(\'[^\']*\'|"[^"]*")/', '', $svg);
    $svg = preg_replace_callback('/\s([\w:-]+)=\'([^\']*)\'/', function ($m) {
        return ' ' . $m[1] . '="' . str_replace('"', '&quot;', $m[2]) . '"';
    }, $svg);
    $svg = preg_replace_callback('/([\d.]+)rem\b/', function ($m) { return round((float)$m[1] * 16, 2) . 'px'; }, $svg);
    if (strpos($svg, 'xmlns=') === false) $svg = preg_replace('/^<svg\b/', '<svg xmlns="http://www.w3.org/2000/svg"', $svg);
    $w = 300; $h = 200;
    if (preg_match('/viewBox="\s*[-\d.]+[\s,]+[-\d.]+[\s,]+([\d.]+)[\s,]+([\d.]+)/', $svg, $m)) { $w = (float)$m[1]; $h = (float)$m[2]; }
    return $svg;
}
/* texts of the web quiz (ws.js), for the app's quiz screen. <b> is kept: the app shows it bold */
function app_quiz_text($lang) {
    $j = js_text($lang);
    $keep = array('ok', 'ng', 'ans', 'next', 'result', 'done', 'score', 'best', 'm100', 'm80', 'mlow', 'redoMiss', 'redoAll',
                  'okWords', 'ngWords', 'streak', 'perfect', 'good', 'soloTop', 'soloFew', 'soloOne', 'soloFast', 'soloC', 'soloE', 'soloW', 'soloWE', 'total', 'notYet', 'start',
                  'soloR', 'soloWR', 'soloRR', 'soloRRUp', 'soloRRTop', 'soloPick', 'soloRgN', 'rankBtn',
                  'tier', 'rankOf', 'toGo', 'levelUp', 'keepGoing', 'yay', 'achieved', 'ask', 'goFor', 'later', 'allDone', 'lap', 'laps',   // levels (ranks)
                  'mixScore', 'mixNext', 'mixBest', 'mixFirst', 'mixSk', 'mixPos', 'mixPosE', 'mixWide', 'mixWorld', 'mixCardP',   // 10-question round
                  'rkQ', 'rkFirst', 'rkLeft', 'rkWait', 'rkNow', 'rkLive');
    $o = array();
    foreach ($keep as $k) if (isset($j[$k])) $o[$k] = $j[$k];
    return $o;
}

/* ranking texts of the app (the unit's ranking on the set screen, "around you" after a set) and the back button */
function app_rank_text($lang) {
    $R = array(
        //        back,        rkT,                         est,          mine,             plays,      none,                                                         ladT,               ladYou,  ladNx,                                   ladTop,                            rank,      estN,                                                                   pick
        'en' => array('Back', 'Ranking for this unit', 'estimate', 'Your area', '{n} players', 'No results yet. Be the first to finish a set!', 'Around you', 'You', 'One more right answer: <b>#{k}</b>!', 'You are #1! Keep it up.', '#{k}', '“Estimate” is a guess until enough players have finished this unit.', 'Choose your area'),
        'de' => array('Zurück', 'Rangliste dieser Einheit', 'Richtwert', 'Deine Region', '{n} Spieler', 'Noch keine Ergebnisse. Sei die oder der Erste!', 'Um dich herum', 'Du', 'Noch eine richtige Antwort: <b>Platz {k}</b>!', 'Du bist auf Platz 1! Weiter so.', 'Platz {k}', '„Richtwert“ ist eine Schätzung, bis genug Spieler die Einheit gelöst haben.', 'Region wählen'),
        'fr' => array('Retour', 'Classement de cette leçon', 'estimation', 'Ta région', '{n} joueurs', 'Pas encore de résultats. Sois le premier !', 'Autour de toi', 'Toi', 'Encore une bonne réponse : <b>{k}e</b> !', 'Tu es 1er ! Continue.', '{k}e', '« Estimation » : une prévision en attendant assez de joueurs.', 'Choisir ta région'),
        'it' => array('Indietro', 'Classifica di questa unità', 'stima', 'La tua regione', '{n} giocatori', 'Ancora nessun risultato. Sii il primo!', 'Intorno a te', 'Tu', 'Ancora una risposta giusta: <b>{k}°</b>!', 'Sei 1°! Continua così.', '{k}°', '«Stima»: una previsione finché non hanno giocato abbastanza persone.', 'Scegli la regione'),
        'es' => array('Atrás', 'Clasificación de esta unidad', 'estimación', 'Tu región', '{n} jugadores', 'Aún no hay resultados. ¡Sé el primero!', 'A tu alrededor', 'Tú', 'Una respuesta correcta más: ¡<b>{k}.º</b>!', '¡Eres el 1.º! Sigue así.', '{k}.º', '«Estimación»: una previsión hasta que jueguen suficientes personas.', 'Elige tu región'),
        'es-AR' => array('Atrás', 'Ranking de esta unidad', 'estimación', 'Tu provincia', '{n} jugadores', 'Todavía no hay resultados. ¡Sé el primero!', 'A tu alrededor', 'Vos', 'Una respuesta correcta más: ¡<b>{k}.º</b>!', '¡Sos el 1.º! Seguí así.', '{k}.º', '«Estimación»: una previsión hasta que jueguen suficientes personas.', 'Elegí tu provincia'),
        'pt-BR' => array('Voltar', 'Ranking desta unidade', 'estimativa', 'Seu estado', '{n} jogadores', 'Ainda não há resultados. Seja o primeiro!', 'Perto de você', 'Você', 'Mais uma resposta certa: <b>{k}º</b>!', 'Você é o 1º! Continue assim.', '{k}º', '“Estimativa”: uma previsão até que joguem pessoas suficientes.', 'Escolha seu estado'),
        'nl' => array('Terug', 'Ranglijst van dit onderwerp', 'schatting', 'Jouw provincie', '{n} spelers', 'Nog geen resultaten. Wees de eerste!', 'Om je heen', 'Jij', 'Nog één goed antwoord: <b>plaats {k}</b>!', 'Je staat op 1! Ga zo door.', 'plaats {k}', '“Schatting”: een verwachting tot genoeg spelers meedoen.', 'Kies je provincie'),
        'pl' => array('Wstecz', 'Ranking tego tematu', 'szacunek', 'Twoje województwo', 'graczy: {n}', 'Jeszcze brak wyników. Bądź pierwszy!', 'Wokół ciebie', 'Ty', 'Jeszcze jedna dobra odpowiedź: <b>{k}. miejsce</b>!', 'Jesteś na 1. miejscu! Tak trzymaj.', '{k}. miejsce', '„Szacunek” to prognoza, dopóki nie zagra dość osób.', 'Wybierz województwo'),
        'sv' => array('Tillbaka', 'Topplista för området', 'uppskattning', 'Ditt län', '{n} spelare', 'Inga resultat än. Bli först!', 'Runt dig', 'Du', 'Ett rätt svar till: <b>plats {k}</b>!', 'Du är etta! Fortsätt så.', 'plats {k}', '”Uppskattning” är en prognos tills tillräckligt många har spelat.', 'Välj ditt län'),
        'nb' => array('Tilbake', 'Toppliste for området', 'anslag', 'Ditt fylke', '{n} spillere', 'Ingen resultater ennå. Bli den første!', 'Rundt deg', 'Du', 'Ett riktig svar til: <b>plass {k}</b>!', 'Du er på førsteplass! Fortsett slik.', 'plass {k}', '«Anslag» er en prognose til nok personer har spilt.', 'Velg fylket ditt'),
        'da' => array('Tilbage', 'Topliste for området', 'anslag', 'Din region', '{n} spillere', 'Ingen resultater endnu. Bliv den første!', 'Rundt dig', 'Du', 'Ét rigtigt svar mere: <b>plads {k}</b>!', 'Du er på førsteplads! Fortsæt sådan.', 'plads {k}', '«Anslag» er et skøn, indtil nok personer har spillet.', 'Vælg din region'),
        'tr' => array('Geri', 'Bu ünitenin sıralaması', 'tahmini', 'Senin ilin', '{n} kişi', 'Henüz sonuç yok. İlk sen ol!', 'Çevrendekiler', 'Sen', 'Bir doğru daha: <b>{k}. sıra</b>!', '1. sıradasın! Böyle devam.', '{k}. sıra', '“Tahmini”, yeterli kişi katılana kadar bir öngörüdür.', 'İlini seç'),
        'id' => array('Kembali', 'Peringkat bab ini', 'perkiraan', 'Provinsimu', '{n} pemain', 'Belum ada hasil. Jadilah yang pertama!', 'Di sekitarmu', 'Kamu', 'Satu jawaban benar lagi: <b>peringkat {k}</b>!', 'Kamu peringkat 1! Pertahankan.', 'peringkat {k}', '“Perkiraan” adalah dugaan sampai cukup banyak pemain.', 'Pilih provinsimu'),
        'vi' => array('Quay lại', 'Bảng xếp hạng của bài này', 'ước tính', 'Tỉnh của bạn', '{n} người chơi', 'Chưa có kết quả. Hãy là người đầu tiên!', 'Quanh bạn', 'Bạn', 'Thêm một câu đúng: <b>hạng {k}</b>!', 'Bạn đang hạng 1! Cố giữ nhé.', 'hạng {k}', '“Ước tính” là dự đoán cho đến khi có đủ người chơi.', 'Chọn tỉnh của bạn'),
        'th' => array('ย้อนกลับ', 'อันดับของบทนี้', 'ประมาณการ', 'จังหวัดของคุณ', '{n} คน', 'ยังไม่มีผล มาเป็นคนแรกกัน!', 'รอบตัวคุณ', 'คุณ', 'ตอบถูกอีก 1 ข้อ: <b>อันดับ {k}</b>!', 'คุณอันดับ 1! รักษาไว้นะ', 'อันดับ {k}', '“ประมาณการ” คือค่าคาดการณ์จนกว่าจะมีผู้เล่นมากพอ', 'เลือกจังหวัด'),
        'ko' => array('뒤로', '이 단원의 랭킹', '추정', '우리 지역', '{n}명', '아직 결과가 없어요. 첫 번째가 되어 보세요!', '내 주변', '나', '한 문제만 더 맞히면 <b>{k}위</b>!', '지금 1위! 계속 지켜요.', '{k}위', '‘추정’은 참여 인원이 모일 때까지의 예상치예요.', '지역 선택'),
        'ja' => array('戻る', 'この単元のランキング', '目安', 'あなたの地域', '{n}人', 'まだ結果がありません。最初の1人になろう！', 'あなたのまわり', 'あなた', 'あと1問正解で <b>{k}位</b>！', 'いま1位！ このまま守ろう', '{k}位', '「目安」は、人数がそろうまでの見こみです。', '地域を選ぶ'),
        'zh-TW' => array('返回', '本單元排行榜', '參考值', '你的地區', '{n} 人', '還沒有結果，來當第一個吧！', '你的周圍', '你', '再答對 1 題就是 <b>第 {k} 名</b>！', '目前第 1 名！繼續保持。', '第 {k} 名', '「參考值」是人數足夠前的預估。', '選擇地區'),
        'zh-CN' => array('返回', '本单元排行榜', '参考值', '你的地区', '{n} 人', '还没有结果，来当第一个吧！', '你的周围', '你', '再答对 1 题就是 <b>第 {k} 名</b>！', '目前第 1 名！继续保持。', '第 {k} 名', '“参考值”是人数足够前的预估。', '选择地区'),
    );
    $k = isset($R[$lang]) ? $lang : (isset($R[substr($lang, 0, 2)]) ? substr($lang, 0, 2) : 'en');
    $keys = array('back', 'rkT', 'est', 'mine', 'plays', 'none', 'ladT', 'ladYou', 'ladNx', 'ladTop', 'rank', 'estN', 'pick');
    $o = array_combine($keys, $R[$k]);
    // the word under the big "top N%": top 10% / 30% / 50% / the rest
    $G = array(
        'en' => array('Top class!', 'Amazing!', 'Above average!', 'Room to grow'),
        'ja' => array('トップクラス！', 'すごい！', '平均より上！', 'のびしろたっぷり'),
        'de' => array('Spitzenklasse!', 'Super!', 'Über dem Durchschnitt!', 'Noch viel Luft nach oben'),
        'fr' => array('Au top !', 'Génial !', 'Au-dessus de la moyenne !', 'Belle marge de progrès'),
        'it' => array('Al top!', 'Fantastico!', 'Sopra la media!', 'Tanto spazio per crescere'),
        'es' => array('¡De lo mejor!', '¡Genial!', '¡Por encima de la media!', 'Mucho por crecer'),
        'pt' => array('Entre os melhores!', 'Incrível!', 'Acima da média!', 'Muito espaço para crescer'),
        'nl' => array('Topklasse!', 'Super!', 'Boven het gemiddelde!', 'Nog veel ruimte om te groeien'),
        'pl' => array('Ścisła czołówka!', 'Świetnie!', 'Powyżej średniej!', 'Dużo miejsca na postęp'),
        'sv' => array('Toppklass!', 'Grymt!', 'Över snittet!', 'Mycket kvar att vinna'),
        'nb' => array('Toppklasse!', 'Råsterkt!', 'Over snittet!', 'Mye igjen å vinne'),
        'da' => array('Topklasse!', 'Rigtig stærkt!', 'Over gennemsnittet!', 'Meget at vinde endnu'),
        'tr' => array('Zirvedesin!', 'Harika!', 'Ortalamanın üstünde!', 'Gelişmeye çok açık'),
        'id' => array('Kelas atas!', 'Hebat!', 'Di atas rata-rata!', 'Masih banyak ruang tumbuh'),
        'vi' => array('Top đầu!', 'Tuyệt vời!', 'Trên trung bình!', 'Còn nhiều cơ hội tiến bộ'),
        'th' => array('ระดับท็อป!', 'สุดยอด!', 'สูงกว่าค่าเฉลี่ย!', 'ยังพัฒนาได้อีกเยอะ'),
        'ko' => array('최상위권!', '대단해요!', '평균 이상!', '성장할 여지가 많아요'),
        'zh-TW' => array('頂尖！', '太厲害了！', '高於平均！', '進步空間很大'),
        'zh-CN' => array('顶尖！', '太厉害了！', '高于平均！', '进步空间很大'),
    );
    $g = isset($G[$lang]) ? $lang : (isset($G[substr($lang, 0, 2)]) ? substr($lang, 0, 2) : 'en');
    $o['tags'] = $G[$g];
    return $o;
}

/* question: plain text + blocks (only when there are pictures or tables) */
function app_question($html, &$blocks) {
    $figs = array();
    $html = preg_replace_callback('/<svg\b.*?<\/svg>/s', function ($m) use (&$figs) {
        $figs[] = $m[0];
        return '<i>@@F' . (count($figs) - 1) . '@@</i>';
    }, $html);
    $body = app_dom($html);
    $ctx = array(); $s = '';
    if ($body) foreach ($body->childNodes as $c) $s .= app_walk($c, $ctx);
    $s = html_entity_decode($s, ENT_QUOTES | ENT_HTML5, 'UTF-8');
    $s = preg_replace('/@@F(\d+)@@/', "\x01F$1\x01", $s);
    $blocks = null;
    if (!$figs && !$ctx) return app_clean($s);
    $blocks = array(); $plain = array();
    foreach (preg_split('/\x01([TF]\d+)\x01/', $s, -1, PREG_SPLIT_DELIM_CAPTURE) as $i => $part) {
        if ($i % 2 === 0) {
            $t = app_clean($part);
            if ($t !== '') { $blocks[] = array('t' => $t); $plain[] = $t; }
            continue;
        }
        $k = (int)substr($part, 1);
        if ($part[0] === 'T' && isset($ctx[$k])) {
            $blocks[] = $ctx[$k];
            foreach ($ctx[$k]['tbl'] as $r) $plain[] = implode(' | ', $r);
        } elseif ($part[0] === 'F' && isset($figs[$k])) {
            $w = 0; $h = 0;
            $svg = app_svg($figs[$k], $w, $h);
            $blocks[] = array('fig' => $svg, 'w' => $w, 'h' => $h);
        }
    }
    return implode("\n", $plain);
}

/* ---------------------------------------------------------------- requests */
$a = isset($_GET['a']) ? (string)$_GET['a'] : '';
$lang = isset($_GET['lang']) && preg_match('/^[a-zA-Z-]{2,8}$/', $_GET['lang']) ? $_GET['lang'] : 'en';

try {
    if ($a === 'countries') {
        $subs = array(); $st = array();
        foreach ((array)json_decode((string)@file_get_contents(__DIR__ . '/../inc/us_states.json'), true) as $x) if (isset($x['slug'], $x['state'], $x['st'])) $st[$x['slug']] = $x;
        foreach (qa('SELECT s.country, s.slug, s.name, (SELECT COUNT(*) FROM ws_unit u WHERE u.country=s.country AND u.subject=s.slug) AS n
                     FROM ws_subject s ORDER BY s.sort') as $s) {
            if ((int)$s['n'] <= 0) continue;
            $row = array('s' => $s['slug'], 'name' => $s['name'], 'n' => (int)$s['n'], 'q' => is_exam_subject($s['slug']) ? 1000 : 100);   // q: questions in one unit
            if (isset($st[$s['slug']])) { $row['st'] = $st[$s['slug']]['state']; $row['stc'] = $st[$s['slug']]['st']; }                      // US state tests: the state
            $subs[$s['country']][] = $row;
        }
        // one line for the app's top screen: the official name of the country's curriculum, in its language
        $cur = array(
            'us' => 'Aligned with the Common Core State Standards and NGSS',
            'us-tx' => 'Aligned with the Texas Essential Knowledge and Skills (TEKS)',
            'uk' => 'Follows the National Curriculum in England',
            'ie' => 'Follows the NCCA curriculum (Primary, Junior Cycle and Leaving Certificate)',
            'au' => 'Follows the Australian Curriculum',
            'nz' => 'Follows the New Zealand Curriculum and NCEA',
            'my' => 'Follows the Malaysian KSSR and KSSM curriculum',
            'ca-on' => 'Follows the Ontario Curriculum',
            'ca-bc' => 'Follows BC’s Curriculum',
            'ca-ab' => 'Follows the Alberta Curriculum',
            'sg' => 'Follows the MOE syllabuses',
            'in' => 'Follows the CBSE syllabus and NCERT textbooks',
            'ng' => 'Follows the NERDC curriculum',
            'ph' => 'Follows the DepEd MATATAG Curriculum',
            'za' => 'Follows CAPS (Curriculum and Assessment Policy Statement)',
            'de' => 'Nach den Bildungsstandards der KMK',
            'ch' => 'Nach dem Lehrplan 21',
            'at' => 'Nach den österreichischen Lehrplänen',
            'fr' => 'Conforme aux programmes de l’Éducation nationale',
            'be-fr' => 'Conforme aux référentiels de la Fédération Wallonie-Bruxelles',
            'be-vl' => 'Volgens de Vlaamse eindtermen en minimumdoelen',
            'nl' => 'Volgens de kerndoelen (SLO)',
            'it' => 'Secondo le Indicazioni nazionali',
            'es' => 'Según la LOMLOE',
            'ar' => 'Según los NAP (Núcleos de Aprendizajes Prioritarios)',
            'mx' => 'Según la Nueva Escuela Mexicana (SEP)',
            'br' => 'De acordo com a BNCC',
            'pl' => 'Zgodnie z podstawą programową',
            'se' => 'Enligt Lgr22',
            'no' => 'Etter den norske læreplanen LK20',
            'dk' => 'Efter folkeskolens fagplaner og stx-læreplanerne',
            'tr' => 'Türkiye Yüzyılı Maarif Modeli’ne uygun',
            'id' => 'Sesuai Kurikulum Merdeka',
            'vn' => 'Theo Chương trình GDPT 2018',
            'th' => 'ตามหลักสูตรแกนกลางการศึกษาขั้นพื้นฐาน',
            'kr' => '2022 개정 교육과정에 맞춰 공부해요',
            'cn' => '按照义务教育课程标准学习',
            'tw' => '依照十二年國教課綱（108課綱）學習',
            'jp' => '学習指導要領にそって学べる',
        );
        // short name of the curriculum for the app's badge
        $cs = array(
            'us' => 'Common Core · NGSS',
            'us-tx' => 'TEKS',
            'uk' => 'National Curriculum',
            'ie' => 'NCCA curriculum',
            'au' => 'Australian Curriculum',
            'nz' => 'NZ Curriculum · NCEA',
            'my' => 'KSSR · KSSM',
            'ca-on' => 'Ontario Curriculum',
            'ca-bc' => 'BC’s Curriculum',
            'ca-ab' => 'Alberta Curriculum',
            'sg' => 'MOE syllabus',
            'in' => 'CBSE · NCERT',
            'ng' => 'NERDC',
            'ph' => 'DepEd MATATAG',
            'za' => 'CAPS',
            'de' => 'Bildungsstandards (KMK)',
            'ch' => 'Lehrplan 21',
            'at' => 'Österreichische Lehrpläne',
            'fr' => 'Programmes officiels',
            'be-fr' => 'Référentiels FWB',
            'be-vl' => 'Vlaamse eindtermen',
            'nl' => 'Kerndoelen (SLO)',
            'it' => 'Indicazioni nazionali',
            'es' => 'LOMLOE',
            'ar' => 'NAP',
            'mx' => 'Nueva Escuela Mexicana',
            'br' => 'BNCC',
            'pl' => 'Podstawa programowa',
            'se' => 'Lgr22',
            'no' => 'LK20',
            'dk' => 'Fagplaner',
            'tr' => 'Maarif Modeli',
            'id' => 'Kurikulum Merdeka',
            'vn' => 'GDPT 2018',
            'th' => 'หลักสูตรแกนกลางฯ',
            'kr' => '2022 개정 교육과정',
            'cn' => '课程标准（2022年版）',
            'tw' => '108課綱',
            'jp' => '学習指導要領',
        );
        $out = array();
        foreach (qa('SELECT code, name, lang, standard FROM ws_country ORDER BY sort') as $c) {
            if (empty($subs[$c['code']])) continue;
            $out[] = array('c' => $c['code'], 'name' => $c['name'], 'lang' => $c['lang'],
                           'cur' => isset($cur[$c['code']]) ? $cur[$c['code']] : (string)$c['standard'],
                           'cs' => isset($cs[$c['code']]) ? $cs[$c['code']] : '',
                           'subjects' => $subs[$c['code']]);
        }
        app_out(array('countries' => $out), 3600);
    }

    if ($a === 'list') {
        $c = isset($_GET['c']) ? (string)$_GET['c'] : ''; $s = isset($_GET['s']) ? (string)$_GET['s'] : '';
        if (!preg_match('/^[a-z-]{2,8}$/', $c) || !preg_match('/^[a-z0-9-]{2,40}$/', $s)) app_fail('c/s');
        $ids = app_ids();
        $units = array();
        foreach (qa('SELECT grade, slug, short_title, title, domain, updated FROM ws_unit WHERE country=? AND subject=? ORDER BY sort', array($c, $s)) as $u) {
            $p = $c . '/' . $s . '/' . $u['grade'] . '/' . $u['slug'];
            if (!isset($ids[$p])) continue;                        // a new unit gets its number with tools/build_app_ids.py
            $units[$u['grade']][] = array('id' => $ids[$p], 'slug' => $u['slug'],
                't' => $u['short_title'] !== '' ? $u['short_title'] : $u['title'], 'd' => $u['domain'], 'up' => (string)$u['updated']);
        }
        $grades = array();
        foreach (qa('SELECT slug, name FROM ws_grade WHERE country=? AND subject=? ORDER BY sort', array($c, $s)) as $g) {
            if (!empty($units[$g['slug']])) $grades[] = array('g' => $g['slug'], 'name' => $g['name'], 'units' => $units[$g['slug']]);
        }
        if (!$grades) app_fail('not found', 404);
        $out = array('c' => $c, 's' => $s, 'grades' => $grades);
        // Japan: 日本史探究・世界史探究 stay on 英語漬け.com (the app opens these pages as before)
        if ($c === 'jp' && $s === 'social') $out['links'] = array(
            array('name' => '日本史探究', 'url' => 'https://www.eigo-duke.com/shakai/nihonshi/'),
            array('name' => '世界史探究', 'url' => 'https://www.eigo-duke.com/shakai/sekaishi/'));
        app_out($out, 3600);
    }

    if ($a === 'unit') {
        $p = isset($_GET['p']) ? trim((string)$_GET['p'], '/') : '';
        if (!preg_match('#^([a-z-]{2,8})/([a-z0-9-]{2,40})/([a-z0-9-]{1,40})/([a-z0-9-]{1,80})$#', $p, $m)) app_fail('p');
        $ids = app_ids();
        if (!isset($ids[$p])) app_fail('not found', 404);
        $u = q1('SELECT title, short_title, key_big, key_sub, sets_json, updated FROM ws_unit WHERE country=? AND subject=? AND grade=? AND slug=?',
                array($m[1], $m[2], $m[3], $m[4]));
        if (!$u) app_fail('not found', 404);
        $sets = sets_of($u['sets_json']);
        $items = array(); $titles = array(); $no = 0;
        foreach ((array)$sets as $st) {
            $titles[] = isset($st['title']) ? $st['title'] : '';
            foreach ((array)(isset($st['items']) ? $st['items'] : array()) as $it) {
                $no++;
                if (!isset($it['q'], $it['c'], $it['a']) || !is_array($it['c']) || !isset($it['c'][$it['a']])) continue;
                $blocks = null;
                $q = app_question($it['q'], $blocks);
                $ch = array(); $seen = array();
                foreach ($it['c'] as $ci => $c) {
                    $t = app_text($c);
                    $k = preg_replace('/\s+/u', ' ', $t);
                    if ($t === '' || isset($seen[$k])) { $ch = null; break; }   // same text after conversion: the app could not tell them apart
                    $seen[$k] = 1;
                    $ch[$ci] = $t;
                }
                if (!$ch || ($q === '' && !$blocks)) continue;
                $ans = array(array('dat' => $ch[$it['a']]));       // the bunpo screens expect the correct answer first
                foreach ($ch as $ci => $t) if ($ci !== $it['a']) $ans[] = array('dat' => $t);
                $row = array('no' => $no - 1, 'question' => $q, 'answer' => $ans,
                             'description' => app_text(isset($it['e']) ? $it['e'] : ''));
                if ($blocks) $row['blocks'] = $blocks;
                $items[] = $row;
            }
        }
        app_out(array('id' => $ids[$p], 'p' => $p, 't' => $u['short_title'] !== '' ? $u['short_title'] : $u['title'],
                      'title' => $u['title'], 'kb' => (string)$u['key_big'], 'ks' => (string)$u['key_sub'],
                      'up' => (string)$u['updated'], 'sets' => $titles, 'items' => $items), 86400);
    }

    if ($a === 'ui') {
        T(array($lang));
        $x = array(
            'en' => array('Math, science and English', 'Loading…', 'Could not download. Check your connection and try again.', 'Try again', 'Country'),
            'de' => array('Mathe, Naturwissenschaften und Englisch', 'Wird geladen …', 'Laden fehlgeschlagen. Prüfe die Verbindung und versuche es noch einmal.', 'Noch einmal', 'Land'),
            'fr' => array('Maths, sciences et anglais', 'Chargement…', 'Téléchargement impossible. Vérifie ta connexion et réessaie.', 'Réessayer', 'Pays'),
            'it' => array('Matematica, scienze e inglese', 'Caricamento…', 'Download non riuscito. Controlla la connessione e riprova.', 'Riprova', 'Paese'),
            'es' => array('Matemáticas, ciencias e inglés', 'Cargando…', 'No se pudo descargar. Revisa tu conexión e inténtalo de nuevo.', 'Reintentar', 'País'),
            'es-AR' => array('Matemática, ciencias e inglés', 'Cargando…', 'No se pudo descargar. Revisá tu conexión y probá de nuevo.', 'Reintentar', 'País'),
            'pt-BR' => array('Matemática, ciências e inglês', 'Carregando…', 'Não foi possível baixar. Verifique sua conexão e tente de novo.', 'Tentar de novo', 'País'),
            'nl' => array('Rekenen, natuur en Engels', 'Laden…', 'Downloaden mislukt. Controleer je verbinding en probeer het opnieuw.', 'Opnieuw', 'Land'),
            'pl' => array('Matematyka, przyroda i angielski', 'Ładowanie…', 'Nie udało się pobrać. Sprawdź połączenie i spróbuj ponownie.', 'Spróbuj ponownie', 'Kraj'),
            'sv' => array('Matematik, NO och engelska', 'Laddar …', 'Det gick inte att ladda ner. Kontrollera anslutningen och försök igen.', 'Försök igen', 'Land'),
            'nb' => array('Matematikk, naturfag og engelsk', 'Laster …', 'Nedlastingen mislyktes. Sjekk tilkoblingen og prøv igjen.', 'Prøv igjen', 'Land'),
            'da' => array('Matematik, naturfag og engelsk', 'Indlæser …', 'Downloaden mislykkedes. Tjek forbindelsen og prøv igen.', 'Prøv igen', 'Land'),
            'tr' => array('Matematik, fen ve İngilizce', 'Yükleniyor…', 'İndirilemedi. Bağlantını kontrol edip tekrar dene.', 'Tekrar dene', 'Ülke'),
            'id' => array('Matematika, IPA, dan Bahasa Inggris', 'Memuat…', 'Gagal mengunduh. Periksa koneksi lalu coba lagi.', 'Coba lagi', 'Negara'),
            'vi' => array('Toán, Khoa học và Tiếng Anh', 'Đang tải…', 'Không tải được. Hãy kiểm tra kết nối và thử lại.', 'Thử lại', 'Quốc gia'),
            'th' => array('คณิตศาสตร์ วิทยาศาสตร์ และภาษาอังกฤษ', 'กำลังโหลด…', 'ดาวน์โหลดไม่สำเร็จ ตรวจสอบการเชื่อมต่อแล้วลองอีกครั้ง', 'ลองอีกครั้ง', 'ประเทศ'),
            'ko' => array('수학 · 과학 · 영어', '불러오는 중…', '내려받지 못했어요. 연결을 확인하고 다시 시도해 주세요.', '다시 시도', '나라'),
            'ja' => array('算数・数学', '読みこみ中…', 'ダウンロードできませんでした。通信を確認して、もう一度ためしてください。', 'もう一度', '国'),
            'zh-TW' => array('數學、自然與英語', '載入中…', '無法下載。請檢查網路後再試一次。', '再試一次', '國家／地區'),
            'zh-CN' => array('数学、科学与英语', '加载中…', '无法下载。请检查网络后再试一次。', '再试一次', '国家／地区'),
        );
        $k = isset($x[$lang]) ? $lang : (isset($x[substr($lang, 0, 2)]) ? substr($lang, 0, 2) : 'en');
        $own = $x[$k];
        app_out(array('lang' => $lang, 'title' => $own[0], 'loading' => $own[1], 'fail' => $own[2], 'retry' => $own[3],
                      'country' => $own[4], 'subject' => T('pick_subject'), 'grade' => T('pick_grade'),
                      'questions' => T('questions'), 'key' => T('points'), 'quiz100' => T('quiz100'), 'quiz_lead' => T('quiz_lead'),
                      'your_score' => T('your_score'), 'mix_title' => T('mix_title'), 'mix_sets' => T('mix_sets'), 'quiz_lead10' => T('quiz_lead10'), 'q' => app_quiz_text($lang), 'rk' => app_rank_text($lang)), 86400);
    }
} catch (PDOException $e) {
    app_fail('db', 503);
}
app_fail('a');
