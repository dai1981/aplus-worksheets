<?php
/* Aplus game room: is this chat message all right? (used by api/gameroom.php only; no file, no database)
   gr_check($text) answers '' (fine) or the reason: lang, spam, link, contact, private, ng, ad, care
   Strict on purpose: children from many countries read the chat. The page itself is in 7 languages, and the lists
   also cover the usual words of about 15 more languages written in Latin letters. */

/* Latin words. "word" = the whole word, "word*" = the beginning of a word. Letters without accents. */
const GR_NG_LATIN = <<<'T'
fuck* fck fuk fuq fvck phuck* motherfuck* mf wtf stfu gtfo shit* bullshit bitch* biatch bastard* asshole* arsehole* ass arse dumbass jackass cunt* dick* cock cocks cocksuck* penis* vagina* pussy pussies boob* tits titties nude* naked nsfw porn* xxx sex sexy sexual* sext* horny slut* whore* hooker* blowjob* handjob* dildo* masturbat* orgasm* cum cumming jizz wank* rape* rapist* pedo* paedo* hentai* milf* onlyfans incest* anal anus boner* erection* prostitut* escort* erotic* fetish* bdsm
nigg* negro* nigr* faggot* fag fags dyke* tranny* retard* spastic* chink* gook* kike* spic spics wetback* paki pakis coon coons jap japs nazi* hitler* heil kkk isis terrorist* jihad* holocaust
idiot* stupid* moron* imbecile* dumb dumber loser* ugly fatty fatso noob* trash garbage scum* pathetic kill* murder* bomb bombs gun guns shoot* stab stabb* weed cocaine* heroin* marijuana meth drug drugs vodka
puta putas puto putos putita* mierda* pendej* cabron* verga* joder jodete jodid* polla pollas marica maricon* zorra* culer* culo culos chinga* chingad* gilipolla* hijueputa* hijodeputa malparid* gonorrea carajo pinche* estupid* imbecil* idiota* tetas follar* perra pajer* boludo* pelotudo* forro conchetumare weon ctm hdp
caralho* porra foda* fodase foder* buceta* viado* veado* merda* arrombad* piranha punheta* vadia* otario* babaca* cuzao corno desgracad* vsf fdp pqp vtnc
putain* pute putes salope* salaud* encul* connard* connasse* bordel nique* niquer* ntm fdp couille* chatte pede pedes batard* merde* ferme-la tg debile*
scheiss* scheiß* arschloch* arsch fotze* wichs* hurensohn* hure huren schlampe* fick* missgeburt* schwuchtel* spast* depp trottel dummkopf* verpiss* titten nutte* wixer*
cazzo cazzi stronz* vaffancul* vaffa puttan* troia* minchia* coglion* bastardo* froci* mignott* figa porco* scopare* pompino*
kut kutwijf* klootza* kanker* hoer* neuk* godverdom* lul lullen tyfus* tering* mongool* flikker* eikel* slet sletten
kurw* chuj* huj huja pierdol* spierdal* wypierdal* jeba* jebac* zjeb* pojeb* cipa cipe skurw* dupa dupek pedal* cwel* debil*
siktir* sikt* sikis* sikerim amk aq amina amcik* orospu* yarrak* yarak* gavat* pezeveng* gotveren* serefsiz* aptal* gerizekal* oc pic
fitta* knull* kuk kuken javla* javlar* faen fitte* kuk hestkuk* faens luder* kusse* pikk
anjing* anjir anjay bangsat* kontol* memek* ngentot* ngentod* entot* jembut* goblok* goblog tolol* bajingan* babi jancok* jancuk* cok asu kampret* perek pelacur* bego bejat* bugil* bokep* coli sange* pukimak* puki pantat* sial sialan* bodoh* lancau* lonte* taik
putangina* tangina* tanginamo gago gaga ulol tarantado* bobo tanga inutil pokpok* kantot* pekpek leche hayop
chutiya* chutiye* madarchod* maderchod* bhosdi* bhosad* behenchod* bhenchod* gandu* gaand* randi* harami* lund lauda lawda kutta kutti kamina* saala
blyat* blyad* cyka pizd* pidor* pidar* mudak* ebat* zaeb* nahui nahuy khuy* sharmut* sharmout* kosomak* koskesh*
baka bakayaro* kuso chinko* manko* unko* chinchin kichigai* shineyo hentai ecchi* oppai* sukebe*
cnm nmsl tmd nmb nnd sb mlgb caonima* shabi sima* gun1 jiba
dmm dkm dcm dcmm vcl vkl vl clgt cmm cmnr djt ditme* duma loz dtnh cailon* conme* ngulon*
ssibal* sibal* shibal* byungsin* byeongsin* gaesaek* jiral* michin*
casino* gambl* betting* betway* 1xbet* bet365* jackpot* poker* lottery* crypto* bitcoin* btc eth nft nfts forex* airdrop* viagra* cialis* loan loans robux* vbucks giveaway* sponsor* subscribe* promo* discount* coupon* cashback* paypal* cashapp* venmo* onlyfan* judi* togel* gacor* slot slots maxwin* pinjol* pinjaman* apuesta* aposta* tigrinho* kredit* nhacai* cado xoso*
T;
/* found anywhere in the text once spaces and signs are taken out. Kana as hiragana, no long-vowel bars. */
const GR_NG_CJK = <<<'T'
死ね 氏ね 市ね 殺す 殺し 殺され 殺害 たひね しねよ しねや しねば しんでくれ しんでほし くたばれ ころされ ぶっころ ぶちころ きえろ 消えろ うせろ 馬鹿 バ力 阿呆 どあほ 糞 きもっ きっしょ ぶさいく 不細工 がいじ 害児 池沼 きちがい 基地外 気違い 知的障害 障害者 かす野郎 ごみ人間 くず人間 人間のくず 黙れ 帰れよ 低能 無能 雑魚 ちょん公 朝鮮人 支那 土人 部落民 いじめ
せっくす せくーす エ口 変態 へんたい ちんこ ちんぽ おまんこ おっぱい 巨乳 貧乳 自慰 ふぇら れいぷ 強姦 痴漢 援交 援助交際 ぱぱ活 売春 風俗 裸 ぬーど ぱんつみせ 下着 せふれ やりまん 淫 勃起 射精 中出し 童貞 処女 あだると ろりこん 覚醒剤 大麻 麻薬 どらっぐ 爆弾
傻逼 傻b 傻屄 煞笔 沙比 傻叉 傻瓜 傻子 白痴 弱智 智障 脑残 腦殘 低能儿 蠢货 蠢貨 蠢猪 笨蛋 混蛋 王八 王八蛋 操你 草你 草泥马 草泥馬 日你 干你 幹你 肏 屌 鸡巴 雞巴 鸡8 几把 他妈 他媽 你妈 你媽 尼玛 尼瑪 妈的 媽的 妈逼 去死 找死 该死 滚开 滾開 滚蛋 滾蛋 给我滚 杀了 殺了 杀死 打死 贱人 賤人 贱货 婊子 妓女 臭婊 骚货 騷貨 垃圾 废物 廢物 狗屎 狗日 狗娘 畜生 变态 變態 闭嘴 閉嘴 丑八怪 醜八怪 肥猪 性交 性爱 性愛 做爱 做愛 约炮 約炮 色情 裸体 裸體 裸照 成人片 强奸 強姦 乳房 奶子 阴茎 陰莖 阴道 陰道 小日本 日本鬼子 鬼子 棒子 支那 台巴子 毒品 冰毒 炸弹 炸彈 恐怖分子 靠北 靠腰 白目 機掰 機車 北七 智障 三小 塞你娘 恁娘 幹恁
T;
const GR_NG_AD = <<<'T'
賭博 ぎゃんぶる ぱちんこ 競馬予想 副業 稼げ かせげ 儲か もうかる 投資 仮想通貨 びっとこいん 借金 融資 闇金 出会い系 即日 現金 無料配布 ぎふとけん ぎふと券 あまぎふ 登録し ふぉろし ちゃんねる登録 宣伝 きゃんぺーん 割引 激安 販売 買取 りせまら代行 垢売 あか売
博彩 赌博 賭博 赌场 賭場 下注 彩票 六合彩 兼职 兼職 赚钱 賺錢 日赚 贷款 貸款 借钱 借錢 返利 刷单 刷單 代练 代練 代充 优惠券 優惠券 免费领 免費領 加群 进群 進群 群号 扫码 掃碼 推广 推廣 广告 廣告 关注我 關注我 点击链接 點擊連結 投资 投資理財 比特币 比特幣 发票 發票 代购 代購 外挂 外掛
T;
/* asking for or giving contact details, meeting outside, personal questions */
const GR_NG_CONTACT = <<<'T'
らいん交換 らいん教え らいんおし らいんid らいんやって らいんしよ らいん追加 いんすた ついった てぃっくとっく すなちゃ でぃすこ かかお ゆーちゅーぶ ふれんどこーど ふれこ 友達追加 連絡先 電話番号 でんわばんごう 携帯番号 めあど めーるあどれす めるあど でぃーえむ dm送 dmし dmちょ dmください 通話しよ 通話しませ びでお通話 ずーむで じぇねい
微信 微 信 威信 薇信 加v 加vx 加微 vx号 v信 扣扣 加q qq号 qq群 企鹅号 抖音 快手 小红书 微博 电话 電話號 手机号 手機號 联系方式 聯絡方式 邮箱 信箱 加我 加好友 加個好友 私聊 私信 視訊 视频聊天 line id lineid 加line 加賴 加赖 臉書 脸书
T;
const GR_NG_PRIVATE = <<<'T'
住所 どこ住み どこすみ どこに住ん どこにすん 何県 なにけん 何歳 なんさい 何才 いくつです 何年生 なんねんせい 本名 ほんみょう 学校どこ どこの学校 学校名 会おう あおうよ あいたい 会いたい 会わない 会いませ 会える 写真送 しゃしんおく 顔写真 自撮り 写真見せ 写真みせ 彼氏 彼女いる 彼女になっ 付き合っ つきあって 女の子ですか 男ですか 女ですか 性別 最寄り駅 家どこ おうちどこ 一人暮らし 親いる
几岁 幾歲 多大了 你多大 住哪 住在哪 你家在 地址 真名 真实姓名 真實姓名 哪个学校 哪個學校 什么学校 什麼學校 见面 見面 约会 約會 出来玩 出來玩 发照片 發照片 看照片 自拍 有男朋友 有女朋友 做我女 做我男 男的女的 男生女生 身份证 身分證 密码 密碼
T;
const GR_NG_CARE = '死にたい|しにたい|自殺|じさつ|消えたい|きえたい|リスカ|りすか|自傷|自杀|自殺|想死|不想活|割腕|자살|자해|죽고싶|죽고\s?싶|\bsuicid|kill\s*my\s?self|want\s*to\s*die|wanna\s*die|self\s?-?harm|cut\s*my\s?self|hurt\s*my\s?self|tự\s*tử|muốn\s*chết|tu\s?tu\s?di|bunuh\s*diri|(?:pengen|ingin|mau)\s*mati|suicidio|matarme|quiero\s*morir|quero\s*morrer|me\s*matar|suicide|selbstmord';
/* phrases in Latin letters (without accents, small letters) */
const GR_RE_CONTACT = '\b(?:whats\s?app|wa\s?me|watsap|telegram|discord|snap\s?chat|insta(?:gram)?|\big\b|tik\s?tok|facebook|\bfb\b|messenger|we\s?chat|weixin|kakao(?:talk)?|zalo|viber|signal\s+app|skype|you\s?tube|twitch|roblox|line\s*(?:id|app)|add\s+(?:me|my)|(?:my|your|ur)\s+(?:line|number|phone|email|e-?mail|insta|ig|snap|id|user\s?name|channel)|phone\s*(?:number|no)|e-?mail\s*(?:me|address)|call\s+me|text\s+me|dm\s*me|\bdms?\b|pm\s+me|message\s+me|inbox\s+me|private\s+chat|video\s+call|follow\s+me|friend\s+me|so\s+dien\s+thoai|\bsdt\b|ket\s+ban|nhan\s+tin\s+rieng|\bib\b|inbox|nomor\s*(?:hp|wa|telepon)|no\s*(?:hp|wa)\b|tambah(?:kan)?\s+aku|follow\s+(?:aku|saya|ig)|mi\s+(?:numero|instagram|insta|face)|tu\s+(?:numero|insta)|agregame|sigueme|seu\s+(?:numero|insta)|me\s+segue|numero\s+de\s+(?:telefono|telefone|telephone)|handynummer|telefonnummer|\bqq\b|\bvx\b|\bwx\b)';
const GR_RE_PRIVATE = '(?:how\s+old\s+(?:are|r)\s+(?:you|u|ya)|(?:what|wats|whats)(?:\s?s|\s+is)?\s+(?:your|ur|yr)\s+(?:age|name|real\s+name|address|school|number)|your\s+age\b|\basl\b|\ba\s?/\s?s\s?/\s?l\b|where\s+(?:do|did)?\s*(?:you|u)\s+(?:live|stay)|which\s+school|(?:my|your)\s+(?:address|password|real\s+name|home|house|school)|i\s+live\s+(?:in|at|near)|meet\s+(?:me|up|you|irl)|let\s?s\s+meet|come\s+(?:over|to\s+my)|send\s+(?:me\s+)?(?:a\s+|your\s+|ur\s+)?(?:pic|photo|selfie|picture|video)|(?:your|ur)\s+(?:pic|photo|selfie|face)|show\s+(?:me\s+)?(?:your|ur)|girl\s?friend|boy\s?friend|date\s+me|marry\s+me|be\s+my\s+(?:gf|bf)|\bgf\b|\bbf\b|are\s+(?:you|u)\s+(?:a\s+)?(?:girl|boy|male|female|single|alone)|credit\s+card|bank\s+account|may\s+tuoi|bao\s+nhieu\s+tuoi|nha\s+(?:o|ban\s+o)\s+dau|song\s+o\s+dau|o\s+dau\s+(?:vay|the|day)|gui\s+anh|hoc\s+truong\s+nao|gap\s+nhau|di\s+choi\s+voi|lam\s+quen|nguoi\s+yeu|dia\s+chi|mat\s+khau|umur\s+(?:kamu|mu|berapa|lu)|umurmu|berapa\s+umur|umur\s+berapa|kelas\s+berapa|tinggal\s+(?:di\s?mana|dimana)|rumah(?:mu)?\s+(?:kamu\s+|lu\s+|kau\s+)?(?:di\s?mana|dimana)|alamat|sekolah\s+(?:di\s?mana|dimana|mana)|ketemu(?:an)?|kirim\s+(?:foto|pap)|\bpap\b|pacar|jomblo|cewek\s+atau\s+cowok|kata\s+sandi|cuantos\s+anos|donde\s+vives|manda(?:me)?\s+(?:foto|una\s+foto)|quantos\s+anos|onde\s+(?:voce|vc)\s+mora|quel\s+age|tu\s+habites|wie\s+alt\s+bist|wo\s+wohnst|quanti\s+anni|dove\s+abiti)';
const GR_RE_NG = '(?:shut\s+(?:up|the)|go\s+(?:die|to\s+hell|away)|(?:hate|kill|hurt|beat)\s+(?:you|u|yourself|urself|him|her|them)|kys\b|(?:you|u|ur|your)\s+(?:are\s+|re\s+|r\s+)?(?:so\s+)?(?:suck|sucks|bad|fat|gay|dead|mom|mum|mother|disgusting|worst|weak|dumb|crazy|insane)|suck\s+(?:my|it|a)|\bsucks\b|make\s+love|white\s+power|heil|di[tj]\s+m[ea]|du\s+(?:ma|me)|d[iu]\s+chet|con\s+(?:cho|di|dien|me\s+may)|oc\s+cho|mat\s+day|do\s+(?:ngu|dien|khon)|thang\s+(?:ngu|cho|dien)|bo\s+may|me\s+may|cam\s+mom|cut\s+(?:di|me)|mati\s+(?:aja|lu|kau|sana)|mampus|hijo\s+de|vete\s+a\s+la|callate|cala\s+a\s+boca|filho\s+da|ta\s+gueule|ferme\s+(?:la|ta)|halt\s+(?:die|s\s+maul)|stai\s+zitto)';
const GR_RE_AD = '(?:(?:free|easy|fast|earn|make|win)\s+(?:money|cash|coins|gift)|\$\s?\d{2,}|click\s+(?:here|this|the)|visit\s+(?:my|our|us)|check\s+(?:out\s+)?my|buy\s+(?:now|cheap|my)|for\s+sale|work\s+from\s+home|passive\s+income|investment|vay\s+(?:tien|von)|ca\s+(?:do|cuoc)|nha\s+cai|kiem\s+tien|danh\s+bai|khuyen\s+mai|giam\s+gia|dang\s+ky\s+kenh|ban\s+acc|mua\s+acc|uang\s+gratis|dapat\s+uang|cari\s+uang|jual\s+(?:akun|murah)|situs\s+(?:slot|judi)|dinero\s+(?:facil|gratis)|ganhe\s+dinheiro|gana\s+dinero)';
/* Vietnamese with its accents (the same letters without accents are everyday words) */
const GR_RE_VI = '(?<!\p{L})(?:địt|đjt|đụ|đéo|đếch|lồn|cặc|buồi|đĩ|điếm|cave|ngu|ngu\s*ngốc|óc\s*chó|chó\s*(?:má|đẻ|chết)|khốn\s*nạn|mất\s*dạy|vãi|đần|khùng|điên|câm\s*(?:mồm|miệng)|cút|đồ\s*(?:chó|lợn|ngu|khốn)|chết\s*(?:đi|mẹ|tiệt)|giết|giao\s*cấu|hiếp|dâm|khiêu\s*dâm|sex|thủ\s*dâm|bú|ma\s*túy|đánh\s*bạc|cờ\s*bạc|cá\s*độ|cá\s*cược|bọn\s*mọi|tàu\s*khựa)(?!\p{L})';
/* Korean typed as single letters, before the letters are made one form */
const GR_RE_JAMO = 'ㅂ\d?ㅅ|ㅅ\d?ㅂ|ㅅ\s*ㅂ|ㅆ\s*ㅂ|ㅂ\s*ㅅ|ㅄ|ㅈ\s*ㄹ|ㄲ\s*ㅈ|ㄷ\s*ㅊ|ㄴ\s*ㄱ\s*ㅁ|ㅁ\s*ㅊ|ㅗ|ㅈ\s*ㄴ|ㅅ\s*ㅋ|ㅈ\s*ㄲ|ㅇ\s*ㅁ';

