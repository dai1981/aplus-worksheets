#!/usr/bin/env python3
"""Study tools: text_a.txt, text_b.txt, text_c.txt, text_d.txt, text_e.txt, text_f.txt, text_g.txt, text_h.txt, text_i.txt (words of every language) and grades.txt (grade calculator of every country)
-> site/worksheets/inc/tools/{lang}.json and grades.json.  Run again after editing the .txt files."""
import json,os,re
H=os.path.dirname(os.path.abspath(__file__));O=os.path.join(H,'..','..','site','worksheets','inc','tools');os.makedirs(O,exist_ok=True)
U='start pause reset lap full names spin take ngroups size make copy copied ndice total roll tables practice chart next check right upto count answers fresh print text words chars nosp sents paras read min sec p1 p2 p3 p4 result again know flip cards done timeup error winner name date add subject grade weight avg need goal nextw group'.split()
V='num den exam rows cols shuffle board nocards free grid draw numbers from to erase focus brk longbrk rounds lined graph dots handw music spacing'.split()   # labels of text_c.txt
W='diag rev bpm beats tap length mass temp area volume speed time list mean median mode range howmany smallest largest sd limit sens loud quiet mic qrtext dl'.split()   # labels of text_d.txt
X='red blue green yellow inkhint score best wait tapnow toosoon avgt typehint cpm wpm accuracy mistakes whattime hours minutes level lv1 lv2 lv3 lv4 lv5 count2 digits speed answer pen eraser clear undo save'.split()   # labels of text_e.txt
Y='wcountry wfind world af am as eu oc skip streak anum amass grp prd cat c_am c_ae c_tm c_pt c_md c_nm c_ha c_ng c_la c_ac findel explore easy medium hard newp hint notes make24 solution newgame won over funcs resetv deg rad'.split()   # labels of text_f.txt
L={};c=None
PL='pairs_n stop_n stop'.split()   # labels of text_i.txt (more_g more_t less go to the top of the JSON)
Q='bigger anglehint off whereis tapp watch yourturn exact near secret'.split()   # labels of text_h.txt
Z='moves disks pairs toobig toosmall guessn tries'.split()   # labels of text_g.txt (after the heading and the line under it)
GAMES='world-map-quiz math-sprint sudoku memory-game 24-game 2048-game periodic-table times-tables-practice fraction-compare number-line-game coordinate-game angle-estimate make-ten equation-sprint flash-mental-math nonogram minesweeper lights-out tower-of-hanoi sliding-puzzle code-breaker pattern-memory time-sense number-guess clock-practice typing-test stroop-test reaction-time-test'.split()   # shown as Learning games, above the study tools
for f in('text_a.txt','text_b.txt','text_c.txt','text_d.txt','text_e.txt','text_f.txt','text_g.txt','text_h.txt','text_i.txt','text_ja.txt','text_money.txt'):
  for l in open(os.path.join(H,f),encoding='utf8'):
    l=l.rstrip('\n')
    if not l:continue
    if l[0]=='@':c=L.setdefault(l[1:],{'tools':{}});continue
    k,*v=l.split('|')
    if k=='u':
      v=v[0].split(';');assert len(v)==len(U)==60,(c,len(v));c['u']=dict(zip(U,v))
      for p in('p1','p2','p3','p4'):assert '{a}' in c['u'][p] and '{b}' in c['u'][p]
    elif k=='v':v=v[0].split(';');assert len(v)==len(V),c;c['u'].update(zip(V,v))
    elif k=='w':v=v[0].split(';');assert len(v)==len(W),c;c['u'].update(zip(W,v))
    elif k=='x':v=v[0].split(';');assert len(v)==len(X),c;c['u'].update(zip(X,v))
    elif k=='y':v=v[0].split(';');assert len(v)==len(Y),c;c['u'].update(zip(Y,v))
    elif k=='p':assert len(v)==6,c;c['u'].update(zip(PL,v[:3]));c['more_g'],c['more_t'],c['less']=v[3:]
    elif k=='q':assert len(v)==len(Q),c;c['u'].update(zip(Q,v))
    elif k=='m':assert len(v)==2,c;c['mbtn'],c['more_m']=v   # money section (text_money.txt)
    elif k=='mg':assert len(v)==4,c;c.setdefault('mgroups',[]).append(dict(cc=v[0].split(','),cur=v[1],sub=v[2],tools=v[3].split(',')))   # money tools of some countries: currency, button line, slugs
    elif k=='mu':c['u'].update(json.loads(v[0]))
    elif k=='z':assert len(v)==len(Z)+2,c;c['gbtn']=v[0];c['gsub']=v[-1];c['u'].update(zip(Z,v[1:-1]))
    elif k=='i':c.update(zip(('title','h1','desc','btn','ph','none','other','how'),v))
    else:
      assert len(v)==10,(k,len(v))
      if f=='text_money.txt':c.setdefault('mset',[]).append(k)
      c['tools'][k]=dict(n=v[0],t=v[1],d=v[2],s=v[3:6],q=[v[6:8],v[8:10]])
