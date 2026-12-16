<?php
/* Quiz together rankings: class accuracy by country and by state / province (/worksheets/ranking/)
   ?lang=de|fr|it|es|es-MX|pt-BR|zh-TW|zh-CN|ko|id|tr|sv|vi shows the page in that language (the quiz links here in the page language).
   The page is drawn by one shared file on eigo-duke.com: /common/js/mq-rank.js (data: api/mq.php?a=rank)
   Subjects (?sub=math|science), fields (?fd=fractions, inc/fields.php) and grades (?g=uk/science/year-10) come from the catalog in the DB (ws_subject / ws_grade).
   Areas with few players show an "estimate" (inc/mq-est.json, read by api/mq.php) until real numbers are in. */
$RK = array(
    'en' => array('Quiz Rankings: Accuracy by Country and State',
        'See how players in your state, province or country score on our quizzes. Play on your own or together with your class and help your area climb the ranking.',
        'Quiz Together lets a class answer the same quiz on their phones. Tap the small QR code on any quiz, choose your country and area on the waiting screen, and your class\'s accuracy counts toward your area\'s ranking. Only each player\'s first game counts, and names are never saved. An area\'s accuracy appears after enough players join.'),
    'de' => array('Quiz-Rangliste: Trefferquote nach Land und Bundesland',
        'So gut schneiden Spieler in deinem Bundesland und Land bei unseren Quiz ab. Spiel allein oder mit deiner Klasse und bring deine Region nach oben.',
        'Mit „Gemeinsam quizzen“ löst eine Klasse dasselbe Quiz auf dem Handy. Tippe bei einem Quiz auf den kleinen QR-Code, wähle auf dem Startbildschirm Land und Region – dann zählt die Trefferquote eurer Klasse für die Rangliste eurer Region. Gezählt wird nur das erste Spiel jedes Spielers, Namen werden nie gespeichert. Die Trefferquote einer Region erscheint, sobald genug Spieler mitgemacht haben.'),
    'fr' => array('Classement des quiz : taux de réussite par pays et par région',
        'Découvre le taux de réussite des joueurs de ta région et de ton pays à nos quiz. Joue seul ou en classe et fais grimper ta région.',
        '« Quiz ensemble » permet à une classe de répondre au même quiz sur téléphone. Appuie sur le petit QR code d’un quiz, choisis le pays et la région sur l’écran d’attente : le taux de réussite de la classe compte pour le classement de ta région. Seule la première partie de chaque joueur compte et les prénoms ne sont jamais enregistrés. Le taux d’une région s’affiche quand assez de joueurs ont participé.'),
    'it' => array('Classifica dei quiz: risposte giuste per paese e regione',
        'Scopri come vanno i giocatori della tua regione e del tuo paese nei nostri quiz. Gioca da solo o con la classe e fai salire la tua regione.',
        '«Quiz insieme» permette a una classe di rispondere allo stesso quiz con il telefono. Tocca il piccolo codice QR di un quiz e scegli paese e regione nella schermata di attesa: la percentuale di risposte giuste della classe conta per la classifica della tua regione. Conta solo la prima partita di ogni partecipante e i nomi non vengono mai salvati. La percentuale di una regione compare quando hanno partecipato abbastanza persone.'),
    'es' => array('Clasificación de los quiz: aciertos por país y región',
        'Mira cómo les va a los jugadores de tu región y de tu país en nuestros quiz. Juega solo o con tu clase y haz que tu región suba.',
        '«Quiz en grupo» permite que una clase responda el mismo quiz en el teléfono. Toca el pequeño código QR de un quiz y elige el país y la región en la pantalla de espera: el porcentaje de aciertos de la clase cuenta para la clasificación de tu región. Solo cuenta la primera partida de cada jugador y los nombres nunca se guardan. El porcentaje de una región aparece cuando han jugado suficientes personas.'),
    'pt-BR' => array('Ranking dos quizzes: acertos por país e estado',
        'Veja como os jogadores do seu estado e do seu país vão nos nossos quizzes. Jogue sozinho ou com a turma e faça sua região subir no ranking.',
        'O “Quiz em grupo” deixa uma turma responder o mesmo quiz no celular. Toque no pequeno QR code de um quiz e escolha o país e a região na tela de espera: a porcentagem de acertos da turma conta para o ranking da sua região. Só conta a primeira partida de cada jogador e os nomes nunca são salvos. A porcentagem de uma região aparece quando jogadores suficientes tiverem participado.'),
    'ko' => array('퀴즈 랭킹: 나라·시도별 정답률',
        '우리 시도와 나라의 참가자들이 퀴즈를 얼마나 맞혔는지 확인해 보세요. 혼자서도, 반 친구들과 함께도 풀고 우리 지역의 순위를 올려요.',
        '‘다 함께 퀴즈’는 반 전체가 휴대폰으로 같은 퀴즈를 푸는 기능이에요. 퀴즈 오른쪽 위의 작은 QR 코드를 누르고, 대기 화면에서 나라와 시도를 고르면 반의 정답률이 우리 지역 랭킹에 들어가요. 한 사람당 첫 번째 결과만 세고, 이름은 저장하지 않아요. 참여 인원이 충분히 모이면 그 지역의 정답률이 표시돼요.'),
    'zh-CN' => array('测验排行榜：各国家和省份的答对率',
        '看看你所在的省份和国家的参加者在测验中的答对率。自己作答或全班一起作答，都能让你们省份的排名往上冲。',
        '“一起来答题”可以让全班用手机回答同一组题目。点题目右上角的小二维码，在等待页面选择国家和省份，全班的答对率就会计入所在省份的排行榜。每个人只计算第一次的成绩，不会保存名字。参加人数足够多之后，才会显示该省份的答对率。'),
    'zh-TW' => array('測驗排行榜：各國與各地區的答對率',
        '看看你所在的縣市和國家的參加者在測驗中的答對率。自己作答或全班一起作答，都能讓你們的地區排名往上衝。',
        '「一起來答題」可以讓全班用手機回答同一份題目。點題目右上角的小 QR 碼，在等待畫面選擇國家和地區，全班的答對率就會計入所在地區的排行榜。每個人只計算第一次的成績，不會保存名字。參加人數夠多之後，才會顯示該地區的答對率。'),
    'id' => array('Peringkat Kuis: Persentase Benar per Negara dan Provinsi',
        'Lihat seberapa baik para pemain di provinsi dan negaramu dalam kuis kami. Kerjakan sendiri atau bersama teman sekelas dan bantu daerahmu naik peringkat.',
        'Dengan Kuis Bersama, satu kelas menjawab kuis yang sama di ponsel. Ketuk kode QR kecil pada kuis, lalu pilih negara dan provinsi di layar tunggu. Persentase jawaban benar kelasmu akan dihitung untuk peringkat daerahmu. Hanya permainan pertama setiap pemain yang dihitung, dan nama tidak pernah disimpan. Persentase suatu daerah muncul setelah cukup banyak pemain ikut.'),
    'tr' => array('Quiz Sıralaması: Ülkelere ve İllere Göre Başarı Oranı',
        'İlindeki ve ülkendeki oyuncuların testlerimizde ne kadar başarılı olduğunu gör. Tek başına ya da sınıfınla çöz, bölgeni sıralamada yukarı taşı.',
        'Birlikte Quiz ile bütün sınıf aynı testi telefondan çözer. Bir testin küçük QR koduna dokun, bekleme ekranında ülkeni ve ilini seç. Sınıfının doğru cevap oranı bölgenin sıralamasına eklenir. Her oyuncunun yalnızca ilk oyunu sayılır ve isimler asla kaydedilmez. Bir bölgenin oranı, yeterince oyuncu katıldıktan sonra görünür.'),
    'sv' => array('Quizranking: andel rätt per land och län',
        'Se hur spelarna i ditt län och ditt land klarar sig i våra quiz. Spela själv eller med klassen och hjälp ditt område att klättra i rankingen.',
        'Med Quiz tillsammans svarar hela klassen på samma quiz i mobilen. Tryck på den lilla QR-koden på ett quiz och välj land och län på väntskärmen, så räknas klassens andel rätt med i ert områdes ranking. Bara varje spelares första omgång räknas, och namn sparas aldrig. Ett områdes andel rätt visas när tillräckligt många spelare har varit med.'),
    'pl' => array('Ranking quizów: odsetek dobrych odpowiedzi według krajów i województw',
        'Zobacz, jak radzą sobie uczestnicy z twojego województwa i kraju. Graj sam albo z klasą i pomóż swojemu regionowi awansować w rankingu.',
        'W quizie dla całej klasy wszyscy odpowiadają na te same pytania na telefonach. Kliknij mały kod QR przy quizie i wybierz kraj oraz województwo na ekranie oczekiwania, a wynik klasy wliczy się do rankingu waszego regionu. Liczy się tylko pierwsza gra każdego uczestnika, a imiona nigdy nie są zapisywane. Odsetek dobrych odpowiedzi regionu pojawia się, gdy zagra wystarczająco dużo osób.'),
    'nl' => array('Quizranglijst: percentage goed per land en provincie',
        'Bekijk hoe goed de spelers uit jouw provincie en jouw land het doen in onze quizzen. Speel alleen of met de klas en help je provincie omhoog.',
        'Met Samen quizzen beantwoordt de hele klas dezelfde quiz op de telefoon. Tik op de kleine QR-code van een quiz en kies op het wachtscherm je land en provincie: het percentage goed van de klas telt mee voor de ranglijst van jullie provincie. Alleen het eerste spel van elke speler telt en namen worden nooit bewaard. Het percentage van een provincie verschijnt als er genoeg spelers hebben meegedaan.'),
    'vi' => array('Bảng xếp hạng: tỉ lệ đúng theo nước và tỉnh, thành phố',
        'Xem người chơi ở tỉnh, thành phố và đất nước của bạn làm bài đúng đến đâu. Tự làm một mình hoặc cùng cả lớp, và giúp nơi bạn sống lên hạng.',
        'Với «Cùng làm bài», cả lớp làm cùng một bài trên điện thoại. Bấm vào mã QR nhỏ trên bài, chọn nước và tỉnh, thành phố ở màn hình chờ: tỉ lệ đúng của lớp sẽ được tính vào bảng xếp hạng của nơi đó. Chỉ lần chơi đầu tiên của mỗi người được tính, và tên không bao giờ được lưu lại. Tỉ lệ đúng của một nơi sẽ hiện ra khi có đủ người chơi.'),
);
$lang = isset($_GET['lang']) && is_string($_GET['lang']) ? $_GET['lang'] : 'en';
if ($lang === 'es-MX' || $lang === 'es-AR') $tx = $RK['es'];
elseif (isset($RK[$lang])) $tx = $RK[$lang];
else { $lang = 'en'; $tx = $RK['en']; }
require_once __DIR__ . '/../inc/rank_text.php';
T(array(($lang === 'es-MX' || $lang === 'es-AR') ? 'es' : $lang));                 // header and footer words
page_head(array(
    'lang' => $lang,
    'title' => $tx[0] . ' | ' . SITE_NAME,
    'desc' => $tx[1],
    'canonical' => 'ranking/' . ($lang === 'en' ? '' : '?lang=' . $lang),
    'alternates' => rank_alternates(),
));
site_header(array());
// subjects for the ranking: math (every math slug) and science, with the grade names for the grade menu
require_once __DIR__ . '/../inc/fields.php';
$RK_SUB = array('math' => array(), 'science' => array(), 'computing' => array());
$RK_GR = array();
foreach (qa('SELECT g.country, g.subject, g.slug, g.name, c.name AS cname FROM ws_grade g '
          . 'JOIN ws_country c ON c.code = g.country ORDER BY c.sort, g.subject, g.sort') as $x) {
    $grp = subject_group($x['subject']);
    if ($grp === '') continue;
    $RK_SUB[$grp][$x['subject']] = 1;
    $RK_GR[$x['country'] . '/' . $x['subject'] . '/' . $x['slug']] = $x['cname'] . ' · ' . $x['name'];
}
$rk_subs = array();
$RK_CS = array('en' => 'Computing', 'zh-TW' => '資訊', 'zh-CN' => '信息技术', 'ko' => '정보', 'id' => 'Informatika', 'tr' => 'Bilişim', 'sv' => 'Programmering och datavetenskap',
               'de' => 'Informatik', 'fr' => 'Informatique', 'it' => 'Informatica', 'es' => 'Informática', 'es-MX' => 'Informática', 'es-AR' => 'Informática', 'pt-BR' => 'Computação',
               'vi' => 'Tin học', 'nl' => 'Informatica', 'pl' => 'Informatyka', 'ja' => '情報');