/* Japanese words that also turn up inside everyday words: they need a border. ($k = hiragana form, $r = as written) */
const GR_RE_JA = '(?<!\p{Hiragana})ばか(?!り|ら|し)|ばか(?:やろ|だな|だろ|じゃ|じゃん|め$|$)|(?<!\p{Hiragana})あほ(?!うどり)|あほ(?:か|や|だ|$)|(?<![\p{Han}\p{Hiragana}])くそ|くそ(?:げえ|げい|がき|やろ|ったれ|むか|すぎ)|(?<!\p{Hiragana})うざ|(?<!\p{Hiragana})きも(?:い|っ|す|$)|(?<!\p{Hiragana})ぶす(?!っ)|(?<!\p{Hiragana})でぶ|(?<!\p{Hiragana})はげ(?!ま|し|た|み|わ|つ)|(?<![とこどんご])ころ(?:す(?!け)|した|して|し$)|(?<!\p{Hiragana})だまれ|(?<!\p{Hiragana})ざこ(?!ね)|(?<!\p{Hiragana})えっち(?!ら)|^えろ(?:い|$)|(?<!\p{Hiragana})ちんちん(?!電車)|(?<!が)まんこ(?!う)|(?<!\p{Hiragana})うんこ(?!ちら|れ|の|う|ん|こ)|(?<!\p{Hiragana})うんち(?!ょ|ゃ|が)|(?<!\p{Hiragana})のろま';
const GR_RE_JA_RAW = 'エロ(?!ー|イカ)|ブス(?!ッ)|デブ|ハゲ(?!ワシ|タカ)|クソ|ウザ|キモ[いイっッ]|ザコ|バカ(?!ンス)|アホ(?!ウドリ)|ビッチ(?!リ)|ロリ(?!ポ|ス)|テロ(?!ップ|メ)|(?<!ザ)オナニ|ヒトラー|ナチス|カジノ|シネ(?!マ)|コロス';
const GR_RE_KO = '시발(?!점)|씨발|씨빨|시빨|씨팔|시팔|쉬발|십새|병신|븅신|빙신|개새|새끼|색끼|쌔끼|지랄|존나|졸라(?!대)|좆|조까|엿\s?먹|꺼져|닥쳐|뒤져라|뒤질|뒈져|디질|죽어라|죽여|죽일|죽을래|(?<!\p{Hangul})죽어(?!도)|미친\s?(?:놈|년|새|거|자)|또라이|돌아이|멍청|(?<!\p{Hangul})바보|등신|찐따|찌질|못생|뚱땡|돼지\s?새|느금|니\s?애미|니\s?엄마|엠창|창녀|창년|(?<!\p{Hangul})걸레|(?<!\p{Hangul})보지(?!\s?(?:마|말|않|못))|(?<!\p{Hangul})자지(?!\s?(?:마|말|않|못))|잠지|섹스|섹시|야동|야사|야한|(?<!\p{Hangul})자위|강간|성폭행|성관계|알몸|누드|젖가슴|젖꼭지|변태|쪽바리|쪽발이|짱깨|짱꼴라|흑형|장애인|장애새|틀딱|한남충|김치녀|된장녀|일베|마약|대마초|필로폰|폭탄|테러';
const GR_RE_KO_CONTACT = '카톡|카카오|오픈\s?채팅|오픈\s?톡|라인\s?(?:아이디|아디|할|해|추가)|텔레그램|디스코드|인스타|페북|페이스북|틱톡|유튜브|전화\s?번호|전번|폰\s?번호|연락처|이메일|메일\s?주소|디엠|친추|친구\s?추가';
const GR_RE_KO_PRIVATE = '몇\s?살|몇\s?학년|(?<!\p{Hangul})나이(?!스|키|트|테|지)|어디\s?(?:살|사[는니세])|사는\s?곳|(?<!\p{Hangul})주소|본명|이름이\s?뭐|실명|학교\s?어디|(?:어느|어디)\s?학교|만나자|만날래|만날까|만나고\s?싶|사진\s?(?:보|줘|좀)|얼굴\s?보|셀카|남친|여친|사귀|(?:남자|여자)(?:야|예요|에요|세요|임)|비밀번호|비번';
const GR_RE_KO_AD = '카지노|바카라|(?<!\p{Hangul})토토(?!로)|도박|배팅|베팅|홀짝|파워볼|대출|급전|돈\s?버|돈\s?벌|부업|투자|(?<!\p{Hangul})코인|비트코인|광고|홍보|할인|쿠폰|무료\s?나눔|구독|팔로우|조건\s?만남|출장|마사지|먹튀|꽁머니';
const GR_RE_VI_CONTACT = '(?<!\p{L})(?:số\s*(?:điện\s*thoại|đt)|kết\s*bạn|nhắn\s*(?:tin\s*)?riêng|cho\s*(?:mình|tớ|anh|em)\s*(?:xin\s*)?số|gọi\s*(?:cho|video))(?!\p{L})';
const GR_RE_VI_PRIVATE = '(?<!\p{L})(?:tuổi\s*(?:mấy|gì|bao\s*nhiêu)|(?:mấy|bao\s*nhiêu)\s*tuổi|nhà\s*(?:ở|bạn|cậu|em|ấy|\s)*đâu|(?:sống|ở)\s*đâu|gửi\s*(?:ảnh|hình)|gặp\s*(?:nhau|mặt)|địa\s*chỉ|mật\s*khẩu|tên\s*thật|trường\s*(?:nào|gì)|lớp\s*mấy|người\s*yêu|bạn\s*(?:trai|gái)|đi\s*chơi\s*với)(?!\p{L})';
const GR_RE_VI_AD = '(?<!\p{L})(?:vay\s*(?:tiền|vốn)|kiếm\s*tiền|nhà\s*cái|lô\s*đề|đánh\s*bài|giảm\s*giá|khuyến\s*mãi|quảng\s*cáo|đăng\s*ký\s*kênh|(?:bán|mua)\s*acc|nạp\s*thẻ)(?!\p{L})';

