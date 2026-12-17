<?php
/* My progress (/worksheets/me/): scores saved on the server with a transfer code (api/me.php).
   ?lang=de etc. shows the page in that language, ?code=XXXX… (from the QR code) fills in the code of another device.
   The page is drawn by assets/me.js; it is not in search (each learner sees only their own scores). */
$lang = isset($_GET['lang']) && is_string($_GET['lang']) && preg_match('/^[a-zA-Z-]{2,6}$/', $_GET['lang']) ? $_GET['lang'] : 'en';
T(array($lang));
$lang = $GLOBALS['UI_LANG'];                       // a language the site has (else English)
$M = me_tx($lang);
page_head(array(
    'lang' => $lang,
    'title' => $M['title'] . ' | ' . SITE_NAME,
    'desc' => $M['lead'],
    'canonical' => 'me/' . ($lang === 'en' ? '' : '?lang=' . $lang),
    'noindex' => true,
));
site_header(array(array(T('worksheets'), ''), array($M['title'], 'me/')));
?>
<main class="sn-wrap me">
  <h1><?= h($M['title']) ?></h1>
  <p class="me-lead"><?= h($M['lead']) ?></p>
  <div id="me-app"><p class="me-load"><?= h($M['loading']) ?></p></div>
  <noscript><p><?= h($M['err']) ?></p></noscript>
  <p class="me-about"><?= h($M['about']) ?></p>
</main>
<script>window.ME_T=<?= json_encode(array_merge($M, array('lang' => $lang, 'home' => home_link())), JSON_UNESCAPED_UNICODE | JSON_HEX_TAG) ?>;</script>
<?php site_footer($lang); ?>
<script src="<?= url('assets/me.js') ?>?v=<?= ASSET_VER ?>" defer></script>
</body>
</html>