foreach ($RK_SUB as $k => $v) if ($v) $rk_subs[] = $k === 'computing' ? array('k' => $k, 's' => array_keys($v), 'n' => isset($RK_CS[$lang]) ? $RK_CS[$lang] : $RK_CS['en']) : array('k' => $k, 's' => array_keys($v));
// fields (fractions, ratios, …) to compare countries: inc/fields.php
$rk_fu = field_ui($lang);
$rk_js = JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES | JSON_HEX_TAG | JSON_HEX_AMP;
// words for the boxes around the ranking (inc/rank_text.php) and the subjects of the reader's country for the "play a quiz" box
require_once __DIR__ . '/../inc/rank_text.php';
$rx = rank_text(($lang === 'es-MX' || $lang === 'es-AR') ? 'es' : $lang);
$RK_CC = array('en' => 'us', 'de' => 'de', 'fr' => 'fr', 'it' => 'it', 'es' => 'es', 'es-MX' => 'mx', 'es-AR' => 'ar', 'pt-BR' => 'br', 'ko' => 'kr',
               'zh-CN' => 'cn', 'zh-TW' => 'tw', 'id' => 'id', 'tr' => 'tr', 'sv' => 'se', 'pl' => 'pl', 'nl' => 'nl', 'vi' => 'vn');