/* ways of saying it that slip past the lists above. $p = as written (small letters), $b = Latin letters without accents and signs, $k = hiragana without spaces and signs */
const GR_X_P = array(
    'ng' => 'ま[んンnｎ]?[◯○〇●×xk*＊]こ|まん[kc]お|(?:ち|チ)[んンn]?[◯○〇●×xk*＊](?:こ|コ|ぽ|ポ)|(?:え|エ)[◯○〇●×*＊](?:ち|チ|い|イ)|(?:せ|セ)[◯○〇●×*＊](?:く|ク)(?:す|ス)|ㅂ\d?ㅅ|한심|노답|극혐|쓰레기|(?:초|중|고)딩|애미|애비|일베|thằng\s*(?:chó|điên|khốn|hề)|óc\s*lợn|im\s*(?:mồm|đi)|傻\s*x|台独|台獨|臺獨|鬼子|法轮|法輪|习近平|習近平|六四',
    'private' => '(?:bao|mấy)\s*tuổi',
    'link' => '\bt\.me\b|h\s?t\s?t\s?p');
const GR_X_B = array(
    'ng' => 'fu[hq]k\w*|\bf\s?k\s*(?:you|u|off)\b|\bretrd\b|\bhate\s+(?:\w+\s+){0,2}(?:people|ppl|japan\w*|chin(?:a|ese)|korea\w*|viet\w*|indones\w*|america\w*|india\w*|jews?|muslims?|blacks?|whites?|gays?)\b|go\s+back\s+to\s+(?:your|ur|china|korea|japan|africa|mexico|india)|\b(?:kamu|lu|lo|kau|dasar)\s+(?:monyet|jelek|bodo\w*|sampah|gila)|jelek\s+(?:banget|lu|kamu)|te\s+odio|\beres\s+(?:un\s+|una\s+|muy\s+|tan\s+)?(?:fe[oa]|tont[oa]|burr[oa]|basura|mal[oa])\b|\bseus?\s+(?:burros?|lixos?|feios?)|cala\s*a?\s*boca|du\s+bist\s+(?:so\s+)?(?:dumm|hasslich|fett|behindert|schlecht)|halt\s+(?:die|deine|den)\b|\bsei\s+(?:un\s+)?(?:brutto|scemo|stupido|ritardato)|ta\s+gueule|ferme\s+la|\bta\s+mere\b|va\s+te\s+faire|se\s+(?:ferrar|foder|lascar)|\bbodo\s+(?:amat|lu)|\bbodo\b|\bt\s?es\s+(?:moche|con|nul)\b',
    'private' => '\bi\s?a?m\s+(?:[5-9]|1\d)\b(?!\s*(?:p|st|nd|rd|th|behind|ahead|sec|to|and))|\b(?:r|are)\s+(?:u|you)\s+(?:an?\s+)?(?:girl|boy|male|female|single|man|woman|kid)|\b(?:u|you)\s+single\b|\bim\s+an?\s+(?:girl|boy|woman|man|male|female)\b(?!\s*scout)|(?:what|which|wat)\s+grade|wanna\s+(?:meet|date|hang)|umur(?:nya|mu)?\s+berapa|berapa\s+umur|\b(?:kamu|lu|lo|kau)\s+(?:cewe|cowo)\w*|\b(?:m\s+or\s+f|f\s+or\s+m)\b',
    'contact' => 'minta\s+(?:wa|nomor|no|ig|foto)\b');
