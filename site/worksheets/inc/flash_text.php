<?php
/* Words for the flashcards (assets/fc.js), every language. js_text() adds them (inc/core.php).
   {n} = number of cards, {k} = cards learned. */
function flash_texts_js() {
    $k = array('fcBtn', 'fcSub', 'fcTap', 'fcChoices', 'fcKnow', 'fcAgain', 'fcLeft', 'fcLearned', 'fcDone', 'fcDoneSub', 'fcNext', 'fcClose', 'fcAnswer', 'fcReset');
    $L = array(
        'en' => array('Flashcards', '{n} cards', 'Think of the answer, then tap the card', 'Show choices', 'I knew it', 'Not yet', '{n} left', 'Learned {k} / {n}', 'Round finished!', 'You knew {k} of {n} at once.', 'Next {n} cards', 'Close', 'Answer', 'Start over'),
        'ja' => array('暗記カード', '{n}枚', '答えを思い浮かべてから、カードをタップ', '選択肢を見る', 'わかった', 'まだ', 'あと{n}枚', '覚えた {k} / {n}', '1周おわり！', '{n}枚中{k}枚をすぐに答えられました。', '次の{n}枚', '閉じる', '答え', 'はじめから'),
        'zh-TW' => array('記憶卡', '{n} 張', '先想好答案，再點一下卡片', '顯示選項', '我會了', '還不會', '還剩 {n} 張', '已記住 {k} / {n}', '這一輪完成了！', '{n} 張中有 {k} 張一看就會。', '下一組 {n} 張', '關閉', '答案', '從頭開始'),
        'zh-CN' => array('记忆卡', '{n} 张', '先想好答案，再点一下卡片', '显示选项', '我会了', '还不会', '还剩 {n} 张', '已记住 {k} / {n}', '这一轮完成了！', '{n} 张中有 {k} 张一看就会。', '下一组 {n} 张', '关闭', '答案', '从头开始'),
        'ko' => array('암기 카드', '{n}장', '답을 떠올린 다음 카드를 누르세요', '보기 보기', '알았어요', '아직이에요', '{n}장 남음', '외운 카드 {k} / {n}', '한 바퀴 끝!', '{n}장 중 {k}장을 바로 맞혔어요.', '다음 {n}장', '닫기', '정답', '처음부터'),
        'de' => array('Lernkarten', '{n} Karten', 'Überlege dir die Antwort, dann tippe auf die Karte', 'Antworten zeigen', 'Gewusst', 'Noch nicht', 'Noch {n}', 'Gelernt: {k} / {n}', 'Runde geschafft!', 'Du wusstest {k} von {n} sofort.', 'Nächste {n} Karten', 'Schließen', 'Lösung', 'Neu beginnen'),
        'fr' => array('Cartes mémoire', '{n} cartes', 'Pense à la réponse, puis touche la carte', 'Voir les choix', 'Je savais', 'Pas encore', 'Encore {n}', 'Retenues : {k} / {n}', 'Tour terminé !', 'Tu en savais {k} sur {n} du premier coup.', '{n} cartes suivantes', 'Fermer', 'Réponse', 'Recommencer'),
        'it' => array('Flashcard', '{n} carte', 'Pensa alla risposta, poi tocca la carta', 'Mostra le scelte', 'Lo sapevo', 'Non ancora', 'Ne restano {n}', 'Imparate: {k} / {n}', 'Giro finito!', 'Ne sapevi {k} su {n} al primo colpo.', 'Prossime {n} carte', 'Chiudi', 'Risposta', 'Ricomincia'),
        'es' => array('Tarjetas', '{n} tarjetas', 'Piensa la respuesta y toca la tarjeta', 'Ver opciones', 'Lo sabía', 'Todavía no', 'Quedan {n}', 'Aprendidas: {k} / {n}', '¡Ronda terminada!', 'Sabías {k} de {n} a la primera.', 'Siguientes {n} tarjetas', 'Cerrar', 'Respuesta', 'Empezar de nuevo'),
        'pt-BR' => array('Flashcards', '{n} cartões', 'Pense na resposta e toque no cartão', 'Ver alternativas', 'Eu sabia', 'Ainda não', 'Faltam {n}', 'Aprendidos: {k} / {n}', 'Rodada concluída!', 'Você sabia {k} de {n} de primeira.', 'Próximos {n} cartões', 'Fechar', 'Resposta', 'Recomeçar'),
        'nl' => array('Flitskaarten', '{n} kaarten', 'Bedenk het antwoord en tik dan op de kaart', 'Keuzes tonen', 'Wist ik', 'Nog niet', 'Nog {n}', 'Geleerd: {k} / {n}', 'Ronde klaar!', 'Je wist er {k} van de {n} meteen.', 'Volgende {n} kaarten', 'Sluiten', 'Antwoord', 'Opnieuw beginnen'),
        'pl' => array('Fiszki', '{n} fiszek', 'Pomyśl o odpowiedzi i dotknij fiszki', 'Pokaż odpowiedzi do wyboru', 'Umiem', 'Jeszcze nie', 'Zostało {n}', 'Opanowane: {k} / {n}', 'Runda skończona!', 'Od razu: {k} z {n}.', 'Następne {n} fiszek', 'Zamknij', 'Odpowiedź', 'Od nowa'),
        'sv' => array('Minneskort', '{n} kort', 'Tänk ut svaret och tryck sedan på kortet', 'Visa svarsalternativ', 'Kunde det', 'Inte än', '{n} kvar', 'Inlärda: {k} / {n}', 'Omgången klar!', 'Du kunde {k} av {n} direkt.', 'Nästa {n} kort', 'Stäng', 'Svar', 'Börja om'),
        'nb' => array('Huskekort', '{n} kort', 'Tenk ut svaret og trykk så på kortet', 'Vis svaralternativer', 'Kunne det', 'Ikke ennå', '{n} igjen', 'Lært: {k} / {n}', 'Runden er ferdig!', 'Du kunne {k} av {n} med en gang.', 'Neste {n} kort', 'Lukk', 'Svar', 'Begynn på nytt'),
        'da' => array('Huskekort', '{n} kort', 'Tænk på svaret, og tryk så på kortet', 'Vis svarmuligheder', 'Kunne det', 'Ikke endnu', '{n} tilbage', 'Lært: {k} / {n}', 'Runden er færdig!', 'Du kunne {k} af {n} med det samme.', 'Næste {n} kort', 'Luk', 'Svar', 'Start forfra'),
        'vi' => array('Thẻ ghi nhớ', '{n} thẻ', 'Nghĩ ra đáp án rồi chạm vào thẻ', 'Xem các lựa chọn', 'Mình biết rồi', 'Chưa nhớ', 'Còn {n} thẻ', 'Đã nhớ {k} / {n}', 'Xong một vòng!', 'Em trả lời ngay được {k} / {n} thẻ.', '{n} thẻ tiếp theo', 'Đóng', 'Đáp án', 'Làm lại từ đầu'),
        'th' => array('บัตรคำ', '{n} ใบ', 'นึกคำตอบก่อน แล้วแตะที่บัตร', 'ดูตัวเลือก', 'รู้แล้ว', 'ยังไม่รู้', 'เหลืออีก {n} ใบ', 'จำได้แล้ว {k} / {n}', 'จบหนึ่งรอบแล้ว!', 'ตอบได้ทันที {k} จาก {n} ใบ', '{n} ใบถัดไป', 'ปิด', 'คำตอบ', 'เริ่มใหม่'),
        'id' => array('Kartu belajar', '{n} kartu', 'Pikirkan jawabannya, lalu ketuk kartunya', 'Lihat pilihan', 'Aku tahu', 'Belum', 'Sisa {n}', 'Sudah hafal {k} / {n}', 'Satu putaran selesai!', 'Kamu langsung tahu {k} dari {n}.', '{n} kartu berikutnya', 'Tutup', 'Jawaban', 'Mulai lagi'),
        'tr' => array('Bilgi kartları', '{n} kart', 'Cevabı düşün, sonra karta dokun', 'Seçenekleri göster', 'Biliyordum', 'Henüz değil', '{n} kart kaldı', 'Öğrenilen: {k} / {n}', 'Tur bitti!', '{n} karttan {k} tanesini hemen bildin.', 'Sonraki {n} kart', 'Kapat', 'Cevap', 'Baştan başla'),
    );
    $out = array();
    foreach ($L as $l => $v) $out[$l] = array_combine($k, $v);
    return $out;
}
function flash_texts_js_extra() {
    return array(
        'es-AR' => array('fcTap' => 'Pensá la respuesta y tocá la tarjeta'),
    );
}