$rk_go = qa('SELECT slug, name FROM ws_subject WHERE country=? ORDER BY sort, name', array($RK_CC[$lang]));
?>
<svg width="0" height="0" style="position:absolute" aria-hidden="true">
  <symbol id="i-pen" viewBox="0 0 24 24"><path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.5 6.5l4 4"/></symbol>
  <symbol id="i-pin" viewBox="0 0 24 24"><path d="M12 21s-7-6.2-7-11.5a7 7 0 0114 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></symbol>
  <symbol id="i-bar" viewBox="0 0 24 24"><path d="M5 20V12M12 20V5M19 20v-5"/><path d="M3 20h18"/></symbol>
  <symbol id="i-arr" viewBox="0 0 24 24"><path d="M9 5l7 7-7 7"/></symbol>
  <symbol id="i-target" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.2"/></symbol>
  <symbol id="i-qr" viewBox="0 0 24 24"><rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><path d="M14 14h3v3M21 14v.01M14 21h7v-4"/></symbol>
  <symbol id="i-user" viewBox="0 0 24 24"><circle cx="12" cy="8" r="4"/><path d="M4 21c1-4.5 4.5-6.5 8-6.5s7 2 8 6.5"/></symbol>
  <symbol id="i-lock" viewBox="0 0 24 24"><rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 018 0v3"/></symbol>
  <symbol id="i-people" viewBox="0 0 24 24"><circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c.8-3.8 3.5-5.5 6.5-5.5s5.7 1.7 6.5 5.5"/><path d="M16 4.6a3.5 3.5 0 010 6.8M18 14.8c2 .6 3.2 2.3 3.6 5.2"/></symbol>