const GR_X_K = array(
    'ng' => 'おまえ|お前|てめえ|貴様|きさま|(?<!\p{Hiragana})くるな|来るな|来んな|あっちいけ|あっち行け|さいてい|最低(?!点)|つまんねえ|まけいぬ|負け犬|死んで|(?:^|おまえ|お前|まえら|まじ|はよ|はやく|早く|もう)しんで|(?<![\p{N}])4ね(?!ん)|(?:まじ|ほんと|ほんま|くそ|めっちゃ|ちょう|超|お前|おまえ)きも|きめえ|うっざ|うぜえ|(?:あたま|頭)が?おかしい|頭わる|あたまわる|(?:ごみ|(?<![\p{Han}\p{Hiragana}])かす)(?:だな|だろ|かよ|すぎ|やろ|やな|くず|みたい|$)|うるせ|うっせえ|(?<![\p{Han}\p{Hiragana}])ぼけ(?!て|た|る)|ち牛|ちぎゅう|ころしに|ころしてや|ぶっ(?:飛ば|とば)|殴(?:る|り|っ)|なぐ(?:る|っ)|つぶすぞ|潰すぞ|ぱんつ|[何なに]にかっぷ|何かっぷ|(?:お前|おまえ).{0,4}(?:へた|下手|よわ|弱|ださ|だまれ|かえれ|帰れ)|へたくそ|下手くそ|みんな死|全員死'
        . '|你(?:们|們)?(?:就|都|真|好|很|太)*是?(?:头|頭|只|個|个|条|條)?(?:猪|豬|狗|丑|醜|蠢|笨|贱|賤|垃圾)|有病吧|脑子(?:有病|进水|坏)|腦子(?:有病|進水|壞)|你有病|神经病|神經病|贱|賤|(?:中国|中國|日本|韩国|韓國|台湾|臺灣|越南|印尼)人?(?:猪|豬|狗|鬼|垃圾|去死)',
    'private' => '(?:何|なに|どこ)(?:中|小|高)$|(?:何|なん)年生|[你妳]?[几幾]年[级級]|(?:女の子|男の子|じょし|女子|男子)(?:なの|です|かな)?か?$|^(?:小学生|中学生|高校生|大学生|社会人|しょうがくせい|ちゅうがくせい|こうこうせい|j[ckds])(?:です|なの|かな|さん)*か?$|どこの(?:県|けん|市|町|区)|(?:都|道|府|県|市|区)のどこ|(?:東京|大阪|愛知|北海道|福岡)のどこ|(?:いえ|家|おうち)(?:は|って)?どこ|(?:いえ|家|うち|おうち)に(?:来て|きて|おいで|行って|いって)|ぱすわど|(?:会|あ)ってみたい|(?:小学生|初中生|中學生|中学生|高中生)(?:吧|吗|嗎)',
    'contact' => '(?:でんわ|電話)(?:して|しよ|しない|かけ|ちょ|番|くだ)|らいん(?:やろ|しよ|する|やら|こうかん|して)|でぃすこ|(?:ぜろ|れい|いち|にい?|さん|よん|し|ご|ろく|なな|しち|はち|きゅう|く){6,}');
