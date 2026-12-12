<?php
/* Words for review (missed questions first, the review box on grade pages, "solve on screen" on print pages), every language.
   T() and js_text() add them to their lists (inc/core.php). */
function review_texts_php() {
    return array(
        'en' => array('pr_quiz' => 'Solve it on screen – answers checked at once'),
        'ja' => array('pr_quiz' => '画面で解く（すぐ答え合わせ）'),
        'zh-TW' => array('pr_quiz' => '在畫面上作答（立即對答案）'),
        'zh-CN' => array('pr_quiz' => '在屏幕上作答（立即对答案）'),
        'ko' => array('pr_quiz' => '화면에서 풀기 (바로 채점)'),
        'de' => array('pr_quiz' => 'Am Bildschirm lösen – sofort mit Lösung'),
        'fr' => array('pr_quiz' => 'Faire en ligne – correction immédiate'),
        'it' => array('pr_quiz' => 'Risolvi sullo schermo – correzione immediata'),
        'es' => array('pr_quiz' => 'Resuélvelo en pantalla – corrección al instante'),
        'pt-BR' => array('pr_quiz' => 'Resolva na tela – correção na hora'),
        'nl' => array('pr_quiz' => 'Maak het op het scherm – direct nagekeken'),
        'pl' => array('pr_quiz' => 'Rozwiąż na ekranie – od razu sprawdzone'),
        'sv' => array('pr_quiz' => 'Lös på skärmen – rättas direkt'),
        'nb' => array('pr_quiz' => 'Løs på skjermen – rettes med en gang'),
        'da' => array('pr_quiz' => 'Løs på skærmen – rettes med det samme'),
        'vi' => array('pr_quiz' => 'Làm trên màn hình – chấm ngay'),
        'th' => array('pr_quiz' => 'ทำบนหน้าจอ ตรวจคำตอบทันที'),
        'id' => array('pr_quiz' => 'Kerjakan di layar – langsung dinilai'),
        'tr' => array('pr_quiz' => 'Ekranda çöz – hemen kontrol edilir'),
    );
}
function review_texts_php_extra() {
    return array(
        'es-AR' => array('pr_quiz' => 'Resolvelo en pantalla – corrección al instante'),
    );
}
function review_texts_js() {
    return array(
        'en' => array('rvTitle' => 'Time to review', 'rvLine' => '{n} to review', 'rvNote' => 'Questions you missed last time come first ({n}).', 'rvHint' => 'Do the ones you missed again. It helps you remember them.', 'rsNote' => 'Picking up where you left off ({i} / {n})', 'rsReset' => 'Start over', 'fsWord' => 'Great start!', 'nice6' => 'Good job!'),
        'ja' => array('rvTitle' => '復習しよう', 'rvLine' => '復習 {n}問', 'rvNote' => '前回まちがえた問題から出します（{n}問）', 'rvHint' => 'まちがえた問題をもう一度解くと、覚えやすくなります。', 'rsNote' => '前回の続きから（{i} / {n}）', 'rsReset' => 'はじめから', 'fsWord' => 'いいスタート！', 'nice6' => 'よくできました！'),
        'zh-TW' => array('rvTitle' => '來複習吧', 'rvLine' => '待複習 {n} 題', 'rvNote' => '先出上次答錯的題目（{n} 題）', 'rvHint' => '把答錯的題目再做一次，更容易記住。', 'rsNote' => '從上次的地方繼續（{i} / {n}）', 'rsReset' => '從頭開始', 'fsWord' => '好的開始！', 'nice6' => '做得不錯！'),
        'zh-CN' => array('rvTitle' => '来复习吧', 'rvLine' => '待复习 {n} 题', 'rvNote' => '先出上次答错的题（{n} 题）', 'rvHint' => '把答错的题再做一遍，更容易记住。', 'rsNote' => '从上次的地方继续（{i} / {n}）', 'rsReset' => '从头开始', 'fsWord' => '好的开始！', 'nice6' => '做得不错！'),
        'ko' => array('rvTitle' => '복습해요', 'rvLine' => '복습 {n}문제', 'rvNote' => '지난번에 틀린 문제부터 나와요 ({n}문제)', 'rvHint' => '틀린 문제를 다시 풀면 더 잘 기억할 수 있어요.', 'rsNote' => '지난번에 이어서 풀어요 ({i} / {n})', 'rsReset' => '처음부터', 'fsWord' => '시작이 좋아요!', 'nice6' => '잘했어요!'),
        'de' => array('rvTitle' => 'Zeit zum Wiederholen', 'rvLine' => '{n} zum Wiederholen', 'rvNote' => 'Zuerst kommen die Aufgaben, die du letztes Mal falsch hattest ({n}).', 'rvHint' => 'Löse die falschen Aufgaben noch einmal. So merkst du sie dir besser.', 'rsNote' => 'Weiter, wo du aufgehört hast ({i} / {n})', 'rsReset' => 'Neu beginnen', 'fsWord' => 'Super Start!', 'nice6' => 'Gut gemacht!'),
        'fr' => array('rvTitle' => 'C’est l’heure de réviser', 'rvLine' => '{n} à revoir', 'rvNote' => 'D’abord les questions ratées la dernière fois ({n}).', 'rvHint' => 'Refais les questions ratées. Tu les retiendras mieux.', 'rsNote' => 'Reprise là où tu t’étais arrêté ({i} / {n})', 'rsReset' => 'Recommencer', 'fsWord' => 'Super début !', 'nice6' => 'Bien joué !'),
        'it' => array('rvTitle' => 'È ora di ripassare', 'rvLine' => '{n} da ripassare', 'rvNote' => 'Prima le domande sbagliate l’ultima volta ({n}).', 'rvHint' => 'Rifai le domande sbagliate. Le ricorderai meglio.', 'rsNote' => 'Riprendi da dove eri rimasto ({i} / {n})', 'rsReset' => 'Ricomincia', 'fsWord' => 'Ottimo inizio!', 'nice6' => 'Ben fatto!'),
        'es' => array('rvTitle' => 'Hora de repasar', 'rvLine' => '{n} por repasar', 'rvNote' => 'Primero salen las preguntas que fallaste la última vez ({n}).', 'rvHint' => 'Repite las preguntas que fallaste. Así las recordarás mejor.', 'rsNote' => 'Sigues donde lo dejaste ({i} / {n})', 'rsReset' => 'Empezar de nuevo', 'fsWord' => '¡Gran comienzo!', 'nice6' => '¡Buen trabajo!'),
        'pt-BR' => array('rvTitle' => 'Hora de revisar', 'rvLine' => '{n} para revisar', 'rvNote' => 'Primeiro vêm as questões que você errou da última vez ({n}).', 'rvHint' => 'Refaça as questões que você errou. Assim você lembra melhor.', 'rsNote' => 'Continuando de onde você parou ({i} / {n})', 'rsReset' => 'Recomeçar', 'fsWord' => 'Ótimo começo!', 'nice6' => 'Bom trabalho!'),
        'nl' => array('rvTitle' => 'Tijd om te herhalen', 'rvLine' => '{n} om te herhalen', 'rvNote' => 'Eerst de vragen die je de vorige keer fout had ({n}).', 'rvHint' => 'Maak de foute vragen nog een keer. Zo onthoud je ze beter.', 'rsNote' => 'Verder waar je gebleven was ({i} / {n})', 'rsReset' => 'Opnieuw beginnen', 'fsWord' => 'Goed begin!', 'nice6' => 'Goed gedaan!'),
        'pl' => array('rvTitle' => 'Czas na powtórkę', 'rvLine' => 'Do powtórki: {n}', 'rvNote' => 'Najpierw pytania, w których ostatnio był błąd ({n}).', 'rvHint' => 'Rozwiąż jeszcze raz pytania z błędem. Łatwiej je zapamiętasz.', 'rsNote' => 'Ciąg dalszy od miejsca przerwania ({i} / {n})', 'rsReset' => 'Od początku', 'fsWord' => 'Świetny start!', 'nice6' => 'Dobra robota!'),
        'sv' => array('rvTitle' => 'Dags att repetera', 'rvLine' => '{n} att repetera', 'rvNote' => 'Först kommer frågorna du svarade fel på förra gången ({n}).', 'rvHint' => 'Gör om frågorna du svarade fel på. Då minns du dem bättre.', 'rsNote' => 'Fortsätt där du slutade ({i} / {n})', 'rsReset' => 'Börja om', 'fsWord' => 'Bra start!', 'nice6' => 'Bra jobbat!'),
        'nb' => array('rvTitle' => 'Tid for repetisjon', 'rvLine' => '{n} å repetere', 'rvNote' => 'Først kommer spørsmålene du svarte feil på sist ({n}).', 'rvHint' => 'Gjør spørsmålene du svarte feil på en gang til. Da husker du dem bedre.', 'rsNote' => 'Fortsett der du slapp ({i} / {n})', 'rsReset' => 'Begynn på nytt', 'fsWord' => 'God start!', 'nice6' => 'Godt jobbet!'),
        'da' => array('rvTitle' => 'Tid til repetition', 'rvLine' => '{n} at repetere', 'rvNote' => 'Først kommer de spørgsmål, du svarede forkert på sidst ({n}).', 'rvHint' => 'Lav de spørgsmål, du svarede forkert på, igen. Så husker du dem bedre.', 'rsNote' => 'Fortsæt, hvor du slap ({i} / {n})', 'rsReset' => 'Start forfra', 'fsWord' => 'God start!', 'nice6' => 'Godt klaret!'),
        'vi' => array('rvTitle' => 'Ôn tập nào', 'rvLine' => 'Cần ôn {n} câu', 'rvNote' => 'Những câu sai lần trước sẽ ra trước ({n} câu).', 'rvHint' => 'Làm lại những câu sai giúp em nhớ lâu hơn.', 'rsNote' => 'Làm tiếp từ chỗ lần trước ({i} / {n})', 'rsReset' => 'Làm lại từ đầu', 'fsWord' => 'Khởi đầu tốt!', 'nice6' => 'Làm tốt lắm!'),
        'th' => array('rvTitle' => 'มาทบทวนกัน', 'rvLine' => 'ต้องทบทวน {n} ข้อ', 'rvNote' => 'เริ่มจากข้อที่ตอบผิดครั้งก่อน ({n} ข้อ)', 'rvHint' => 'ทำข้อที่ตอบผิดอีกครั้ง จะช่วยให้จำได้ดีขึ้น', 'rsNote' => 'ทำต่อจากครั้งก่อน ({i} / {n})', 'rsReset' => 'เริ่มใหม่', 'fsWord' => 'เริ่มต้นได้ดี!', 'nice6' => 'ทำได้ดี!'),
        'id' => array('rvTitle' => 'Waktunya mengulang', 'rvLine' => '{n} soal untuk diulang', 'rvNote' => 'Soal yang salah terakhir kali muncul lebih dulu ({n} soal).', 'rvHint' => 'Kerjakan lagi soal yang salah. Kamu akan lebih mudah mengingatnya.', 'rsNote' => 'Lanjutkan dari terakhir kali ({i} / {n})', 'rsReset' => 'Mulai dari awal', 'fsWord' => 'Awal yang bagus!', 'nice6' => 'Kerja bagus!'),
        'tr' => array('rvTitle' => 'Tekrar zamanı', 'rvLine' => 'Tekrar edilecek: {n}', 'rvNote' => 'Geçen sefer yanlış yaptığın sorular önce gelir ({n}).', 'rvHint' => 'Yanlış yaptığın soruları tekrar çöz. Böylece daha iyi hatırlarsın.', 'rsNote' => 'Kaldığın yerden devam ({i} / {n})', 'rsReset' => 'Baştan başla', 'fsWord' => 'Harika başlangıç!', 'nice6' => 'Aferin!'),
    );
}
function review_texts_js_extra() {
    return array(
        'es-AR' => array('fsWord' => '¡Arrancaste bien!', 'rsNote' => 'Seguís donde lo dejaste ({i} / {n})', 'rvNote' => 'Primero salen las preguntas que te salieron mal la última vez ({n}).', 'rvHint' => 'Repetí las preguntas que te salieron mal. Así las vas a recordar mejor.'),
    );
}