</svg>
<main class="rk-wrap">
<div id="mq-rank-app"></div>
<div class="rk-start" id="rk-start" hidden>
  <p class="t"><svg class="ico"><use href="#i-target"/></svg><?= h($rx['st']) ?></p>
  <ol class="rk-steps">
    <li><svg class="ico"><use href="#i-pen"/></svg><?= h($rx['s'][0]) ?></li>
    <li class="ar" aria-hidden="true"><svg class="ico"><use href="#i-arr"/></svg></li>
    <li><svg class="ico"><use href="#i-pin"/></svg><?= h($rx['s'][1]) ?></li>
    <li class="ar" aria-hidden="true"><svg class="ico"><use href="#i-arr"/></svg></li>
    <li><svg class="ico"><use href="#i-bar"/></svg><?= h($rx['s'][2]) ?></li>
  </ol>
  <div class="rk-go">
<?php foreach ($rk_go as $x) { ?>    <a href="<?= h(url($RK_CC[$lang] . '/' . $x['slug'] . '/')) ?>"><?= h($x['name']) ?></a>
<?php } ?>    <a class="sub" href="<?= h(home_link()) ?>"><?= h($rx['all']) ?></a>
  </div>
</div>
<section class="rk-about">
  <h2><?= h($rx['ah']) ?></h2>
  <ul>
<?php foreach (array('i-user', 'i-qr', 'i-people', 'i-lock') as $i => $ic) { ?>    <li><svg class="ico"><use href="#<?= $ic ?>"/></svg><span><?= $rx['a'][$i] ?></span></li>
<?php } ?>  </ul>
  <dl>