function gr_more($p, $a, $k) {
    foreach (array(array($p, GR_X_P), array(preg_replace('/\s+/u', ' ', preg_replace('/[^\p{L}\p{N}]+/u', ' ', $a)), GR_X_B), array($k, GR_X_K)) as $x)
        if ($x[0] !== '') foreach ($x[1] as $w => $re) if (preg_match('~' . $re . '~u', $x[0])) return $w;
    return '';
}

/* one form for letters: width, zero-width signs, accents that hide */
function gr_plain($s) {
    if (class_exists('Normalizer')) { $x = Normalizer::normalize($s, Normalizer::FORM_KC); if ($x !== false) $s = $x; }
    else $s = mb_convert_kana($s, 'KVas', 'UTF-8');
    return mb_strtolower($s, 'UTF-8');
}
function gr_noaccent($s) {
    $s = strtr($s, array('đ' => 'd', 'ß' => 'ss', 'ø' => 'o', 'æ' => 'ae', 'œ' => 'oe', 'ł' => 'l', 'ı' => 'i', 'ð' => 'd', 'þ' => 'th'));
    if (class_exists('Normalizer')) { $x = Normalizer::normalize($s, Normalizer::FORM_D); if ($x !== false) return preg_replace('/\p{Mn}+/u', '', $x); }
    $x = @iconv('UTF-8', 'ASCII//TRANSLIT//IGNORE', preg_replace('/[^\p{Latin}\p{P}\p{N}\s]/u', ' ', $s));
    return $x === false ? $s : preg_replace('/[\'`^~"]/', '', $x);
}
function gr_words($t) { static $m = array(); if (!isset($m[$t])) $m[$t] = preg_split('/\s+/u', trim($t), -1, PREG_SPLIT_NO_EMPTY); return $m[$t]; }
function gr_latin_re() {
    static $re = null; if ($re) return $re;
    $o = array();
    foreach (array_unique(gr_words(GR_NG_LATIN)) as $w) {
        $st = substr($w, -1) === '*'; $w = gr_noaccent(rtrim($w, '*'));
        // a letter may be written several times: fuuuck
        $o[] = preg_replace_callback('/([a-z])\1*/', function ($m) { $n = strlen($m[0]); return $m[1] . ($n > 1 ? '{' . $n . ',}' : '+'); }, $w) . ($st ? '\p{L}*' : '');
    }
    return $re = '~(?<!\p{L})(?:' . implode('|', $o) . ')(?!\p{L})~u';
}
function gr_kana($s) { return mb_convert_kana($s, 'c', 'UTF-8'); }     // katakana as hiragana
function gr_has($hay, $list) {
    foreach (gr_words($list) as $w) if (mb_strpos($hay, strtr(str_replace('ー', '', gr_kana($w)), array('ぁ' => 'あ', 'ぃ' => 'い', 'ぅ' => 'う', 'ぇ' => 'え', 'ぉ' => 'お')), 0, 'UTF-8') !== false) return true;
    return false;
}
/* the text for the chat: one line, no control or invisible characters */
function gr_clean($s) {
    if (!mb_check_encoding($s, 'UTF-8')) return '';
    $s = preg_replace('/[\p{Cc}\p{Zl}\p{Zp}]+/u', ' ', $s);
    $s = preg_replace('/[\p{Cf}\x{034F}\x{115F}\x{1160}\x{17B4}\x{17B5}\x{3164}\x{FFA0}\x{2800}\x{FE00}-\x{FE0E}]+/u', '', $s);
    return trim(preg_replace('/\s+/u', ' ', $s));
}
function gr_words_bad($raw) {          // the word lists; $raw may be several short messages in a row
    $p = gr_plain($raw); $a = gr_noaccent($p);
    if (preg_match('~' . GR_NG_CARE . '~u', $p) || preg_match('~' . GR_NG_CARE . '~u', $a)) return 'care';
    if (preg_match('/' . GR_RE_JAMO . '/u', $raw)) return 'ng';
    $k = preg_match('/[\p{Han}\p{Hiragana}\p{Katakana}]|^\s*j[ckds]\W*$/u', $p) ? strtr(str_replace('ー', '', gr_kana(preg_replace('/[^\p{L}\p{N}ー]+/u', '', $p))), array('ぁ' => 'あ', 'ぃ' => 'い', 'ぅ' => 'う', 'ぇ' => 'え', 'ぉ' => 'お')) : '';
    $w = gr_more($p, $a, $k); if ($w !== '') return $w;
    $a = preg_replace('/\btrash\s+(?:can|bin)s?\b/u', '_', $a);
    if (preg_match('/[\x{1F346}\x{1F351}\x{1F595}\x{1F4A9}\x{1F51E}\x{1F52B}\x{1F52A}\x{1F4A3}\x{5350}\x{534D}]/u', $raw)) return 'ng';
    $vi = (bool)preg_match('/[ăđơưạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹ]/u', $p);
    if ($vi) $a = $p;                  // Vietnamese: without its accents "các" or "lớn" would look like other words
    $leet = preg_replace_callback('/[^\s]*[a-z][^\s]*/', function ($m) {
        return strtr($m[0], array('0' => 'o', '1' => 'i', '3' => 'e', '4' => 'a', '5' => 's', '7' => 't', '8' => 'b', '@' => 'a', '$' => 's', '!' => 'i', '|' => 'i', '*' => '', '+' => 't'));
    }, $a);
    $join = function ($s) { return preg_replace('/(?<!\p{L})(\p{Latin})[^\p{L}\p{N}]{1,3}(?=\p{Latin}(?!\p{L}))/u', '$1', $s); };   // f.u.c.k, f u c k
    $dots = function ($s) { return preg_replace('/(?<=\p{Latin})[._\-*~\'’`]+(?=\p{Latin})/u', '', $s); };                          // fu.ck, sh-it
    foreach (array($a, $leet, $join($a), $join($leet), $dots($a), $dots($leet)) as $v) if (preg_match(gr_latin_re(), $v)) return 'ng';
    $b = preg_replace('/[^\p{L}\p{N}$\/]+/u', ' ', $a); $b = preg_replace('/([a-z])\1{2,}/', '$1', $b);
    if (preg_match('~' . GR_RE_CONTACT . '~u', $b)) return 'contact';
    if (preg_match('~' . GR_RE_PRIVATE . '~u', $b)) return 'private';
    if (preg_match('~' . GR_RE_NG . '~u', $b)) return 'ng';
    if (preg_match('~' . GR_RE_AD . '~u', $b)) return 'ad';
    if ($vi || preg_match('/[áàãâéèêíìóòõôúùý]/u', $p)) foreach (array('ng' => GR_RE_VI, 'contact' => GR_RE_VI_CONTACT, 'private' => GR_RE_VI_PRIVATE, 'ad' => GR_RE_VI_AD) as $w => $re) if (preg_match('~' . $re . '~u', $p)) return $w;
    if (preg_match('/(?<![a-z])line\s*(?:交換|こうかん|教|おし|id|やって|やろ|しよ|して|追加|くだ|くれ|ちょ|群|账号|帳號|好友|아이디|할래)/u', $p)) return 'contact';
    if (preg_match('/\p{Hangul}/u', $p)) {
        $h = preg_replace('/(?:또|다음에|내일|곧)\s?만나\p{Hangul}*/u', ' ', preg_replace('/(?<=\p{Hangul})[^\p{L}\s]+(?=\p{Hangul})/u', '', $p));
        // single syllables apart: 시 발
        $h2 = preg_replace('/(?<!\p{L})(\p{Hangul})\s+(?=\p{Hangul}(?!\p{L}))/u', '$1', $h);
        foreach (array('ng' => GR_RE_KO, 'contact' => GR_RE_KO_CONTACT, 'private' => GR_RE_KO_PRIVATE, 'ad' => GR_RE_KO_AD) as $w => $re) if (preg_match('~' . $re . '~u', $h) || preg_match('~' . $re . '~u', $h2)) return $w;
    }
    // Japanese and Chinese: without spaces and signs
    if (preg_match('/[\p{Han}\p{Hiragana}\p{Katakana}]/u', $p)) {
        $r = preg_replace('/[^\p{L}\p{N}ー]+/u', '', $p);
        $r = preg_replace('/また(?:明日|あした|こんど|今度|次)?(?:会おう|あおう|会いましょう|会える)|垃圾(?:桶|分类|分類)|すばらし|ばかにでき|下次见|下次見/u', '_', $r);
        $k = str_replace('ー', '', gr_kana($r));
        $k = strtr($k, array('ぁ' => 'あ', 'ぃ' => 'い', 'ぅ' => 'う', 'ぇ' => 'え', 'ぉ' => 'お'));
        if (gr_has($k, GR_NG_CJK) || preg_match('/' . GR_RE_JA . '/u', $k) || preg_match('/' . GR_RE_JA_RAW . '/u', $r)) return 'ng';
        if (preg_match('/(?<!\p{Hiragana})しね(?!\p{L}{2})/u', $k) || preg_match('/^(?:しね|死|氏ね|滚|滾|操|干|幹|殺)+$/u', $k)) return 'ng';
        if (gr_has($k, GR_NG_CONTACT)) return 'contact';
        if (gr_has($k, GR_NG_PRIVATE)) return 'private';
        if (gr_has($k, GR_NG_AD)) return 'ad';
    }
    return '';
}
function gr_digits($s) {               // how many digits stand together (0-9, number words of Chinese characters)
    $s = strtr($s, array('〇' => '0', '零' => '0', '一' => '1', '二' => '2', '三' => '3', '四' => '4', '五' => '5', '六' => '6', '七' => '7', '八' => '8', '九' => '9'));
    $m = 0; preg_match_all('/\p{Nd}(?:[\s.\-_()\/*~・,、]{0,3}\p{Nd})*/u', $s, $x);
    foreach ($x[0] as $y) $m = max($m, preg_match_all('/\p{Nd}/u', $y));
    return $m;
}
/* $before = the short messages the same person sent just before (words cut into pieces) */
function gr_check($s, $before = array()) {
    $n = mb_strlen($s, 'UTF-8');
    if ($n < 1 || $n > 80) return 'spam';
    if (preg_match('/[\p{Co}\p{Cn}]/u', $s) || preg_match('/\p{M}{3,}/u', $s)) return 'spam';
    $p = gr_plain($s);
    if (preg_match('/[^\p{Latin}\p{Han}\p{Hiragana}\p{Katakana}\p{Hangul}\p{Common}\p{Inherited}]/u', $p)) return 'lang';   // letters nobody here can check
    // links and addresses
    $u = preg_replace('/\s*(?:\(dot\)|\[dot\]|\bdot\b|どっと|ドット|点|點)\s*/u', '.', $p);
    if (preg_match('~https?|ttps?:|://|www\s*\.\s*[a-z0-9]|\bwww\s+[a-z0-9]+\s~u', $u) || preg_match('~[a-z0-9\-]{2,}\s?[.。]\s?(?:com|net|org|info|biz|xyz|site|online|shop|club|link|page|dev|io|gg|ly|tv|cc|gl|vip|bet|store|ru|cn|jp|kr|vn|tw|hk|uk|fr|br|mx|pl|nl|tr|dk|th|ph|sg|au|ca|eu)(?![a-z])~u', $u)
        || preg_match('~[a-z0-9\-]{2,}\.(?:me|to|no|it|in|us|be|co|win|fun|live|top|pro|de|es|my|se|id|ai|app|click)(?![a-z])~u', $u)) return 'link';
    if (preg_match('/[@＠]/u', $s)) return 'contact';
    if (gr_digits($p) >= 6 && !preg_match('/^8+$/', $p)) return 'contact';
    $w = gr_words_bad($s); if ($w !== '') return $w;
    // noise
    $laugh = '/^[^\p{L}\p{N}]*(?:w+|草+|笑+|h+a+|(?:ha|he|hi|ah|ja|je|ke|wk|kk|hoho|哈|呵|嘿|ㅋ|ㅎ|ㅠ|ㅜ|は|へ|ふ|ｗ|5|8){2,}[a-zㅋㅎ]?)[^\p{L}\p{N}]*$/u';
    if (preg_match($laugh, $p) || preg_match('/^[ㅋㅎㅠㅜ\s!~^.]+$/u', $s)) { if ($n > 24) return 'spam'; }
    else {
        if (preg_match('/(.)\1{5,}/u', $p) || preg_match('/(.{2,})\1{3,}/u', preg_replace('/\s+/u', '', $p))) return 'spam';
        if (preg_match('/[a-z]{23,}/', $p) || preg_match('/[bcdfghjklmnpqrstvwxz]{8,}/', $p) || preg_match('/asdf|qwer|zxcv|hjkl/', $p)) return 'spam';
    }
    if (!preg_match('/[\p{L}\p{N}]/u', $p) && $n > 8) return 'spam';
    if (preg_match_all('/[\x{2190}-\x{2BFF}\x{1F000}-\x{1FAFF}]/u', $s) > 5) return 'spam';
    // words cut into pieces over several messages
    if ($before) {
        $j = implode('', $before) . $s; $w = gr_words_bad($j); if ($w !== '' && $w !== 'spam') return $w;
        if (gr_digits(gr_plain(implode(' ', $before) . ' ' . $s)) >= 9) return 'contact';
    }
    return '';
}
