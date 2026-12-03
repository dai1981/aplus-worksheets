<?php
/* Class results for teachers (/worksheets/class/). Not indexed.
   The class number is the random 16-hex id that "Quiz together" keeps in the teacher's browser (localStorage mq:cls).
   Another device opens /worksheets/class/#c=<id>&n=<name> (the part after # is never sent to the server).
   The page is drawn by one shared file on eigo-duke.com: /common/js/mq-class.js (data: api/mq.php?a=cres, read only). */
$lang = isset($_GET['lang']) && $_GET['lang'] === 'ja' ? 'ja' : 'en';
T(array('en'));
page_head(array(
    'lang' => $lang,
    'title' => ($lang === 'ja' ? 'クラスの結果' : 'Class results') . ' | ' . SITE_NAME,
    'desc' => $lang === 'ja' ? '「クラスで解く」の結果（クラスの正答率・まちがいが多い問題）。名前は保存しません。'
                              : 'Results of “Quiz together” for your class: accuracy, score spread and the most missed questions. Names are never saved.',
    'canonical' => 'class/',
    'noindex' => true,
));
site_header(array());
?>
<main class="cr-wrap"><div id="mq-class-app"></div></main>
<style>.cr-wrap{padding:24px 14px}</style>
<script>window.MQC_CONF = { api: "<?= url('api/mq.php') ?>", lang: "<?= h($lang) ?>", site: "https://www.eigo-duke.com" };</script>
<script src="https://www.eigo-duke.com/common/js/mq-class.js?v=20261203a"></script>
<?php site_footer('en', false); ?>
</body>
</html>