<?php foreach ($rx['q'] as $x) { ?>    <dt><?= h($x[0]) ?></dt>
    <dd><?= h($x[1]) ?></dd>
<?php } ?>  </dl>
</section>
</main>
<style>
.rk-wrap{padding:12px 14px 28px;max-width:900px;margin:0 auto}
.rk-wrap .ico{width:1em;height:1em;flex:none;fill:none;stroke:currentColor;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round}
#mq-rank-app .mqr{margin-bottom:24px}
#mq-rank-app .mqr-hero{display:flex;align-items:center;justify-content:center;gap:8px;border-radius:14px;padding:7px 14px;text-align:left}
#mq-rank-app .mqr-hero:before{display:none}
#mq-rank-app .mqr-trophy{width:28px;height:28px;margin:0;flex:none}
#mq-rank-app .mqr-hero h1{font-size:19px;line-height:28px}
#mq-rank-app .mqr-pos .pick+.mine{display:none}
#mq-rank-app .mqr-pos .pick{margin-bottom:16px}
#mq-rank-app .mqr-pos .rk-top1+ol,#mq-rank-app .mqr-pos .mqr-lad+ol{margin-top:16px}
#mq-rank-app .mqr-area{margin:8px 0 10px}
#mq-rank-app .mqr-ctl{margin:8px 0 4px;gap:8px}
#mq-rank-app .mqr-tabs button{padding:7px 6px}
#mq-rank-app .mqr-subs{flex-wrap:nowrap;overflow-x:auto;gap:6px;padding:2px 2px 6px;scrollbar-width:thin;-webkit-overflow-scrolling:touch;mask-image:linear-gradient(90deg,#000 88%,transparent);-webkit-mask-image:linear-gradient(90deg,#000 88%,transparent)}
#mq-rank-app .mqr-subs button{flex:none;padding:4px 13px;font-size:14px;white-space:nowrap}
#mq-rank-app .mqr-sels label{flex:1 1 150px;font-size:12px}
#mq-rank-app .mqr-sels select{font-size:15px;padding:6px 8px;border-radius:10px}
#mq-rank-app .mqr-chips{gap:6px;justify-content:flex-start}
#mq-rank-app .mqr-chips span{gap:0;background:#f3f1ec;border-radius:999px;padding:2px}
#mq-rank-app .mqr-chips button{border:0;background:transparent;padding:4px 11px;font-size:13px}
#mq-rank-app .mqr-chips button[aria-pressed=true]{background:#fff;color:#006633;box-shadow:0 1px 3px rgba(0,0,0,.15)}
#mq-rank-app .mqr-pos:has(>.none:only-child){display:none}
.rk-start{margin:10px 0 2px;border:2px solid #f2c94c;background:#fffbea;border-radius:14px;padding:10px 12px}
.rk-start .t{display:flex;align-items:center;gap:8px;margin:0;font-size:15px;font-weight:800;color:#5a3d00;line-height:1.5}
.rk-start .t .ico{width:26px;height:26px;color:#c98a00}
.rk-steps{list-style:none;display:flex;align-items:center;gap:4px;margin:8px 0 8px;padding:0;font-size:12px;font-weight:800;color:#5b5249}
.rk-steps li{flex:1;display:flex;flex-direction:column;align-items:center;gap:2px;text-align:center;line-height:1.3}
.rk-steps li .ico{width:22px;height:22px;color:#006633}
.rk-steps li.ar{flex:none}.rk-steps li.ar .ico{width:14px;height:14px;color:#b8ad9c}
.rk-go{display:flex;flex-wrap:wrap;gap:5px;justify-content:center}
.rk-go a{display:inline-flex;align-items:center;gap:3px;padding:4px 12px;border-radius:999px;background:#006633;color:#fff;font-size:13px;font-weight:800;text-decoration:none}
.rk-go a.sub{background:#fff;color:#006633;border:2px solid #006633;padding:2px 8px}
.rk-go a .ico{width:15px;height:15px}
.rk-about{max-width:860px;margin:0 auto;border-top:1px solid #e4ded3;padding-top:14px;color:#5b5249}
.rk-about h2{font-size:16px;margin:0 0 8px;color:#33443a}
.rk-about ul{list-style:none;margin:0;padding:0;display:grid;gap:8px}
.rk-about li{display:flex;gap:8px;font-size:13px;line-height:1.8}
.rk-about li .ico{width:18px;height:18px;margin-top:3px;color:#006633}
.rk-about b{color:#33443a}
.rk-about dl{margin:12px 0 0;font-size:13px;line-height:1.8}
.rk-about dt{font-weight:800;color:#33443a;margin-top:6px}
.rk-about dd{margin:0}
.rk-top1{text-align:center;margin:4px 0 6px}
.rk-top1 .a{margin:0;font-size:15px;font-weight:800;color:#6b4e00}
.rk-top1 .bg{margin:2px 0 0;line-height:1;font-weight:900;color:#d35400;display:flex;align-items:baseline;justify-content:center;gap:4px}
.rk-top1 .bg span{font-size:22px;color:#6b4e00}
.rk-top1 .bg b{font-size:72px;letter-spacing:-.02em;background:linear-gradient(180deg,#f7b733 0%,#e8590c 70%,#c2410c 100%);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 2px 0 rgba(120,60,0,.18));display:inline-block;animation:rkPop .6s cubic-bezier(.34,1.56,.64,1) .15s both}
.rk-top1 .bg small{font-size:34px;color:#e8590c}
.rk-top1 .tag{display:inline-block;margin:6px 0 0;padding:3px 14px;border-radius:999px;font-size:14px;font-weight:900;color:#fff;background:linear-gradient(135deg,#f2a516,#d35400);box-shadow:0 2px 0 #9a3a00;animation:rkPop .5s cubic-bezier(.34,1.56,.64,1) 1.1s both}
.rk-top1 .tag.t2{background:linear-gradient(135deg,#2fa36b,#006633);box-shadow:0 2px 0 #004422}
.rk-top1 .tag.t3{background:linear-gradient(135deg,#5b8def,#2f5fc4);box-shadow:0 2px 0 #1f3f86}
.rk-top1 .sub{margin:6px 0 0;font-size:13px;font-weight:700;color:#7a7168}
.rk-top1 .sub b{color:#41382f}
.rk-g{max-width:340px;margin:40px auto 2px}
.rk-gb{position:relative;height:14px;border-radius:7px;background:#ece7de}
.rk-gb i{position:absolute;left:0;top:0;bottom:0;width:calc(var(--p) * 1%);border-radius:7px;background:linear-gradient(90deg,#f7d774,#f2a516 60%,#e8590c);animation:rkFill 1.2s cubic-bezier(.2,.8,.2,1) .3s both}
.rk-pin{position:absolute;top:-30px;left:calc(var(--p) * 1%);z-index:1;transform:translateX(-50%);display:flex;flex-direction:column;align-items:center;animation:rkPin 1.2s cubic-bezier(.2,.8,.2,1) .3s both}
.rk-pin em{font-style:normal;font-size:11px;font-weight:900;color:#fff;background:#d35400;border-radius:6px;padding:1px 6px;white-space:nowrap}
.rk-pin:after{content:"";width:3px;height:26px;background:#d35400;border-radius:2px;margin-top:-1px}
.rk-gl{position:relative;height:34px;margin:0 2px;font-size:12px;font-weight:800;color:#8a8178}
.rk-gl i{position:absolute;top:2px;width:2px;height:7px;margin-left:-1px;background:#b8ad9c;border-radius:1px}
.rk-gl span{position:absolute;top:11px;white-space:nowrap;line-height:1.3;transform:translateX(-50%)}
.rk-gl span.l{transform:none}.rk-gl span.r{transform:translateX(-100%);color:#c2410c;display:flex;align-items:center;gap:3px}
.rk-gl span.r svg{width:16px;height:16px}
.rk-gl i.r{background:#c2410c}
.rk-gn{margin:6px 0 0;text-align:center;font-size:12px;font-weight:700;color:#7a7168}
.rk-gn b{color:#c2410c}
.rk-go2{display:flex;gap:6px;justify-content:center;margin:12px 0 12px;flex-wrap:wrap}
.rk-go2 a{display:inline-flex;align-items:center;gap:4px;padding:7px 13px;border-radius:999px;font-size:13.5px;font-weight:800;text-decoration:none;line-height:1.3}
.rk-go2 a svg{width:16px;height:16px;flex:none;fill:none;stroke:currentColor;stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round}
.rk-go2 .p{background:#006633;color:#fff;box-shadow:0 2px 0 #004422}
.rk-go2 .s{background:#fff;color:#006633;border:2px solid #006633;padding:5px 11px}
@keyframes rkPin{from{left:0}}@keyframes rkFill{from{width:0}}
#mq-rank-app .bar i{position:relative;overflow:hidden}
#mq-rank-app .bar i:after{content:"";position:absolute;top:0;bottom:0;left:-40%;width:35%;background:linear-gradient(90deg,transparent,rgba(255,255,255,.65),transparent);animation:rkShine 1.6s ease-in-out 1.1s 2}
#mq-rank-app .mqr-pos ol li:first-child .tp b{font-size:30px}
#mq-rank-app .mqr-pos ol li:first-child{animation:rkPop .55s cubic-bezier(.34,1.56,.64,1) both,rkGlow 1.4s ease-out .7s 2}
#mq-rank-app .mqr-pos ol li+li{animation:rkIn .45s ease-out .35s both}
#mq-rank-app .mqr-me{animation:rkPop .5s cubic-bezier(.34,1.56,.64,1) both}
#mq-rank-app .mqr-big .k b{display:inline-block;animation:rkPop .6s cubic-bezier(.34,1.56,.64,1) .15s both}
#mq-rank-app .mqr-pod .st{transform-origin:bottom;animation:rkGrow .7s cubic-bezier(.2,.8,.2,1) both}
#mq-rank-app .mqr-pod.p1 .st{animation-delay:.5s}#mq-rank-app .mqr-pod.p2 .st{animation-delay:.25s}#mq-rank-app .mqr-pod.p3 .st{animation-delay:.05s}
#mq-rank-app .mqr-pod.p1 .mqr-medal{transform-origin:50% 0;animation:rkSwing 1.6s ease-in-out 1.2s 1}
#mq-rank-app .mqr-list li:nth-child(1){animation-delay:.6s}#mq-rank-app .mqr-list li:nth-child(2){animation-delay:.68s}#mq-rank-app .mqr-list li:nth-child(3){animation-delay:.76s}#mq-rank-app .mqr-list li:nth-child(4){animation-delay:.84s}#mq-rank-app .mqr-list li:nth-child(5){animation-delay:.92s}#mq-rank-app .mqr-list li:nth-child(n+6){animation-delay:1s}
#mq-rank-app .mqr-list li.me{animation:rkIn .45s ease-out .6s both,rkGlow 1.4s ease-out 1.3s 2}
@keyframes rkShine{0%{left:-40%}100%{left:110%}}
@keyframes rkPop{0%{transform:scale(.85);opacity:0}100%{transform:none;opacity:1}}
@keyframes rkIn{from{transform:translateY(10px);opacity:0}}
@keyframes rkGlow{0%{box-shadow:0 0 0 2px #f2c94c,0 0 0 0 rgba(242,169,22,.55)}100%{box-shadow:0 0 0 2px #f2c94c,0 0 0 14px rgba(242,169,22,0)}}
@keyframes rkGrow{from{transform:scaleY(0)}}
@keyframes rkSwing{0%,100%{transform:rotate(0)}20%{transform:rotate(8deg)}45%{transform:rotate(-6deg)}70%{transform:rotate(3deg)}}
@media(prefers-reduced-motion:reduce){#mq-rank-app *,#mq-rank-app *:after{animation:none!important}}
@media(min-width:700px){#mq-rank-app .mqr-subs{flex-wrap:wrap;overflow:visible;mask-image:none;-webkit-mask-image:none}}
</style>
<script>window.MQR_CONF = { api: "<?= url('api/mq.php') ?>", lang: "<?= h($lang) ?>", quiz: "<?= url('') ?>",
  subjects: <?= json_encode($rk_subs, $rk_js) ?>, grades: <?= json_encode($RK_GR, $rk_js) ?>,
  fields: <?= json_encode(field_menu($lang), $rk_js) ?>, fieldL: <?= json_encode($rk_fu[0], $rk_js) ?>,
  allFields: <?= json_encode($rk_fu[1], $rk_js) ?>, fieldN: <?= json_encode($rk_fu[2], $rk_js) ?> };
window.RK_TX = <?= json_encode(array('top' => $rx['top'], 'tag' => $rx['tag'], 'you' => $rx['you'], 'g100' => $rx['g100'], 'sub' => $rx['sub'], 'again' => $rx['again'], 'other' => $rx['other']), $rk_js) ?>;</script>
<script src="https://www.eigo-duke.com/common/js/mq-geo.js?v=20261129a"></script>
<script src="https://www.eigo-duke.com/common/js/mq-rank.js?v=20261206e"></script>
<script>
(function () {                                    /* the big "top N%" with a gauge, links back to the quiz, count-up numbers */
  var app = document.getElementById("mq-rank-app"), X = window.RK_TX, seen = {}, quiet = matchMedia("(prefers-reduced-motion: reduce)").matches;
  var SEL = ".rk-top1 .bg b,.rk-top1 .sub b,.mqr-me .vl,.mqr-pos .tp b,.mqr-pos .n b,.mqr-lad .g b,.mqr-pod .vl,.mqr-list .vl,.mqr-stats b";
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function count(el, i) {
    if (el.__cu) return; el.__cu = 1;
    var m = /^([^0-9]*)([0-9]+(?:\.[0-9]+)?)([^0-9]*)$/.exec(el.textContent), key = i + ":" + el.textContent;   // plain numbers only (no separators)
    if (!m || seen[key] || quiet) return;
    seen[key] = 1;
    var v = parseFloat(m[2]), d = (m[2].split(".")[1] || "").length, t0 = 0, dur = 900;
    function f(x) { return x.toFixed(d); }
    function step(t) { if (!t0) t0 = t; var k = Math.min(1, (t - t0) / dur); k = 1 - Math.pow(1 - k, 3); el.textContent = m[1] + f(v * k) + m[3]; if (k < 1) requestAnimationFrame(step); }
    requestAnimationFrame(step);
  }
  function nums(x) { return ((x || "").replace(/(\d)[,.\u00a0\u202f ](?=\d{3}(\D|$))/g, "$1").match(/\d+/g) || []).map(Number); }
  function estOf(el) { var e = el && el.querySelector(".mqr-est"); return e ? e.textContent : ""; }
  function big(area, k, n, pv, p0) {
    var p = p0 || Math.max(1, Math.min(100, Math.ceil(100 * k / n)));
    var tg = p <= 10 ? [X.tag[0], ""] : p <= 30 ? [X.tag[1], ""] : p <= 50 ? [X.tag[2], " t2"] : [X.tag[3], " t3"];
    var pe = pv ? '<em class="mqr-est">' + esc(pv) + "</em> " : "";
    return (area ? '<p class="a">' + area + "</p>" : "") + '<p class="bg">' + (X.top[0] ? "<span>" + esc(X.top[0]) + "</span>" : "") + "<b>" + p + "</b><small>" + esc(X.top[1]) + "</small></p>"
      + '<p class="tag' + tg[1] + '">' + esc(tg[0]) + "</p>"
      + (k && n ? '<p class="sub">' + pe + esc(X.sub).replace("{k}", "<b>" + k + "</b>").replace("{n}", "<b>" + n + "</b>") + "</p>" : pv ? '<p class="sub">' + pe + "</p>" : "")
      + '<div class="rk-g"><div class="rk-gb" style="--p:' + Math.max(2, Math.round((100 - p) / 99 * 100)) + '"><i></i><span class="rk-pin"><em>' + esc(X.you) + "</em></span></div>"
      + '<div class="rk-gl"><i style="left:0"></i><i style="left:50%"></i><i class="r" style="left:100%"></i>'
      + '<span class="l" style="left:0">' + esc(X.g100) + '</span><span style="left:50%">50%</span>'
      + '<span class="r" style="left:100%"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 8l4.5 4L12 5l4.5 7L21 8l-2 11H5z" fill="#f2b01e" stroke="#b8860b" stroke-width="1.5" stroke-linejoin="round"/></svg>1%</span></div></div>';
  }
  function fixBig() {
    Array.prototype.forEach.call(app.querySelectorAll(".mqr-big:not(.rk-done)"), function (b) {   // your rank in the chosen area
      var a = b.querySelector(".a"), k = b.querySelector(".k b"), nn = b.querySelector(".nn");
      if (!k || !nn) return;
      var n = Math.max.apply(null, nums(nn.textContent).concat([0])), kk = +k.textContent.replace(/[^0-9]/g, "");
      if (!n || !kk) return;
      b.classList.add("rk-done", "rk-top1");
      b.innerHTML = big(a ? a.innerHTML : "", kk, n, estOf(nn));
    });
    Array.prototype.forEach.call(app.querySelectorAll(".mqr-pos:not(.mqr-cpos)"), function (bx) {   // skill-score results without a rank chart: same look
      if (bx.querySelector(".mqr-big,.rk-top1")) return;
      var li = bx.querySelector(":scope > ol > li:first-child");
      if (!li || li.classList.contains("rk-done")) return;
      var tp = li.querySelector(".tp b"), lb = li.querySelector(".lb"), nn = li.querySelector(".n"), kb = nn && nn.querySelector("b");
      if (!tp || !lb) return;
      var p = +tp.textContent.replace(/[^0-9]/g, ""), xs = nums(nn ? nn.textContent : ""), kk = kb ? +kb.textContent.replace(/[^0-9]/g, "") : 0;
      if (!p) return;
      li.classList.add("rk-done");
      var d = document.createElement("div"); d.className = "rk-top1";
      d.innerHTML = big(esc(lb.textContent), kk, kk ? Math.max.apply(null, xs) : 0, estOf(li), p);
      var ol = li.parentNode; ol.parentNode.insertBefore(d, ol);
      if (ol.children.length > 1) li.remove(); else ol.remove();
    });
    Array.prototype.forEach.call(app.querySelectorAll(".mqr-me:not(.rk-done)"), function (c) {   // "your area" card: your own rank there
      var pos = c.querySelector(".pos"), of = c.querySelector(".of");
      if (!pos || !of || !c.querySelector(".mrk-u")) return;
      var n = Math.max.apply(null, nums(of.textContent).concat([0])), kk = +pos.querySelector("b").textContent.replace(/[^0-9]/g, "");
      if (!n || !kk) return;
      c.classList.add("rk-done");
      var d = document.createElement("div"); d.className = "rk-top1";
      d.innerHTML = big("", kk, n, estOf(of));
      pos.parentNode.insertBefore(d, pos); pos.remove(); of.remove();
    });
  }
  function store(k) { try { return JSON.parse(localStorage.getItem(k) || "null"); } catch (e) { return null; } }
  function mine() {                                  // the same list as the result menu of mq-rank.js (mq:last, then wsq: per unit)
    var L = [], seen = {}, u = {}, i, k, m, best, x, gk, G = window.MQR_CONF.grades || {};
    (store("mq:last") || []).forEach(function (e) { if (e && e.k && e.qs > 0 && !seen[e.k]) { seen[e.k] = 1; L.push(e); } });
    var gks = Object.keys(G).map(function (g) { return [g, g.replace(/\//g, "-") + "-"]; });
    try {
      for (i = 0; i < localStorage.length; i++) {
        k = localStorage.key(i);
        if (!k || k.indexOf("wsq:") !== 0) continue;
        m = k.slice(4).replace(/-\d+$/, ""); best = null;
        gks.forEach(function (g) { if (m.indexOf(g[1]) === 0 && (!best || g[1].length > best[1].length)) best = g; });
        if (!best) continue;
        x = store(k);
        if (!x || !(x.t > 0)) continue;
        gk = "https://www.apu2.com/worksheets/" + best[0] + "/" + m.slice(best[1].length) + "/";
        u[gk] = 1;
      }
    } catch (e) { /* */ }
    Object.keys(u).sort().forEach(function (key) { if (!seen[key]) L.push({ k: key }); });
    return L.slice(0, 40);
  }
  function fixLink() {
    var bx = app.querySelector(".mqr-pos:not(.mqr-cpos)");
    if (!bx || bx.querySelector(".rk-go2")) return;
    var sel = bx.querySelector(".mqr-psel"), L = mine(), e = L[sel ? +sel.value : 0];
    if (!e || !/^(https:\/\/www\.apu2\.com)?\/[A-Za-z0-9_\-\/.]+$/.test(e.k)) return;
    var at = bx.querySelector(".rk-top1") || bx.querySelector(".mine") || bx.querySelector(".pick");
    if (!at) return;
    var k = e.k.replace(/^https:\/\/www\.apu2\.com/, ""), dir = k.replace(/[^\/]*\/?$/, "");
    var d = document.createElement("div"); d.className = "rk-go2";
    d.innerHTML = '<a class="p" href="' + esc(k) + '"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12a8 8 0 1 0 2.3-5.6"/><path d="M4 4v4h4"/></svg>' + esc(X.again) + "</a>"
      + (dir && dir !== k && dir !== "/worksheets/" ? '<a class="s" href="' + esc(dir) + '">' + esc(X.other) + '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></a>' : "");
    at.parentNode.insertBefore(d, at.nextSibling);
  }
  function run() {
    fixBig(); fixLink();
    var tr = app.querySelector(".mqr-trophy");
    if (tr && tr.getAttribute("viewBox") !== "6 4 52 52") tr.setAttribute("viewBox", "6 4 52 52");
    Array.prototype.forEach.call(app.querySelectorAll(SEL), count);
  }
  new MutationObserver(function () { requestAnimationFrame(run); }).observe(app, { childList: true, subtree: true });
})();
(function () {                                    /* nothing played on this device yet: show how to get a rank, under the title */
  var done = false;
  try {
    var a = JSON.parse(localStorage.getItem("mq:last") || "[]"); done = Array.isArray(a) && a.length > 0;
    for (var i = 0; !done && i < localStorage.length; i++) if ((localStorage.key(i) || "").indexOf("wsq:") === 0) done = true;
  } catch (e) { /* */ }
  if (done) return;
  var box = document.getElementById("rk-start");
  function put() {
    var h = document.querySelector("#mq-rank-app .mqr-hero");
    if (!h) return false;
    h.parentNode.insertBefore(box, h.nextSibling); box.hidden = false; return true;
  }
  if (!put()) { var n = 0, iv = setInterval(function () { if (put() || ++n > 40) clearInterval(iv); }, 100); }
})();
</script>
<?php site_footer(($lang === 'es-MX' || $lang === 'es-AR') ? 'es' : $lang, false); ?>
</body>
</html>