ALL={'en':'All','de':'Alle','fr':'Tout','it':'Tutto','es':'Todo','pt':'Tudo','nl':'Alles','pl':'Wszystko','sv':'Alla','nb':'Alle','da':'Alle','tr':'Tümü','id':'Semua','vi':'Tất cả','th':'ทั้งหมด','ko':'전체','zh-cn':'全部','zh-tw':'全部','ja':'すべて'}   # button of the search bar that opens the whole list
OWN={'zh-cn':'自己的词','zh-tw':'自己的單字','vi':'Từ của bạn','ko':'단어','tr':'Kelimeler'}   # bingo: own words (other languages use the label "words")
for k in L:L[k]['u']['own']=OWN.get(k,L[k]['u']['words'])
KEEP={'en':['Save','Saved'],'de':['Speichern','Gespeichert'],'fr':['Enregistrer','Enregistré'],'it':['Salva','Salvato'],'es':['Guardar','Guardado'],'pt':['Salvar','Salvo'],'nl':['Opslaan','Opgeslagen'],'pl':['Zapisz','Zapisano'],'sv':['Spara','Sparat'],'nb':['Lagre','Lagret'],'da':['Gem','Gemt'],'tr':['Kaydet','Kaydedildi'],'id':['Simpan','Tersimpan'],'vi':['Lưu','Đã lưu'],'th':['บันทึก','บันทึกแล้ว'],'ko':['저장','저장됨'],'zh-cn':['保存','已保存'],'zh-tw':['儲存','已儲存'],'ja':['保存','保存しました']}   # Save button under the lists (kept on this device)
NEWT={'en':'New text','de':'Neuer Text','fr':'Nouveau texte','it':'Nuovo testo','es':'Nuevo texto','pt':'Novo texto','nl':'Nieuwe tekst','pl':'Nowy tekst','sv':'Ny text','nb':'Ny tekst','da':'Ny tekst','tr':'Yeni metin','id':'Teks baru','vi':'Đoạn mới','th':'ข้อความใหม่','ko':'새 글','zh-cn':'换一段','zh-tw':'換一段','ja':'別の文'}
for k in L:L[k]['u']['keep'],L[k]['u']['kept']=KEEP[k];L[k]['u']['newtext']=NEWT[k]
CLOSE={'en':'Close','de':'Schließen','fr':'Fermer','it':'Chiudi','es':'Cerrar','pt':'Fechar','nl':'Sluiten','pl':'Zamknij','sv':'Stäng','nb':'Lukk','da':'Luk','tr':'Kapat','id':'Tutup','vi':'Đóng','th':'ปิด','ko':'닫기','zh-cn':'关闭','zh-tw':'關閉','ja':'閉じる'}
for k in L:L[k]['all']=ALL[k];L[k]['close']=CLOSE[k]
RK={'en':['World','Top %s','No. %a of %b','Country','Ranking','Your best'],
'de':['Welt','Top %s','Platz %a von %b','Land','Rangliste','Dein Bestwert'],
'fr':['Monde','Top %s','%ae sur %b','Pays','Classement','Ton record'],
'it':['Mondo','Top %s','%a° su %b','Paese','Classifica','Il tuo record'],
'es':['Mundo','Top %s','Puesto %a de %b','País','Clasificación','Tu récord'],
'pt':['Mundo','Top %s','%aº de %b','País','Ranking','Seu recorde'],
'nl':['Wereld','Top %s','Plaats %a van %b','Land','Ranglijst','Jouw record'],
'pl':['Świat','Top %s','Miejsce %a z %b','Kraj','Ranking','Twój rekord'],
'sv':['Världen','Topp %s','Plats %a av %b','Land','Topplista','Ditt rekord'],
'nb':['Verden','Topp %s','Plass %a av %b','Land','Rangering','Din rekord'],
'da':['Verden','Top %s','Plads %a af %b','Land','Rangliste','Din rekord'],
'tr':['Dünya','İlk %s','%b kişi içinde %a.','Ülke','Sıralama','En iyi skorun'],
'id':['Dunia','%s teratas','Peringkat %a dari %b','Negara','Peringkat','Rekormu'],
'vi':['Thế giới','Top %s','Hạng %a / %b','Quốc gia','Bảng xếp hạng','Kỷ lục của bạn'],
'th':['ทั่วโลก','ท็อป %s','อันดับ %a จาก %b','ประเทศ','อันดับ','สถิติของคุณ'],
'ko':['세계','상위 %s','%b명 중 %a위','국가','순위','내 최고 기록'],
'zh-cn':['全世界','前 %s','%b 人中第 %a 名','国家/地区','排名','你的最佳成绩'],
'zh-tw':['全世界','前 %s','%b 人中第 %a 名','國家/地區','排名','你的最佳成績'],
'ja':['全世界','上位 %s','%b 人中 %a 位','国・地域','ランキング','自己ベスト']}   # ranking of the games (rk_world rk_top rk_no rk_cty rk_t rk_best)
for k in L:L[k]['u'].update(zip(['rk_world','rk_top','rk_no','rk_cty','rk_t','rk_best'],RK[k]))
SEE={'en':'See the ranking','zh-tw':'看排行榜','zh-cn':'看排行榜','ko':'랭킹 보기','de':'Zur Rangliste','fr':'Voir le classement','it':'Vedi la classifica','es':'Ver la clasificación','pt':'Ver o ranking','nl':'Bekijk de ranglijst','pl':'Zobacz ranking','sv':'Se topplistan','nb':'Se topplisten','da':'Se toplisten','vi':'Xem bảng xếp hạng','th':'ดูอันดับ','id':'Lihat peringkat','tr':'Sıralamayı gör','ja':'ランキングを見る'}   # link from the ranking box to the game's ranking page (rk_see; same words as mixRank in inc/mix_text.php)
for k in L:L[k]['u']['rk_see']=SEE[k]
BT={'en':['Play together','Make a room','Join','Room code','Nickname','Start','Waiting for players…','Waiting for the teacher to start…','Players','Go!','Results','Play again','Open this page and type the code','No room with this code','Everyone gets the same questions for 60 seconds. The scores show live.'],
'de':['Gemeinsam spielen','Raum erstellen','Beitreten','Raumcode','Spitzname','Start','Warte auf Mitspieler…','Warte, bis die Lehrkraft startet…','Mitspieler','Los!','Ergebnis','Nochmal spielen','Öffne diese Seite und gib den Code ein','Kein Raum mit diesem Code','Alle bekommen 60 Sekunden lang dieselben Aufgaben. Die Punkte erscheinen sofort.'],
'fr':['Jouer ensemble','Créer une salle','Rejoindre','Code de la salle','Pseudo','Démarrer','En attente des joueurs…','En attente du lancement par l’enseignant…','Joueurs','C’est parti !','Résultats','Rejouer','Ouvre cette page et tape le code','Aucune salle avec ce code','Tout le monde a les mêmes questions pendant 60 secondes. Les scores s’affichent en direct.'],
'it':['Gioca insieme','Crea una stanza','Entra','Codice della stanza','Nickname','Avvia','In attesa dei giocatori…','In attesa che l’insegnante avvii…','Giocatori','Via!','Risultati','Gioca ancora','Apri questa pagina e scrivi il codice','Nessuna stanza con questo codice','Tutti hanno le stesse domande per 60 secondi. I punteggi si vedono in diretta.'],
'es':['Jugar juntos','Crear sala','Unirse','Código de sala','Apodo','Empezar','Esperando jugadores…','Esperando a que el profesor empiece…','Jugadores','¡Ya!','Resultados','Jugar otra vez','Abre esta página y escribe el código','No hay ninguna sala con este código','Todos reciben las mismas preguntas durante 60 segundos. Los puntos se ven en directo.'],
'pt':['Jogar juntos','Criar sala','Entrar','Código da sala','Apelido','Começar','Esperando jogadores…','Esperando o professor começar…','Jogadores','Já!','Resultado','Jogar de novo','Abra esta página e digite o código','Nenhuma sala com este código','Todos recebem as mesmas perguntas por 60 segundos. A pontuação aparece ao vivo.'],
'nl':['Samen spelen','Kamer maken','Meedoen','Kamercode','Bijnaam','Start','Wachten op spelers…','Wachten tot de leraar start…','Spelers','Go!','Uitslag','Nog een keer','Open deze pagina en typ de code','Geen kamer met deze code','Iedereen krijgt 60 seconden dezelfde vragen. De scores zie je meteen.'],
'pl':['Grajcie razem','Utwórz pokój','Dołącz','Kod pokoju','Pseudonim','Start','Czekamy na graczy…','Czekamy, aż nauczyciel zacznie…','Gracze','Start!','Wyniki','Zagraj jeszcze raz','Otwórz tę stronę i wpisz kod','Nie ma pokoju z tym kodem','Wszyscy dostają te same zadania przez 60 sekund. Wyniki widać na bieżąco.'],
'sv':['Spela tillsammans','Skapa ett rum','Gå med','Rumskod','Smeknamn','Starta','Väntar på spelare…','Väntar på att läraren startar…','Spelare','Kör!','Resultat','Spela igen','Öppna den här sidan och skriv koden','Inget rum med den koden','Alla får samma frågor i 60 sekunder. Poängen syns direkt.'],
'nb':['Spill sammen','Lag et rom','Bli med','Romkode','Kallenavn','Start','Venter på spillere…','Venter på at læreren starter…','Spillere','Kjør!','Resultat','Spill igjen','Åpne denne siden og skriv koden','Ingen rom med denne koden','Alle får de samme oppgavene i 60 sekunder. Poengene vises med en gang.'],
'da':['Spil sammen','Opret et rum','Deltag','Rumkode','Kaldenavn','Start','Venter på spillere…','Venter på, at læreren starter…','Spillere','Nu!','Resultat','Spil igen','Åbn denne side, og skriv koden','Intet rum med den kode','Alle får de samme opgaver i 60 sekunder. Pointene vises med det samme.'],
'tr':['Birlikte oyna','Oda oluştur','Katıl','Oda kodu','Takma ad','Başla','Oyuncular bekleniyor…','Öğretmenin başlatması bekleniyor…','Oyuncular','Başla!','Sonuçlar','Tekrar oyna','Bu sayfayı aç ve kodu yaz','Bu kodla oda yok','Herkes 60 saniye boyunca aynı soruları alır. Puanlar anında görünür.'],
'id':['Main bersama','Buat ruang','Gabung','Kode ruang','Nama panggilan','Mulai','Menunggu pemain…','Menunggu guru memulai…','Pemain','Mulai!','Hasil','Main lagi','Buka halaman ini dan ketik kodenya','Tidak ada ruang dengan kode ini','Semua mendapat soal yang sama selama 60 detik. Skor tampil langsung.'],
'vi':['Chơi cùng nhau','Tạo phòng','Tham gia','Mã phòng','Biệt danh','Bắt đầu','Đang chờ người chơi…','Đang chờ giáo viên bắt đầu…','Người chơi','Bắt đầu!','Kết quả','Chơi lại','Mở trang này và nhập mã','Không có phòng nào với mã này','Mọi người nhận cùng câu hỏi trong 60 giây. Điểm hiện trực tiếp.'],
'th':['เล่นด้วยกัน','สร้างห้อง','เข้าร่วม','รหัสห้อง','ชื่อเล่น','เริ่ม','กำลังรอผู้เล่น…','กำลังรอครูกดเริ่ม…','ผู้เล่น','เริ่ม!','ผลลัพธ์','เล่นอีกครั้ง','เปิดหน้านี้แล้วพิมพ์รหัส','ไม่พบห้องที่มีรหัสนี้','ทุกคนได้โจทย์เดียวกันใน 60 วินาที คะแนนแสดงทันที'],
'ko':['함께 하기','방 만들기','참가하기','방 코드','닉네임','시작','참가자를 기다리는 중…','선생님이 시작하기를 기다리는 중…','참가자','시작!','결과','다시 하기','이 페이지를 열고 코드를 입력하세요','이 코드의 방이 없어요','모두 60초 동안 같은 문제를 풀고, 점수가 바로 보입니다.'],
'zh-cn':['一起玩','创建房间','加入','房间号','昵称','开始','等待玩家加入…','等待老师开始…','玩家','开始！','结果','再玩一次','打开这个页面并输入房间号','没有这个房间号','大家在 60 秒内做同样的题，分数实时显示。'],
'zh-tw':['一起玩','建立房間','加入','房間代碼','暱稱','開始','等待玩家加入…','等待老師開始…','玩家','開始！','結果','再玩一次','打開這個頁面並輸入代碼','沒有這個代碼的房間','大家在 60 秒內做同樣的題目，分數即時顯示。'],
'ja':['みんなで対戦','部屋を作る','参加する','部屋コード','ニックネーム','スタート','参加者を待っています…','先生のスタートを待っています…','参加者','スタート！','結果','もう一回','このページを開いてコードを入力','このコードの部屋はありません','全員が60秒間、同じ問題に挑戦。スコアはその場で表示されます。']}   # play together (bt_*)
for k in L:L[k]['u'].update(zip('bt_play bt_new bt_join bt_code bt_name bt_start bt_wait bt_waith bt_players bt_go bt_res bt_again bt_link bt_nor bt_desc'.split(),BT[k]))
FX={'en':['Nice!|Great!|Super!|Excellent!','%d in a row!','New best!','Great job!','So close! One more try?','Keep going! Your best is %s.','You won!','You are No. %d!','Ranking','QR code','Scan to open this page','Finish a game to get your rank.'],
'de':['Super!|Klasse!|Toll!|Spitze!','%d richtig in Folge!','Neuer Rekord!','Sehr gut gemacht!','Knapp! Noch ein Versuch?','Weiter so! Dein Rekord ist %s.','Gewonnen!','Du bist auf Platz %d!','Rangliste','QR-Code','Scannen, um diese Seite zu öffnen','Spiele eine Runde, dann siehst du deinen Platz.'],
'fr':['Bien !|Super !|Bravo !|Excellent !','%d d’affilée !','Nouveau record !','Très bien joué !','Presque ! On réessaie ?','Continue ! Ton record est %s.','Victoire !','Tu es %de !','Classement','QR code','Scanne pour ouvrir cette page','Termine une partie pour voir ton rang.'],
'it':['Bene!|Ottimo!|Super!|Eccellente!','%d di fila!','Nuovo record!','Ottimo lavoro!','Quasi! Riproviamo?','Continua! Il tuo record è %s.','Hai vinto!','Sei al %d° posto!','Classifica','Codice QR','Inquadra per aprire questa pagina','Finisci una partita per vedere la tua posizione.'],
'es':['¡Bien!|¡Genial!|¡Súper!|¡Excelente!','¡%d seguidas!','¡Nuevo récord!','¡Muy bien hecho!','¡Casi! ¿Otra vez?','¡Sigue así! Tu récord es %s.','¡Ganaste!','¡Estás en el puesto %d!','Clasificación','Código QR','Escanea para abrir esta página','Termina una partida para ver tu puesto.'],
'pt':['Boa!|Ótimo!|Show!|Excelente!','%d seguidas!','Novo recorde!','Muito bem!','Quase! Mais uma vez?','Continue! Seu recorde é %s.','Você venceu!','Você está em %dº lugar!','Ranking','QR code','Escaneie para abrir esta página','Termine uma partida para ver sua posição.'],
'nl':['Goed!|Top!|Super!|Geweldig!','%d op rij!','Nieuw record!','Heel goed gedaan!','Bijna! Nog een keer?','Ga zo door! Je record is %s.','Gewonnen!','Je staat op plaats %d!','Ranglijst','QR-code','Scan om deze pagina te openen','Speel een spel om je plaats te zien.'],
'pl':['Dobrze!|Super!|Świetnie!|Doskonale!','%d z rzędu!','Nowy rekord!','Świetna robota!','Prawie! Jeszcze raz?','Tak trzymaj! Twój rekord to %s.','Wygrana!','Jesteś na %d. miejscu!','Ranking','Kod QR','Zeskanuj, aby otworzyć tę stronę','Skończ grę, aby zobaczyć swoje miejsce.'],
'sv':['Bra!|Snyggt!|Super!|Toppen!','%d i rad!','Nytt rekord!','Riktigt bra jobbat!','Nära! Ett försök till?','Fortsätt! Ditt rekord är %s.','Du vann!','Du är på plats %d!','Topplista','QR-kod','Skanna för att öppna sidan','Spela klart en omgång för att se din plats.'],
'nb':['Bra!|Flott!|Supert!|Strålende!','%d på rad!','Ny rekord!','Veldig bra jobbet!','Nesten! Et forsøk til?','Fortsett! Rekorden din er %s.','Du vant!','Du er på %d. plass!','Rangering','QR-kode','Skann for å åpne siden','Spill ferdig en runde for å se plassen din.'],
'da':['Godt!|Flot!|Super!|Fremragende!','%d i træk!','Ny rekord!','Rigtig godt klaret!','Tæt på! Et forsøg til?','Fortsæt! Din rekord er %s.','Du vandt!','Du er nr. %d!','Rangliste','QR-kode','Scan for at åbne siden','Spil en runde færdig for at se din plads.'],
'tr':['Güzel!|Harika!|Süper!|Mükemmel!','Üst üste %d!','Yeni rekor!','Çok iyi iş!','Az kaldı! Bir daha?','Devam et! Rekorun %s.','Kazandın!','%d. sıradasın!','Sıralama','QR kod','Bu sayfayı açmak için tara','Sıranı görmek için bir oyunu bitir.'],
'id':['Bagus!|Hebat!|Keren!|Luar biasa!','%d benar berturut-turut!','Rekor baru!','Kerja bagus!','Hampir! Coba lagi?','Terus semangat! Rekormu %s.','Kamu menang!','Kamu peringkat %d!','Peringkat','Kode QR','Pindai untuk membuka halaman ini','Selesaikan satu permainan untuk melihat peringkatmu.'],
'vi':['Tốt!|Tuyệt!|Giỏi quá!|Xuất sắc!','Đúng %d câu liên tiếp!','Kỷ lục mới!','Làm rất tốt!','Suýt nữa! Thử lại nhé?','Cố lên! Kỷ lục của bạn là %s.','Bạn thắng rồi!','Bạn đứng thứ %d!','Bảng xếp hạng','Mã QR','Quét để mở trang này','Chơi xong một ván để xem hạng của bạn.'],
'th':['ดีมาก!|เยี่ยม!|สุดยอด!|ยอดเยี่ยม!','ถูกติดกัน %d ข้อ!','สถิติใหม่!','ทำได้ดีมาก!','เกือบแล้ว! ลองอีกครั้งไหม','สู้ต่อ! สถิติของคุณคือ %s','คุณชนะ!','คุณได้อันดับ %d!','อันดับ','คิวอาร์โค้ด','สแกนเพื่อเปิดหน้านี้','เล่นให้จบหนึ่งรอบเพื่อดูอันดับ'],
'ko':['좋아요!|멋져요!|최고!|훌륭해요!','%d개 연속!','새 기록!','정말 잘했어요!','아깝다! 한 번 더?','계속 해 봐요! 최고 기록은 %s.','이겼어요!','%d위예요!','순위','QR 코드','스캔하면 이 페이지가 열려요','한 판을 끝내면 순위가 보여요.'],
'zh-cn':['不错！|很棒！|太棒了！|优秀！','连对 %d 题！','新纪录！','做得真好！','差一点！再来一次？','加油！你的纪录是 %s。','你赢了！','你是第 %d 名！','排名','二维码','扫码打开这个页面','完成一局就能看到排名。'],
'zh-tw':['不錯！|很棒！|太棒了！|優秀！','連對 %d 題！','新紀錄！','做得真好！','差一點！再來一次？','加油！你的紀錄是 %s。','你贏了！','你是第 %d 名！','排名','QR 碼','掃描打開這個頁面','完成一局就能看到排名。'],
'ja':['いいね！|すごい！|その調子！|パーフェクト！','%d問連続正解！','自己ベスト更新！','よくできました！','おしい！もう一回やってみよう','その調子！自己ベストは %s。','クリア！','あなたは %d 位！','ランキング','QRコード','読み取るとこのページが開きます','1回プレイすると順位が出ます。']}   # celebration and header (fx_*, hd_*)
for k in L:L[k]['u'].update(zip('fx_ok fx_streak fx_best fx_great fx_retry fx_keep fx_win fx_rank hd_rk hd_qr hd_share rk_none'.split(),FX[k]))
S=[t for t in L['en']['tools'] if t not in L['en'].get('mset',[])]
assert set(GAMES)<=set(S)
for k in L:L[k]['games']=GAMES
for k,v in L.items():
  MN=v.pop('mset',[])   # money tools (text_money.txt): country-specific, only in some languages
  if MN:v['money']=MN;assert 'mbtn' in v,k
  if MN:assert all(t in MN for g in v['mgroups'] for t in g['tools']) and set(MN)=={t for g in v['mgroups'] for t in g['tools']},k
  if MN:assert not set(MN)&set(S),k
  assert set(v['tools'])-set(MN)==set(S),(k,set(v['tools'])^set(S));v['tools']={t:v['tools'][t] for t in S+MN}
  json.dump(v,open(os.path.join(O,k+'.json'),'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
av=lambda mn,mx,st,ps,low=0,w=1,**k:dict(type='avg',min=mn,max=mx,step=st,**({'pass':ps} if ps is not None else {}),low=low,w=w,**k)
US=[['A+',4],['A',4],['A−',3.7],['B+',3.3],['B',3],['B−',2.7],['C+',2.3],['C',2],['C−',1.7],['D+',1.3],['D',1],['D−',.7],['F',0]]
M={
'us':[dict(type='letters',tab='GPA',map=US,max=4,w=1,wl='Credits',extra=[['Regular',0],['Honors',.5],['AP / IB',1]],el='Level',def_=[1,4,2,3,0],bands=[]),av(0,100,1,None,w=20,tab='Final grade',rows=['Homework','Quizzes','Tests'],def_=[92,85,81],gl='Grade (%)',goal=90,nw=25)],
'uk':[dict(type='sum',tab='UCAS points',groups=[['A level',[['A*',56],['A',48],['B',40],['C',32],['D',24],['E',16]]],['AS level',[['A',20],['B',16],['C',12],['D',10],['E',6]]],['EPQ',[['A*',28],['A',24],['B',20],['C',16],['D',12],['E',8]]]],def_=['0.1','0.1','0.2'],unit='points'),av(0,100,1,None,w=1,tab='Weighted average',rows=['Coursework','Mock exam'],def_=[68,61],gl='Mark (%)',goal=70,nw=2)],
'au':[av(0,100,1,50,w=20,def_=[74,68,81],gl='Mark (%)',goal=75,nw=40)],
'ca-on':[av(0,100,1,50,w=35,def_=[78,72],gl='Mark (%)',goal=80,nw=30)],
'sg':[dict(type='bands',n=4,fixed=1,low=1,bands=[[90,1],[85,2],[80,3],[75,4],[65,5],[45,6],[20,7],[0,8]],lab='AL',def_=[82,87,91,84],max=32,unit='',gl='Mark',tot='PSLE score')],
'ph':[av(1,5,.25,3,low=1,w=3,def_=[1.75,2,1.5,1.25],wl='Units',goal=1.75,nw=3)],
'za':[dict(type='bands',n=6,bands=[[80,7],[70,6],[60,5],[50,4],[40,3],[30,2],[0,1]],lab='Level',def_=[68,72,61,58,66,74],max=42,unit='',gl='Mark (%)',tot='APS')],
'in':[dict(type='marks',def_=[[82,100],[91,100],[78,100],[74,100],[85,100]],best=5,gl='Marks',wl='Maximum',bl='Count only the best five subjects',tot='Percentage')],
'ie':[dict(type='sum',best=6,groups=[['Higher',[['H1',100],['H2',88],['H3',77],['H4',66],['H5',56],['H6',46],['H7',37],['H8',0]]],['Ordinary',[['O1',56],['O2',46],['O3',37],['O4',28],['O5',20],['O6',12],['O7',0],['O8',0]]]],def_=['0.3','0.2','0.3','0.4','0.1','0.2','1.0'],bonus=[25,'Higher Maths bonus (H6 or above)',46],unit='points',tot='CAO points',max=625)],
'nz':[dict(type='ncea',def_=[[4,8,6],[10,4,0],[8,4,0],[6,6,0]],cols=['Achieved','Merit','Excellence'])],
'my':[av(0,100,1,None,def_=[70,78,64,72,81],gl='Mark',goal=75,nw=1)],
'ng':[dict(type='letters',map=[['A',5],['B',4],['C',3],['D',2],['E',1],['F',0]],max=5,w=3,wl='Units',def_=[0,1,1,2],bands=[[4.5,'First Class'],[3.5,'Second Class Upper'],[2.4,'Second Class Lower'],[1.5,'Third Class']])],
'de':[av(1,6,.1,4.4,low=1,def_=[2.3,3,2],w=1,ws=[2,2,1],goal=2.3,nw=2,bands=[[1.5,'sehr gut'],[2.5,'gut'],[3.5,'befriedigend'],[4.5,'ausreichend'],[5.5,'mangelhaft'],[6,'ungenügend']])],
'at':[av(1,5,1,4,low=1,def_=[2,3,2],goal=2,nw=1)],
'ch':[av(1,6,.1,4,def_=[4.5,5,5.5],ws=[1,1,.5],goal=5,nw=1)],
'fr':[av(0,20,.5,10,def_=[12,15,11,14.5],ws=[4,4,3,3],goal=14,nw=3,bands=[[16,'mention très bien'],[14,'mention bien'],[12,'mention assez bien']])],
'be-fr':[av(0,20,.5,10,def_=[12,14,11],goal=13,nw=1,mult=[5,'%'])],
'be-vl':[av(0,100,1,50,def_=[68,74,80],gl='Punten (%)',goal=70,nw=2)],
'nl':[av(1,10,.1,5.5,def_=[6.2,5.1,7],ws=[1,2,1],goal=6.5,nw=2)],
'it':[av(1,10,.25,6,def_=[7,6.5,8],goal=7.5,nw=1)],
'es':[av(0,10,.1,5,def_=[6.5,7.8,5.9],goal=7,nw=1,wl='Peso',bands=[[9,'sobresaliente'],[7,'notable'],[6,'bien'],[5,'suficiente'],[0,'insuficiente']])],
'mx':[av(5,10,.1,6,def_=[8.5,9,7.2],ws=[30,30,40],gl='Calificación',goal=8.5,nw=40)],
'ar':[av(1,10,.5,6,def_=[7,8,6],goal=7,nw=1)],
'br':[av(0,10,.1,6,def_=[6.5,5,7],goal=6,nw=1)],
'pl':[av(1,6,.25,2,def_=[4,5,3.5],ws=[3,2,1],goal=4.75,nw=3)],
'se':[dict(type='merit',map=[['A',20],['B',17.5],['C',15],['D',12.5],['E',10],['F',0]],def_=[2,3,2,1,2,2,1,2,3,3,3,2,3,2,2,3],lang='Moderna språk (språkval)',no='Läser inte',best=16,max=340)],
'no':[av(1,6,1,2,def_=[4,3,5,4,4],goal=4.2,nw=1,mult=[10,'grunnskolepoeng'])],
'dk':[av(-3,12,1,2,def_=[7,10,4,7],vals=[12,10,7,4,2,0,-3],names=['12','10','7','4','02','00','−3'],goal=7,nw=1)],
'tr':[av(0,100,1,50,def_=[78,71,82,88,74],ws=[6,6,4,3,4],wl='Ders saati',gl='Puan',goal=78,nw=2,bands=[[85,'Takdir aralığı'],[70,'Teşekkür aralığı']])],
'kr':[av(1,5,1,None,low=1,w=4,tab='5등급제',def_=[2,2,1,3,2],goal=1.9,nw=4),av(1,9,1,None,low=1,w=4,tab='9등급제',def_=[3,2,2,4,3],goal=2.5,nw=4)],
'cn':[av(0,100,.5,60,def_=[86,92,79],goal=88,nw=1)],
'tw':[av(0,100,1,60,def_=[82,75,88,79,84],ws=[5,4,3,3,3],goal=82,nw=4)],
'vn':[av(0,10,.1,5,def_=[8,7,7.5,8],ws=[1,1,2,3],goal=8,nw=3)],
'th':[av(0,4,.5,1,def_=[3,2.5,3.5,3],ws=[1.5,1.5,1.5,1],goal=3.1,nw=1.5)],
'id':[av(0,100,1,75,def_=[84,76,80,82,88],goal=83,nw=1)],
}
G={}
for l in open(os.path.join(H,'grades.txt'),encoding='utf8'):
  v=l.rstrip('\n').split('|')
  m=json.loads(json.dumps(M[v[0]]).replace('"def_"','"def"'))
  G[v[0]]=dict(n=v[1],t=v[2],d=v[3],p=v[4],q=[v[5:7],v[7:9]],rows=v[9].split(','),modes=m)
assert set(G)==set(M),set(G)^set(M)
for k,g in G.items():
  for m in g['modes']:
    n=len(m.get('rows',g['rows']));assert len(m['def'])==n,(k,n,len(m['def']))
json.dump(G,open(os.path.join(O,'grades.json'),'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
print(len(L),'languages',len(S),'tools',len(G),'grade calculators')
