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
        'en' => array('rvTitle' => 'Time to review', 'rvLine' => '{n} to review', 'rvNote' => 'Questions you missed last time come first ({n}).', 'rvHint' => 'Do the ones you missed again. It helps you remember them.', 'rsNote' => 'Picking up where you left off ({i} / {n})', 'rsReset' => 'Start over', 'left' => '{n} to go', 'cpTitle' => '{n} done!', 'cpLine' => '{n} more to see your result.', 'cpGo' => '{n} more'),
        'ja' => array('rvTitle' => '復習しよう', 'rvLine' => '復習 {n}問', 'rvNote' => '前回まちがえた問題から出します（{n}問）', 'rvHint' => 'まちがえた問題をもう一度解くと、覚えやすくなります。', 'rsNote' => '前回の続きから（{i} / {n}）', 'rsReset' => 'はじめから', 'left' => 'あと{n}問', 'cpTitle' => '{n}問クリア！', 'cpLine' => 'あと{n}問で結果が出ます。', 'cpGo' => 'あと{n}問'),
        'zh-TW' => array('rvTitle' => '來複習吧', 'rvLine' => '待複習 {n} 題', 'rvNote' => '先出上次答錯的題目（{n} 題）', 'rvHint' => '把答錯的題目再做一次，更容易記住。', 'rsNote' => '從上次的地方繼續（{i} / {n}）', 'rsReset' => '從頭開始', 'left' => '還有 {n} 題', 'cpTitle' => '完成 {n} 題！', 'cpLine' => '再 {n} 題就能看到結果。', 'cpGo' => '再做 {n} 題'),
        'zh-CN' => array('rvTitle' => '来复习吧', 'rvLine' => '待复习 {n} 题', 'rvNote' => '先出上次答错的题（{n} 题）', 'rvHint' => '把答错的题再做一遍，更容易记住。', 'rsNote' => '从上次的地方继续（{i} / {n}）', 'rsReset' => '从头开始', 'left' => '还有 {n} 题', 'cpTitle' => '完成 {n} 题！', 'cpLine' => '再 {n} 题就能看到结果。', 'cpGo' => '再做 {n} 题'),
        'ko' => array('rvTitle' => '복습해요', 'rvLine' => '복습 {n}문제', 'rvNote' => '지난번에 틀린 문제부터 나와요 ({n}문제)', 'rvHint' => '틀린 문제를 다시 풀면 더 잘 기억할 수 있어요.', 'rsNote' => '지난번에 이어서 풀어요 ({i} / {n})', 'rsReset' => '처음부터', 'left' => '{n}문제 남음', 'cpTitle' => '{n}문제 완료!', 'cpLine' => '{n}문제만 더 풀면 결과가 나와요.', 'cpGo' => '{n}문제 더 풀기'),
        'de' => array('rvTitle' => 'Zeit zum Wiederholen', 'rvLine' => '{n} zum Wiederholen', 'rvNote' => 'Zuerst kommen die Aufgaben, die du letztes Mal falsch hattest ({n}).', 'rvHint' => 'Löse die falschen Aufgaben noch einmal. So merkst du sie dir besser.', 'rsNote' => 'Weiter, wo du aufgehört hast ({i} / {n})', 'rsReset' => 'Neu beginnen', 'left' => 'noch {n}', 'cpTitle' => '{n} geschafft!', 'cpLine' => 'Noch {n}, dann siehst du dein Ergebnis.', 'cpGo' => 'Noch {n} Aufgaben'),
        'fr' => array('rvTitle' => 'C’est l’heure de réviser', 'rvLine' => '{n} à revoir', 'rvNote' => 'D’abord les questions ratées la dernière fois ({n}).', 'rvHint' => 'Refais les questions ratées. Tu les retiendras mieux.', 'rsNote' => 'Reprise là où tu t’étais arrêté ({i} / {n})', 'rsReset' => 'Recommencer', 'left' => 'encore {n}', 'cpTitle' => '{n} réussies !', 'cpLine' => 'Encore {n} pour voir ton résultat.', 'cpGo' => 'Encore {n} questions'),
        'it' => array('rvTitle' => 'È ora di ripassare', 'rvLine' => '{n} da ripassare', 'rvNote' => 'Prima le domande sbagliate l’ultima volta ({n}).', 'rvHint' => 'Rifai le domande sbagliate. Le ricorderai meglio.', 'rsNote' => 'Riprendi da dove eri rimasto ({i} / {n})', 'rsReset' => 'Ricomincia', 'left' => 'ancora {n}', 'cpTitle' => '{n} fatte!', 'cpLine' => 'Ancora {n} per vedere il risultato.', 'cpGo' => 'Ancora {n} domande'),
        'es' => array('rvTitle' => 'Hora de repasar', 'rvLine' => '{n} por repasar', 'rvNote' => 'Primero salen las preguntas que fallaste la última vez ({n}).', 'rvHint' => 'Repite las preguntas que fallaste. Así las recordarás mejor.', 'rsNote' => 'Sigues donde lo dejaste ({i} / {n})', 'rsReset' => 'Empezar de nuevo', 'left' => 'faltan {n}', 'cpTitle' => '¡{n} hechas!', 'cpLine' => '{n} más para ver tu resultado.', 'cpGo' => '{n} preguntas más'),
        'pt-BR' => array('rvTitle' => 'Hora de revisar', 'rvLine' => '{n} para revisar', 'rvNote' => 'Primeiro vêm as questões que você errou da última vez ({n}).', 'rvHint' => 'Refaça as questões que você errou. Assim você lembra melhor.', 'rsNote' => 'Continuando de onde você parou ({i} / {n})', 'rsReset' => 'Recomeçar', 'left' => 'faltam {n}', 'cpTitle' => '{n} feitas!', 'cpLine' => 'Mais {n} para ver seu resultado.', 'cpGo' => 'Mais {n} questões'),
        'nl' => array('rvTitle' => 'Tijd om te herhalen', 'rvLine' => '{n} om te herhalen', 'rvNote' => 'Eerst de vragen die je de vorige keer fout had ({n}).', 'rvHint' => 'Maak de foute vragen nog een keer. Zo onthoud je ze beter.', 'rsNote' => 'Verder waar je gebleven was ({i} / {n})', 'rsReset' => 'Opnieuw beginnen', 'left' => 'nog {n}', 'cpTitle' => '{n} gedaan!', 'cpLine' => 'Nog {n}, dan zie je je resultaat.', 'cpGo' => 'Nog {n} vragen'),
        'pl' => array('rvTitle' => 'Czas na powtórkę', 'rvLine' => 'Do powtórki: {n}', 'rvNote' => 'Najpierw pytania, w których ostatnio był błąd ({n}).', 'rvHint' => 'Rozwiąż jeszcze raz pytania z błędem. Łatwiej je zapamiętasz.', 'rsNote' => 'Ciąg dalszy od miejsca przerwania ({i} / {n})', 'rsReset' => 'Od początku', 'left' => 'zostało {n}', 'cpTitle' => '{n} za tobą!', 'cpLine' => 'Jeszcze {n} i zobaczysz wynik.', 'cpGo' => 'Jeszcze {n} pytań'),
        'sv' => array('rvTitle' => 'Dags att repetera', 'rvLine' => '{n} att repetera', 'rvNote' => 'Först kommer frågorna du svarade fel på förra gången ({n}).', 'rvHint' => 'Gör om frågorna du svarade fel på. Då minns du dem bättre.', 'rsNote' => 'Fortsätt där du slutade ({i} / {n})', 'rsReset' => 'Börja om', 'left' => '{n} kvar', 'cpTitle' => '{n} klara!', 'cpLine' => '{n} till, sedan ser du ditt resultat.', 'cpGo' => '{n} frågor till'),
        'nb' => array('rvTitle' => 'Tid for repetisjon', 'rvLine' => '{n} å repetere', 'rvNote' => 'Først kommer spørsmålene du svarte feil på sist ({n}).', 'rvHint' => 'Gjør spørsmålene du svarte feil på en gang til. Da husker du dem bedre.', 'rsNote' => 'Fortsett der du slapp ({i} / {n})', 'rsReset' => 'Begynn på nytt', 'left' => '{n} igjen', 'cpTitle' => '{n} ferdig!', 'cpLine' => '{n} til, så ser du resultatet ditt.', 'cpGo' => '{n} spørsmål til'),
        'da' => array('rvTitle' => 'Tid til repetition', 'rvLine' => '{n} at repetere', 'rvNote' => 'Først kommer de spørgsmål, du svarede forkert på sidst ({n}).', 'rvHint' => 'Lav de spørgsmål, du svarede forkert på, igen. Så husker du dem bedre.', 'rsNote' => 'Fortsæt, hvor du slap ({i} / {n})', 'rsReset' => 'Start forfra', 'left' => '{n} tilbage', 'cpTitle' => '{n} klaret!', 'cpLine' => '{n} mere, så ser du dit resultat.', 'cpGo' => '{n} spørgsmål mere'),
        'vi' => array('rvTitle' => 'Ôn tập nào', 'rvLine' => 'Cần ôn {n} câu', 'rvNote' => 'Những câu sai lần trước sẽ ra trước ({n} câu).', 'rvHint' => 'Làm lại những câu sai giúp em nhớ lâu hơn.', 'rsNote' => 'Làm tiếp từ chỗ lần trước ({i} / {n})', 'rsReset' => 'Làm lại từ đầu', 'left' => 'còn {n} câu', 'cpTitle' => 'Xong {n} câu!', 'cpLine' => 'Thêm {n} câu nữa là có kết quả.', 'cpGo' => 'Làm thêm {n} câu'),
        'th' => array('rvTitle' => 'มาทบทวนกัน', 'rvLine' => 'ต้องทบทวน {n} ข้อ', 'rvNote' => 'เริ่มจากข้อที่ตอบผิดครั้งก่อน ({n} ข้อ)', 'rvHint' => 'ทำข้อที่ตอบผิดอีกครั้ง จะช่วยให้จำได้ดีขึ้น', 'rsNote' => 'ทำต่อจากครั้งก่อน ({i} / {n})', 'rsReset' => 'เริ่มใหม่', 'left' => 'เหลือ {n} ข้อ', 'cpTitle' => 'ผ่าน {n} ข้อแล้ว!', 'cpLine' => 'อีก {n} ข้อจะได้เห็นผลลัพธ์', 'cpGo' => 'ทำอีก {n} ข้อ'),
        'id' => array('rvTitle' => 'Waktunya mengulang', 'rvLine' => '{n} soal untuk diulang', 'rvNote' => 'Soal yang salah terakhir kali muncul lebih dulu ({n} soal).', 'rvHint' => 'Kerjakan lagi soal yang salah. Kamu akan lebih mudah mengingatnya.', 'rsNote' => 'Lanjutkan dari terakhir kali ({i} / {n})', 'rsReset' => 'Mulai dari awal', 'left' => '{n} lagi', 'cpTitle' => '{n} soal selesai!', 'cpLine' => '{n} soal lagi untuk melihat hasilmu.', 'cpGo' => '{n} soal lagi'),
        'tr' => array('rvTitle' => 'Tekrar zamanı', 'rvLine' => 'Tekrar edilecek: {n}', 'rvNote' => 'Geçen sefer yanlış yaptığın sorular önce gelir ({n}).', 'rvHint' => 'Yanlış yaptığın soruları tekrar çöz. Böylece daha iyi hatırlarsın.', 'rsNote' => 'Kaldığın yerden devam ({i} / {n})', 'rsReset' => 'Baştan başla', 'left' => '{n} soru kaldı', 'cpTitle' => '{n} soru tamam!', 'cpLine' => '{n} soru daha, sonra sonucunu görürsün.', 'cpGo' => '{n} soru daha'),
    );
}
function review_texts_js_extra() {
    return array(
        'es-AR' => array('rsNote' => 'Seguís donde lo dejaste ({i} / {n})', 'rvNote' => 'Primero salen las preguntas que te salieron mal la última vez ({n}).', 'rvHint' => 'Repetí las preguntas que te salieron mal. Así las vas a recordar mejor.'),
    );
}
