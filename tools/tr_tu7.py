# -*- coding: utf-8 -*-
"""Türkçe 7–8. sınıf。"""
from tr_tur import I, S5
import tr_tur_gen as G

# ------------------------------------------------------------ 7. sınıf
FIIL_ANLAM = {"iş fiilleri": ["kesmek", "okumak", "yazmak", "atmak", "silmek", "içmek", "boyamak", "taşımak", "yıkamak", "dikmek", "açmak", "toplamak"],
              "durum fiilleri": ["uyumak", "oturmak", "koşmak", "gülmek", "ağlamak", "yürümek", "susmak", "dinlenmek", "uzanmak", "durmak", "yatmak", "gezinmek"],
              "oluş fiilleri": ["büyümek", "sararmak", "kızarmak", "acıkmak", "yaşlanmak", "solmak", "paslanmak", "çürümek", "ağarmak", "olgunlaşmak", "uzamak", "eskimek"]}
FIIL_ANLAM_P = [("Öznenin bir nesne üzerinde yaptığı işi bildiren fiiller", "iş fiilleri"), ("Öznenin içinde bulunduğu durumu bildiren, nesne almayan fiiller", "durum fiilleri"),
                ("Zamanla kendiliğinden gerçekleşen değişimi bildiren fiiller", "oluş fiilleri"), ("‘Onu ___’ diyebildiğimiz fiiller", "iş fiilleri"),
                ("Kendiliğinden, süreç içinde olan fiiller", "oluş fiilleri"), ("Öznenin yalnız kendisini ilgilendiren hareket ya da durum", "durum fiilleri")]
FIIL_S = [("Yapraklar sonbaharda <u>sarardı</u>.", "oluş fiili"), ("Annem çamaşırları <u>yıkadı</u>.", "iş fiili"), ("Bebek beşikte <u>uyuyor</u>.", "durum fiili"),
          ("Çocuk çok çabuk <u>büyüdü</u>.", "oluş fiili"), ("Babam odunları <u>kesti</u>.", "iş fiili"), ("Dedem bankta <u>oturuyor</u>.", "durum fiili"),
          ("Demir kapı yağmurda <u>paslandı</u>.", "oluş fiili"), ("Kardeşim mektubu <u>yazdı</u>.", "iş fiili"), ("Çocuklar bahçede <u>koşuyor</u>.", "durum fiili"),
          ("Çiçekler vazoda <u>soldu</u>.", "oluş fiili"), ("Ali kapıyı <u>açtı</u>.", "iş fiili"), ("Öğrenciler sınıfta <u>susuyor</u>.", "durum fiili"),
          ("Elmalar dalında <u>kızardı</u>.", "oluş fiili"), ("Ayşe odasını <u>topladı</u>.", "iş fiili"), ("Kedi kanepede <u>uzandı</u>.", "durum fiili"),
          ("Saçları zamanla <u>ağardı</u>.", "oluş fiili"), ("Çocuk topu <u>attı</u>.", "iş fiili"), ("Bebek birden <u>ağladı</u>.", "durum fiili"),
          ("Kayısılar <u>olgunlaştı</u>.", "oluş fiili"), ("Ressam duvarı <u>boyadı</u>.", "iş fiili"), ("Yaşlı adam yolda <u>yürüyor</u>.", "durum fiili"),
          ("Meyveler sepette <u>çürüdü</u>.", "oluş fiili"), ("Kardeşim sütünü <u>içti</u>.", "iş fiili"), ("Herkes bu fıkraya <u>güldü</u>.", "durum fiili")]
KIP_HABER = ["gecmis", "mis", "simdiki", "gelecek", "genis"]
KIP_DILEK = ["gereklilik", "istek", "sart", "emir"]
KIP_P = [("Bir işin geçmişte yapıldığını ve konuşanın bunu gördüğünü bildirir", "görülen geçmiş zaman (-di)"),
         ("Bir işin geçmişte yapıldığını ama konuşanın bunu sonradan öğrendiğini bildirir", "öğrenilen geçmiş zaman (-miş)"),
         ("İşin konuşulan anda yapıldığını bildirir", "şimdiki zaman (-yor)"), ("İşin ileride yapılacağını bildirir", "gelecek zaman (-ecek)"),
         ("İşin her zaman yapıldığını ya da yapılabileceğini bildirir", "geniş zaman (-r)"), ("İşin yapılması gerektiğini bildirir", "gereklilik kipi (-meli)"),
         ("İşin yapılmasının istendiğini bildirir", "istek kipi (-e)"), ("İşin bir koşula bağlı olduğunu bildirir", "şart kipi (-se)"),
         ("İşin yapılmasının buyrulduğunu bildirir", "emir kipi")]
KIP_GAP = [("Sağlıklı kalmak için her gün meyve ___. (yemek)", "yemeliyiz", ["yedik", "yiyoruz", "yemiştik"], "Gereklilik anlamı: yemeliyiz."),
           ("Hava güzel; haydi, parka ___! (gitmek)", "gidelim", ["gittik", "gidecektik", "gidiyormuş"], "İstek anlamı: gidelim."),
           ("Erken ___, otobüsü kaçırmazsın. (kalkmak)", "kalkarsan", ["kalktın", "kalkıyorsun", "kalkacaktın"], "Şart anlamı: kalkarsan."),
           ("Kardeşim dün akşam saat dokuzda ___. (uyumak)", "uyudu", ["uyusun", "uyumalı", "uyusa"], "Geçmişte görülen olay: uyudu."),
           ("Duyduğuma göre Elif yarışmayı ___. (kazanmak)", "kazanmış", ["kazandı", "kazanmalı", "kazansın"], "Sonradan öğrenilen olay: kazanmış."),
           ("Şu anda annem mutfakta yemek ___. (yapmak)", "yapıyor", ["yapmış", "yapsın", "yapsa"], "Konuşulan anda: yapıyor."),
           ("Gelecek yaz ailemle Kapadokya’ya ___. (gitmek)", "gideceğim", ["gittim", "gitmişim", "gideyim"], "İleride: gideceğim."),
           ("Dünya, Güneş’in çevresinde ___. (dönmek)", "döner", ["dönsün", "dönmüş", "dönmeli"], "Her zaman olan: döner."),
           ("Ödevini bitirmeden televizyon ___! (izlememek)", "izleme", ["izlemedin", "izlemiyor", "izlemezdi"], "Emir: izleme."),
           ("Keşke biraz daha erken ___. (gelmek)", "gelseydin", ["gelmeliydin", "geldin", "geliyorsun"], "Dilek-şart: gelseydin."),
           ("Derse geç kalmamak için şimdi ___. (çıkmak)", "çıkmalıyım", ["çıktım", "çıkmışım", "çıkardım"], "Gereklilik: çıkmalıyım."),
           ("Yarın sabah erkenden yola ___. (çıkmak)", "çıkalım", ["çıktık", "çıkmışız", "çıkıyorduk"], "İstek: çıkalım."),
           ("Ders zili çalınca herkes sınıfına ___. (girmek)", "girsin", ["girdi", "girmiş", "giriyordu"], "Emir (3. kişi): girsin."),
           ("Kar ___, kardan adam yaparız. (yağmak)", "yağarsa", ["yağdı", "yağıyor", "yağmış"], "Şart: yağarsa."),
           ("Geçen yıl dedem bize bir kedi ___. (getirmek)", "getirdi", ["getirsin", "getirmeli", "getirse"], "Görülen geçmiş: getirdi."),
           ("Söylenene göre bu köprü yüz yıl önce ___. (yapılmak)", "yapılmış", ["yapıldı", "yapılsın", "yapılmalı"], "Öğrenilen geçmiş: yapılmış."),
           ("Her sabah kahvaltıda süt ___. (içmek)", "içerim", ["içmeliydim", "içsem", "içsin"], "Her zaman olan: içerim."),
           ("Bu akşam ödevlerimi ___. (bitirmek)", "bitireceğim", ["bitirdim", "bitirmişim", "bitireyim"], "İleride: bitireceğim.")]
EKFIIL_P = [("İsim soylu kelimeleri yüklem yapan ek", "ek-fiil"), ("‘Hastaydı’ kelimesindeki -ydı", "hikâye (-di)"),
            ("‘Yorgunmuş’ kelimesindeki -muş", "rivayet (-miş)"), ("‘Evdeyse’ kelimesindeki -yse", "şart (-se)"), ("‘Öğretmendir’ kelimesindeki -dir", "genişletme (-dir)"),
            ("‘Geliyordu’ kelimesinde -yor’dan sonra gelen -du", "hikâye (-di)"), ("‘Okuyacakmış’ kelimesinde -acak’tan sonra gelen -mış", "rivayet (-miş)"),
            ("‘Gelirse’ kelimesinde -ir’den sonra gelen -se", "şart (-se)")]
BOZUK = [("Yaklaşık on kadar kişi toplantıya geldi.", "Yaklaşık on kişi toplantıya geldi.", "gereksiz sözcük kullanımı"),
         ("Aldığı kazağı mağazaya geri iade etti.", "Aldığı kazağı mağazaya iade etti.", "gereksiz sözcük kullanımı"),
         ("Fırından yeni ve taze ekmek aldım.", "Fırından taze ekmek aldım.", "gereksiz sözcük kullanımı"),
         ("Tüm öğrencilerin hepsi geziye katıldı.", "Tüm öğrenciler geziye katıldı.", "gereksiz sözcük kullanımı"),
         ("İki kardeş birbirlerine karşılıklı yardım etti.", "İki kardeş birbirlerine yardım etti.", "gereksiz sözcük kullanımı"),
         ("Önce ilk olarak ödevini bitirdi.", "İlk olarak ödevini bitirdi.", "gereksiz sözcük kullanımı"),
         ("Kesinlikle belki yarın size gelirim.", "Belki yarın size gelirim.", "anlamca çelişen sözcükler"),
         ("Aşağı yukarı tam üç saat bekledik.", "Aşağı yukarı üç saat bekledik.", "anlamca çelişen sözcükler"),
         ("Galiba bu maçı kesin kazanacağız.", "Galiba bu maçı kazanacağız.", "anlamca çelişen sözcükler"),
         ("Annem her sabah düzenli olarak bazen yürüyüş yapar.", "Annem her sabah düzenli olarak yürüyüş yapar.", "anlamca çelişen sözcükler"),
         ("Haftada bir kez her gün yüzmeye gidiyorum.", "Haftada bir kez yüzmeye gidiyorum.", "anlamca çelişen sözcükler"),
         ("Herhâlde mutlaka akşama yağmur yağacak.", "Herhâlde akşama yağmur yağacak.", "anlamca çelişen sözcükler"),
         ("Bu kitabın sonucunu çok merak ediyorum.", "Bu kitabın sonunu çok merak ediyorum.", "sözcüğün yanlış anlamda kullanılması"),
         ("Konserde çok güzel bir manzara dinledik.", "Konserde çok güzel bir müzik dinledik.", "sözcüğün yanlış anlamda kullanılması"),
         ("Duvarın rengini maviye yaptık.", "Duvarı maviye boyadık.", "sözcüğün yanlış anlamda kullanılması"),
         ("Gözlüğümü takmadan kitabı dinleyemiyorum.", "Gözlüğümü takmadan kitabı okuyamıyorum.", "sözcüğün yanlış anlamda kullanılması"),
         ("Bu yemeğin tadı çok kokulu.", "Bu yemeğin kokusu çok güzel.", "sözcüğün yanlış anlamda kullanılması"),
         ("Bilet almak için saatlerce sıraya girdik.", "Bilet almak için saatlerce sırada bekledik.", "sözcüğün yanlış anlamda kullanılması"),
         ("Fiyatlar düştüğü için her şey pahalandı.", "Fiyatlar düştüğü için her şey ucuzladı.", "mantık hatası"),
         ("Hava çok soğuk olduğu için tişörtle dışarı çıktı.", "Hava çok soğuk olduğu için montla dışarı çıktı.", "mantık hatası"),
         ("Çok yorgun olduğu için erkenden koşmaya gitti.", "Çok yorgun olduğu için erkenden yattı.", "mantık hatası"),
         ("Yağmur yağdığı için şemsiyesini evde bıraktı.", "Yağmur yağdığı için şemsiyesini yanına aldı.", "mantık hatası"),
         ("Kitabı okumadığı için konusunu çok iyi anlattı.", "Kitabı okuduğu için konusunu çok iyi anlattı.", "mantık hatası"),
         ("Susadığı için bir tabak yemek yedi.", "Susadığı için bir bardak su içti.", "mantık hatası"),
         ("Bu konu hakkında görüş ve düşüncelerinizi bekliyoruz.", "Bu konu hakkında görüşlerinizi bekliyoruz.", "gereksiz sözcük kullanımı"),
         ("Toplantıya katılanların hepsi de tamamen geldi.", "Toplantıya katılanların hepsi geldi.", "gereksiz sözcük kullanımı"),
         ("Sanki uyuyor gibiydi.", "Uyuyor gibiydi.", "gereksiz sözcük kullanımı"),
         ("Hiç kuşkusuz belki de en güzel filmdi.", "Hiç kuşkusuz en güzel filmdi.", "anlamca çelişen sözcükler"),
         ("Kesin olarak tahminen yüz kişi geldi.", "Tahminen yüz kişi geldi.", "anlamca çelişen sözcükler"),
         ("Asla bazen yalan söylemem.", "Asla yalan söylemem.", "anlamca çelişen sözcükler"),
         ("Bahçedeki çiçeklerin sesini duydum.", "Bahçedeki çiçeklerin kokusunu aldım.", "sözcüğün yanlış anlamda kullanılması"),
         ("Bu sorunun yanıtını çözdüm.", "Bu sorunun yanıtını buldum.", "sözcüğün yanlış anlamda kullanılması"),
         ("Kalemi olmadığı için ödevini kalemle yazdı.", "Kalemi olmadığı için arkadaşından kalem istedi.", "mantık hatası"),
         ("Karnı tok olduğu için iki tabak daha yemek istedi.", "Karnı aç olduğu için iki tabak daha yemek istedi.", "mantık hatası"),
         ("Kardeşim çok çalışkan olduğu için hiç ödev yapmaz.", "Kardeşim çok çalışkan olduğu için ödevlerini hep yapar.", "mantık hatası")]
BOZUK_T = ["gereksiz sözcük kullanımı", "anlamca çelişen sözcükler", "sözcüğün yanlış anlamda kullanılması", "mantık hatası"]
DOGRU7 = [r[1] for r in BOZUK]


def bozuk_tur(R):
    w, r, t = R.choice(BOZUK)
    return G.it("‘%s’ cümlesindeki anlatım bozukluğunun nedeni nedir?" % w, t, [x for x in BOZUK_T if x != t], "Doğrusu: ‘%s’ (%s)." % (r, t))


def bozuk_var(R):
    i = R.randrange(len(BOZUK))
    w, r, t = BOZUK[i]
    ok = [x[1] for j, x in enumerate(BOZUK) if j != i]
    return G.it("Hangi cümlede anlatım bozukluğu vardır?", w, R.sample(ok, 3), "Doğrusu: ‘%s’ (%s)." % (r, t))


def bozuk_yok(R):
    i = R.randrange(len(BOZUK))
    w, r, t = BOZUK[i]
    bad = [x[0] for j, x in enumerate(BOZUK) if j != i]
    return G.it("Hangi cümlede anlatım bozukluğu yoktur?", r, R.sample(bad, 3), "‘%s’ cümlesi doğrudur." % r)


# ------------------------------------------------------------ 8. sınıf
OGE = ["[Annem|ö] [sabah|zt] [mutfakta|dt] [kek|n] [yaptı|y].", "[Öğrenciler|ö] [bahçeye|dt] [koşarak|zt] [çıktı|y].",
       "[Dedem|ö] [bana|dt] [eski bir saat|n] [hediye etti|y].", "[Kuşlar|ö] [sonbaharda|zt] [güneye|dt] [göç eder|y].",
       "[Ali|ö] [kitabı|n] [dikkatle|zt] [okudu|y].", "[Yarın|zt] [biz|ö] [müzeye|dt] [gideceğiz|y].", "[Kardeşim|ö] [odasını|n] [her gün|zt] [toplar|y].",
       "[Babam|ö] [arabayı|n] [garaja|dt] [yavaşça|zt] [park etti|y].", "[Çocuklar|ö] [parkta|dt] [neşeyle|zt] [oynadı|y].",
       "[Öğretmenimiz|ö] [bize|dt] [ilginç bir hikâye|n] [anlattı|y].", "[Zeynep|ö] [sınava|dt] [çok|zt] [çalıştı|y].",
       "[Komşumuz|ö] [bahçesinde|dt] [domates|n] [yetiştiriyor|y].", "[Rüzgâr|ö] [ağaçların yapraklarını|n] [yere|dt] [döktü|y].",
       "[Elif|ö] [arkadaşına|dt] [bir mektup|n] [yazdı|y].", "[Kedi|ö] [sabaha kadar|zt] [koltukta|dt] [uyudu|y].",
       "[Pazar günü|zt] [dedemler|ö] [bize|dt] [geldi|y].", "[Kerem|ö] [topu|n] [kaleye|dt] [sertçe|zt] [vurdu|y].",
       "[Ben|ö] [annemle|zt] [pazardan|dt] [meyve|n] [aldım|y].", "[Arılar|ö] [çiçeklerden|dt] [bal özü|n] [toplar|y].",
       "[Ayşe|ö] [okula|dt] [otobüsle|zt] [gider|y].", "[Ödevlerimi|n] [akşam|zt] [bitirdim|y].", "[Mert|ö] [kardeşi için|zt] [bir oyuncak|n] [aldı|y].",
       "[Güneş|ö] [doğudan|dt] [doğar|y].", "[Ninem|ö] [bize|dt] [her akşam|zt] [masal|n] [anlatırdı|y].", "[Bu sabah|zt] [yağmur|ö] [şiddetle|zt] [yağdı|y].",
       "[Herkes|ö] [konseri|n] [büyük bir ilgiyle|zt] [izledi|y].", "[Kardeşim|ö] [dün|zt] [kütüphaneden|dt] [üç kitap|n] [ödünç aldı|y].",
       "[Balıkçılar|ö] [gece|zt] [denizde|dt] [balık|n] [tuttu|y]."]
OGE_LAB = {"y": "yüklem", "ö": "özne", "n": "nesne", "dt": "dolaylı tümleç (yer tamlayıcısı)", "zt": "zarf tümleci"}
OGE_P = [("Cümlede iş, oluş ya da hareket bildiren temel öge", "yüklem"), ("Ögeleri bulurken ilk bulunan öge", "yüklem"),
         ("Yükleme sorulan ‘kim?’ sorusunun cevabı", "özne"), ("Yükleme sorulan ‘ne?’ sorusunun cevabı (işi yapan varlık)", "özne"),
         ("Yükleme sorulan ‘neyi?’ sorusunun cevabı", "nesne"), ("Yükleme sorulan ‘kimi?’ sorusunun cevabı", "nesne"),
         ("Yükleme sorulan ‘nereye?’ sorusunun cevabı", "dolaylı tümleç (yer tamlayıcısı)"), ("Yükleme sorulan ‘nerede?’ sorusunun cevabı", "dolaylı tümleç (yer tamlayıcısı)"),
         ("Yükleme sorulan ‘nereden?’ sorusunun cevabı", "dolaylı tümleç (yer tamlayıcısı)"), ("Yükleme sorulan ‘kime?’ sorusunun cevabı", "dolaylı tümleç (yer tamlayıcısı)"),
         ("Yükleme sorulan ‘ne zaman?’ sorusunun cevabı", "zarf tümleci"), ("Yükleme sorulan ‘nasıl?’ sorusunun cevabı", "zarf tümleci"),
         ("Yükleme sorulan ‘niçin?’ sorusunun cevabı", "zarf tümleci"), ("Yükleme sorulan ‘ne kadar?’ sorusunun cevabı", "zarf tümleci"),
         ("Yükleme sorulan ‘kiminle?’ sorusunun cevabı", "zarf tümleci")]
FIILIMSI = ["[Okumak|if] insanı geliştirir.", "[Gülen|sf] çocuklar bahçede oynuyordu.", "Eve [gelince|zf] seni arayacağım.", "Kitap [okumayı|if] çok severim.",
            "[Koşarak|zf] otobüse yetişti.", "[Yazılacak|sf] mektupları masaya koydu.", "Dersten [çıkıp|zf] kütüphaneye gitti.",
            "Annemin [yaptığı|sf] kek çok lezzetliydi.", "[Yüzmek|if] en sevdiğim spordur.", "Ders [çalışırken|zf] müzik dinlemem.",
            "[Kırılan|sf] vazoyu birlikte topladık.", "Sabah erken [kalkmak|if] bana zor geliyor.", "[Bakmadan|zf] karşıya geçme.",
            "[Okunmuş|sf] gazeteleri kutuya koydu.", "Bu yemeğin [pişmesi|if] bir saat sürer.", "Kar [yağdıkça|zf] çocuklar seviniyordu.",
            "[Ağlayan|sf] bebeği annesi kucağına aldı.", "Onun [gelişi|if] hepimizi sevindirdi.", "Ödevini [bitirir bitirmez|zf] dışarı çıktı.",
            "Derede [akan|sf] suyu uzun uzun izledik.", "[Gülerek|zf] bana el salladı.", "Gökyüzünde [uçan|sf] kuşlara baktı.",
            "Sabah [uyanınca|zf] pencereyi açtım.", "[Bilmediğim|sf] bir yoldan eve döndüm.", "İyi [dinlemek|if] de bir sanattır.",
            "Kitabı [okuyunca|zf] çok etkilendim.", "Kardeşim resim [yapmayı|if] çok sever.", "[Çalışkan olan|sf] öğrenciler ödül aldı."]
FIILIMSI = [s for s in FIILIMSI if "Çalışkan olan" not in s]
FIILIMSI_LAB = {"if": "isim-fiil", "sf": "sıfat-fiil", "zf": "zarf-fiil"}
FIILIMSI_FIND = {"_one": True, "if": "fiilimsi", "sf": "fiilimsi", "zf": "fiilimsi"}
FIILIMSI_G = {"isim-fiiller": ["okumak", "yüzmesi", "gelişi", "bakış", "yazmayı", "koşmak", "gülüşü", "dinlemek", "anlatması", "uçmak"],
              "sıfat-fiiller": ["gülen", "yazılacak", "kırılan", "okunmuş", "ağlayan", "akan", "bildiğim", "yapılası", "okunmaz", "geçecek"],
              "zarf-fiiller": ["gelince", "koşarak", "çıkıp", "bakmadan", "çalışırken", "yağdıkça", "uyanınca", "gülerek", "okuyunca", "bitirir bitirmez"]}
FIILIMSI_EK = [("-mak, -mek, -ma, -me, -ış, -iş", "isim-fiil ekleri"), ("-an, -en, -ası, -esi, -mez, -ar, -dık, -dik, -acak, -ecek, -miş", "sıfat-fiil ekleri"),
               ("-ıp, -ip, -arak, -erek, -ınca, -ince, -dıkça, -madan, -ken", "zarf-fiil ekleri"), ("-di, -miş, -yor, -ecek, -r", "kip (zaman) ekleri")]
CATI = [("Ali camı kırdı.", "etken ve geçişli"), ("Annem çamaşırları yıkadı.", "etken ve geçişli"), ("Çocuklar okul bahçesine ağaç dikti.", "etken ve geçişli"),
        ("Kardeşim mektubu yazdı.", "etken ve geçişli"), ("Babam bahçeyi suladı.", "etken ve geçişli"), ("Öğretmen sınav kâğıtlarını okudu.", "etken ve geçişli"),
        ("Usta evi boyadı.", "etken ve geçişli"), ("Bebek beşikte uyudu.", "etken ve geçişsiz"), ("Çocuklar parkta koştu.", "etken ve geçişsiz"),
        ("Kuşlar güneye uçtu.", "etken ve geçişsiz"), ("Dedem bankta oturdu.", "etken ve geçişsiz"), ("Ayşe bu fıkraya çok güldü.", "etken ve geçişsiz"),
        ("Misafirler akşam geldi.", "etken ve geçişsiz"), ("Kedi kanepeye uzandı.", "etken ve geçişsiz"), ("Cam kırıldı.", "edilgen ve geçişsiz"),
        ("Çamaşırlar yıkandı.", "edilgen ve geçişsiz"), ("Mektup dün yazıldı.", "edilgen ve geçişsiz"), ("Bahçe sabah sulandı.", "edilgen ve geçişsiz"),
        ("Kitaplar rafa dizildi.", "edilgen ve geçişsiz"), ("Okul bahçesine ağaçlar dikildi.", "edilgen ve geçişsiz"), ("Ev yeniden boyandı.", "edilgen ve geçişsiz"),
        ("Ayşe pastayı kesti.", "etken ve geçişli"), ("Çiftçi tarlayı sürdü.", "etken ve geçişli"), ("Kardeşim bütün kurabiyeleri yedi.", "etken ve geçişli"),
        ("Yaşlı adam yavaşça yürüdü.", "etken ve geçişsiz"), ("Bebek gece boyunca ağladı.", "etken ve geçişsiz"), ("Öğrenciler teneffüste bahçeye çıktı.", "etken ve geçişsiz"),
        ("Pasta dilimlere kesildi.", "edilgen ve geçişsiz"), ("Tarla traktörle sürüldü.", "edilgen ve geçişsiz"), ("Şarkı koro tarafından söylendi.", "edilgen ve geçişsiz")]
CATI_T = ["etken ve geçişli", "etken ve geçişsiz", "edilgen ve geçişsiz", "edilgen ve geçişli"]
CATI_G = {"geçişli fiiller (nesne alabilen)": ["okumak", "yazmak", "kırmak", "yıkamak", "dikmek", "boyamak", "sulamak", "taşımak", "açmak", "silmek"],
          "geçişsiz fiiller (nesne almayan)": ["uyumak", "gülmek", "koşmak", "gitmek", "oturmak", "gelmek", "düşmek", "yürümek", "ağlamak", "uçmak"]}
CATI_E = {"edilgen fiiller": ["kırıldı", "yıkandı", "yazıldı", "okundu", "dikildi", "boyandı", "sulandı", "söylendi", "bulundu", "satıldı"],
          "etken fiiller": ["kırdı", "yıkadı", "yazdı", "okudu", "dikti", "boyadı", "suladı", "söyledi", "buldu", "sattı"]}
YAPI = [("Kuşlar sabah erkenden öttü.", "basit cümle"), ("Kardeşim bahçede top oynuyor.", "basit cümle"), ("Babam akşam işten yorgun döndü.", "basit cümle"),
        ("Öğrenciler sınıfa sessizce girdi.", "basit cümle"), ("Bu kitap çok ilginç.", "basit cümle"), ("Ninem bize her gece masal anlatır.", "basit cümle"),
        ("Eve gelince seni ararım.", "birleşik cümle"), ("Hava güzel olursa pikniğe gideriz.", "birleşik cümle"), ("Okumayı çok severim.", "birleşik cümle"),
        ("Annemin yaptığı kek çok güzeldi.", "birleşik cümle"), ("Duydum ki okul yarın tatilmiş.", "birleşik cümle"), ("Koşarak otobüse yetişti.", "birleşik cümle"),
        ("Kapıyı açtım, içeri girdim.", "sıralı cümle"), ("Güneş doğdu, kuşlar ötmeye başladı.", "sıralı cümle"), ("Kalemini aldı, defterini açtı.", "sıralı cümle"),
        ("Hava karardı; sokak lambaları yandı.", "sıralı cümle"), ("Zil çaldı, öğrenciler bahçeye çıktı.", "sıralı cümle"), ("Ali geldi, Veli gitti.", "sıralı cümle"),
        ("Çok çalıştı ama sınavı kazanamadı.", "bağlı cümle"), ("Yağmur yağdı ve hava serinledi.", "bağlı cümle"), ("Ya bize gel ya da biz size gelelim.", "bağlı cümle"),
        ("Hasta olduğunu söyledi fakat okula geldi.", "bağlı cümle"), ("Kitabı aldı ve hemen okumaya başladı.", "bağlı cümle"), ("Erken çıktık ancak yine de geç kaldık.", "bağlı cümle"),
        ("Deniz bugün çok dalgalıydı.", "basit cümle"), ("Kitap okumayı hiç bırakmadı.", "birleşik cümle"), ("Ders bitti, herkes evine döndü.", "sıralı cümle"),
        ("Hem şarkı söyledi hem dans etti.", "bağlı cümle"), ("Çalışırsan başarırsın.", "birleşik cümle"), ("Komşumuz yeni bir araba aldı.", "basit cümle"),
        ("Yağmur dindi; güneş açtı.", "sıralı cümle"), ("Ödevini yaptı fakat getirmeyi unuttu.", "bağlı cümle")]
YAPI_T = ["basit cümle", "birleşik cümle", "sıralı cümle", "bağlı cümle"]
DIZILIS = [("Annem bize çay yaptı.", "kurallı fiil cümlesi"), ("Kardeşim parkta oynuyor.", "kurallı fiil cümlesi"), ("Öğrenciler sınıfa girdi.", "kurallı fiil cümlesi"),
           ("Dedem gazeteyi okudu.", "kurallı fiil cümlesi"), ("Kuşlar güneye göç etti.", "kurallı fiil cümlesi"), ("Babam işe erken gitti.", "kurallı fiil cümlesi"),
           ("Geldi sonunda beklediğimiz gün.", "devrik fiil cümlesi"), ("Okudum bu kitabı iki kez.", "devrik fiil cümlesi"), ("Gidelim hep birlikte parka.", "devrik fiil cümlesi"),
           ("Aldım sana güzel bir hediye.", "devrik fiil cümlesi"), ("Yağdı bütün gece kar.", "devrik fiil cümlesi"), ("Seviyorum seni anneciğim.", "devrik fiil cümlesi"),
           ("Bu kitap çok güzel.", "kurallı isim cümlesi"), ("Kardeşim çok çalışkan.", "kurallı isim cümlesi"), ("Hava bugün çok sıcak.", "kurallı isim cümlesi"),
           ("Ankara Türkiye’nin başkentidir.", "kurallı isim cümlesi"), ("Öğretmenimiz çok sabırlı.", "kurallı isim cümlesi"), ("Bu oda çok aydınlık.", "kurallı isim cümlesi"),
           ("Ne güzeldir bahar sabahları!", "devrik isim cümlesi"), ("Çok yorgunum bugün.", "devrik isim cümlesi"), ("Mutluyum seninle.", "devrik isim cümlesi"),
           ("Güzel bir gündü dün.", "devrik isim cümlesi"), ("Sıcaktı hava bütün gün.", "devrik isim cümlesi"), ("Harikaydı dünkü konser.", "devrik isim cümlesi"),
           ("Kardeşim bisiklete bindi.", "kurallı fiil cümlesi"), ("Anlattı bize bütün olanları.", "devrik fiil cümlesi"), ("Bu çiçekler çok güzel kokulu.", "kurallı isim cümlesi"),
           ("Çok sevimliydi o küçük kedi.", "devrik isim cümlesi"), ("Annem pazardan meyve aldı.", "kurallı fiil cümlesi"), ("Bitirdim sonunda ödevimi.", "devrik fiil cümlesi"),
           ("Dedem çok yaşlı.", "kurallı isim cümlesi"), ("Uzun bir yolculuktu bu.", "devrik isim cümlesi")]
DIZILIS_T = ["kurallı fiil cümlesi", "devrik fiil cümlesi", "kurallı isim cümlesi", "devrik isim cümlesi"]
ANLAMCA = [("Bu yaz denize gireceğiz.", "olumlu cümle"), ("Kardeşim ödevini bitirdi.", "olumlu cümle"), ("Hava bugün çok güzel.", "olumlu cümle"),
           ("Bu filmi daha önce izlemedim.", "olumsuz cümle"), ("Yarın okul yok.", "olumsuz cümle"), ("Ali bu soruyu çözemedi.", "olumsuz cümle"),
           ("Ödevini bitirdin mi?", "soru cümlesi"), ("Yarın nereye gidiyoruz?", "soru cümlesi"), ("Bu kitabı kim yazdı?", "soru cümlesi"),
           ("Ne kadar güzel bir manzara!", "ünlem cümlesi"), ("Eyvah, otobüs kaçtı!", "ünlem cümlesi"), ("Yaşasın, kazandık!", "ünlem cümlesi"),
           ("Kardeşim sütünü içmedi.", "olumsuz cümle"), ("Annem bize kek yaptı.", "olumlu cümle"), ("Saat kaçta buluşalım?", "soru cümlesi"), ("Aman, ne sıcak!", "ünlem cümlesi"),
           ("Sınavı başarıyla geçti.", "olumlu cümle"), ("Kimse bu soruyu bilemedi.", "olumsuz cümle"), ("Bu çanta kimin?", "soru cümlesi"), ("Vay, ne büyük bir ağaç!", "ünlem cümlesi"),
           ("Bahçede çiçekler açtı.", "olumlu cümle"), ("Kardeşim süt sevmez.", "olumsuz cümle"), ("Okula nasıl gidiyorsun?", "soru cümlesi"), ("Of, çok yoruldum!", "ünlem cümlesi"),
           ("Dün akşam erken yattım.", "olumlu cümle"), ("Bugün hiç yağmur yağmadı.", "olumsuz cümle"), ("En sevdiğin renk hangisi?", "soru cümlesi"), ("Eyvah, kalemim kırıldı!", "ünlem cümlesi")]
ANLAMCA_T = ["olumlu cümle", "olumsuz cümle", "soru cümlesi", "ünlem cümlesi"]
YAZIM = [("Her şey yolunda.", ["Herşey yolunda."], "‘Her şey’ ayrı yazılır."), ("Hiçbir şey söylemedi.", ["Hiç bir şey söylemedi."], "‘Hiçbir’ bitişik yazılır."),
         ("Birçok kitap okudum.", ["Bir çok kitap okudum."], "‘Birçok’ bitişik yazılır."), ("Bir şey mi oldu?", ["Birşey mi oldu?"], "‘Bir şey’ ayrı yazılır."),
         ("Sınıfımızda on beş öğrenci var.", ["Sınıfımızda onbeş öğrenci var."], "Sayılar ayrı yazılır."),
         ("TBMM’de yeni bir yasa kabul edildi.", ["TBMMde yeni bir yasa kabul edildi."], "Kısaltmalara gelen ekler kesmeyle ayrılır."),
         ("Yarışmada 3’üncü oldum.", ["Yarışmada 3üncü oldum."], "Rakamla yazılan sayılara gelen ekler kesmeyle ayrılır."),
         ("Ayakkabımı ters giydim.", ["Ayak kabımı ters giydim."], "‘Ayakkabı’ birleşik kelimedir, bitişik yazılır."),
         ("Yeryüzünde birçok canlı yaşar.", ["Yer yüzünde birçok canlı yaşar."], "‘Yeryüzü’ bitişik yazılır."),
         ("Toplantı 09.30’da başlayacak.", ["Toplantı 09,30’da başlayacak."], "Saat ile dakika arasına nokta konur."),
         ("Atatürk 19 Mayıs 1919’da Samsun’a çıktı.", ["Atatürk 19 mayıs 1919’da Samsun’a çıktı."], "Belirli bir tarih bildiren ay adı büyük harfle başlar."),
         ("Dün de yağmur yağdı.", ["Dünde yağmur yağdı."], "Bağlaç olan ‘de’ ayrı yazılır."),
         ("Birdenbire hava karardı.", ["Birden bire hava karardı."], "‘Birdenbire’ bitişik yazılır."),
         ("Belki de yarın geliriz.", ["Belkide yarın geliriz."], "Bağlaç olan ‘de’ ayrı yazılır."),
         ("Herkes bahçeye çıktı.", ["Her kes bahçeye çıktı."], "‘Herkes’ bitişik yazılır."),
         ("Hanımeli çiçekleri açtı.", ["Hanım eli çiçekleri açtı."], "Birleşik bitki adları bitişik yazılır."),
         ("Türk Dil Kurumu sözlüğüne baktım.", ["Türk dil kurumu sözlüğüne baktım."], "Kurum adlarının her kelimesi büyük harfle başlar."),
         ("Karadeniz’de hamsi bol olur.", ["Kara Deniz’de hamsi bol olur."], "‘Karadeniz’ bitişik yazılır."),
         ("Hoş geldiniz!", ["Hoşgeldiniz!"], "‘Hoş geldiniz’ ayrı yazılır."),
         ("Kitap yüz kırk iki sayfa.", ["Kitap yüzkırkiki sayfa."], "Sayılar ayrı yazılır."),
         ("Okula yalnızca beş dakika kaldı.", ["Okula yalnız ca beş dakika kaldı."], "‘Yalnızca’ bitişik yazılır."),
         ("Bu kitabı sen mi okudun?", ["Bu kitabı senmi okudun?"], "Soru eki ayrı yazılır."),
         ("Yazın Kuşadası’na gittik.", ["Yazın Kuş Adası’na gittik."], "Birleşik yer adları bitişik yazılır."),
         ("Sabahki toplantıya katıldım.", ["Sabah ki toplantıya katıldım."], "-ki eki bitişik yazılır."),
         ("Birkaç gün sonra döneceğim.", ["Bir kaç gün sonra döneceğim."], "‘Birkaç’ bitişik yazılır."),
         ("Bugün hava çok güzel.", ["Bu gün hava çok güzel."], "‘Bugün’ bitişik yazılır."),
         ("Okulumuz 2’nci sırada yer aldı.", ["Okulumuz 2nci sırada yer aldı."], "Rakama gelen ek kesmeyle ayrılır."),
         ("TDK’nin sözlüğüne baktım.", ["TDKnin sözlüğüne baktım."], "Kısaltmalara gelen ekler kesmeyle ayrılır."),
         ("Pek çok öğrenci geziye katıldı.", ["Pekçok öğrenci geziye katıldı."], "‘Pek çok’ ayrı yazılır."),
         ("Herhâlde yarın gelir.", ["Her hâlde yarın gelir."], "‘Herhâlde’ bitişik yazılır."),
         ("Hiçbir zaman pes etme.", ["Hiç bir zaman pes etme."], "‘Hiçbir’ bitişik yazılır."),
         ("Cumartesi günü pikniğe gittik.", ["Cuma ertesi günü pikniğe gittik."], "‘Cumartesi’ bitişik yazılır."),
         ("Ortaokula bu yıl başladım.", ["Orta okula bu yıl başladım."], "‘Ortaokul’ bitişik yazılır."),
         ("Kahvaltıda peynir yedim.", ["Kahve altıda peynir yedim."], "‘Kahvaltı’ bitişik yazılır.")]
YAZIM_P = [("herkes", ["her kes", "herkez", "hergez"]), ("hiçbir", ["hiç bir", "hiçbiri bir", "hiçbiir"]), ("birçok", ["bir çok", "birçoğk", "birçoc"]),
           ("her şey", ["herşey", "hersey", "her sey"]), ("bir şey", ["birşey", "bişey", "bir şiy"]), ("yalnızca", ["yalnız ca", "yanlızca", "yalnızça"]),
           ("ayakkabı", ["ayak kabı", "ayakabı", "ayakkapı"]), ("yeryüzü", ["yer yüzü", "yeryüzi", "yerüzü"]), ("on beş", ["onbeş", "on-beş", "onbes"]),
           ("hoş geldiniz", ["hoşgeldiniz", "hoş geldinis", "hoşgeldin iz"]), ("birdenbire", ["birden bire", "birdembire", "birdenbir"]),
           ("pek çok", ["pekçok", "pek cok", "pekçoğ"]), ("orta okul", ["ortaokul"])]
YAZIM_P = [r for r in YAZIM_P if r[0] != "orta okul"] + [("ortaokul", ["orta okul", "ortakul", "orta-okul"]), ("kahvaltı", ["kahve altı", "kahvaltu", "kavaltı"]),
                                                          ("cumartesi", ["cuma ertesi", "cumartesı", "cumaartesi"]), ("yanlış", ["yalnış", "yanlis", "yanliş"]),
                                                          ("hiçbir zaman", ["hiç bir zaman", "hiçbirzaman", "hiç birzaman"]), ("herhâlde", ["her halde", "herhalde de", "her hâlde"]),
                                                          ("kayınpeder", ["kayın peder", "kaynpeder", "kayınpeder i"]), ("bugün", ["bu gün", "bügün", "bugun"]),
                                                          ("birkaç", ["bir kaç", "bikaç", "bir-kaç"]), ("hanımeli", ["hanım eli", "hanımelı", "hanimeli"]),
                                                          ("karşılaştırma", ["karşılaşdırma", "karşılaştırma lar", "karşılastırma"]),
                                                          ("kayısı", ["kaysı", "kayısi", "kaisı"]), ("şoför", ["şöför", "şofor", "şoffer"]), ("tıraş", ["traş", "tıraşş", "tiraş"]),
                                                          ("yalnız", ["yanlız", "yalınız", "yalnis"]), ("eşofman", ["eşortman", "eşofmen", "esofman"]), ("orijinal", ["orjinal", "oriijinal", "orijinel"]),
                                                          ("sürpriz", ["süpriz", "sürpiriz", "surpriz"]), ("kirpik", ["kirbik", "kirpig", "kırpik"]), ("klavye", ["klavya", "kılavye", "klavyee"]),
                                                          ("makine", ["makina", "makıne", "makinne"]), ("antrenman", ["antreman", "andrenman", "antremen"])]


EKFIIL_G = {"%s eki" % v: [G.ekfiil(w, k) for w in G.EKFIIL_ISIM] for k, v in G.EKFIIL.items()}


def k7_fiilanlam(g):
    return I("Y", "fiillerde-anlam", "Fiillerde Anlam: İş, Durum ve Oluş Fiilleri", "Fiillerde anlam",
             "Fiilleri anlam özelliklerine göre iş, durum ve oluş fiilleri olarak sınıflandırır.",
             "iş, durum ve oluş fiilleri",
             "İş fiili nesne alır, oluş fiili kendiliğinden olur", "‘Onu kesti’ (iş), ‘uyudu’ (durum), ‘sarardı’ (oluş, zamanla kendiliğinden).",
             ["Öznenin bir nesne üzerinde yaptığı işi bildiren fiillere iş fiili denir: kesmek, yazmak. Bu fiillere ‘onu’ sorusu sorulabilir: onu kesti.",
              "Öznenin içinde bulunduğu durumu bildiren, nesne almayan fiillere durum fiili denir: uyumak, oturmak, gülmek.",
              "Zamanla kendiliğinden gerçekleşen değişimi bildiren fiillere oluş fiili denir: sararmak, büyümek, paslanmak."],
             [("‘Yapraklar sarardı.’ fiil hangi türdür?", ["Yapraklar kendiliğinden, zamanla sararır.", "Nesne almıyor."], "oluş fiili"),
              ("‘Annem çamaşırları yıkadı.’ fiil hangi türdür?", ["‘Neyi yıkadı?’ — çamaşırları.", "Nesne alıyor."], "iş fiili")],
             [("‘Koşmak’ bir iş fiilidir.", "Nesne almaz; durum fiilidir."), ("‘Büyümek’ bir durum fiilidir.", "Zamanla kendiliğinden olur; oluş fiilidir.")],
             [("İş fiilini nasıl anlarım?", "Fiile ‘onu’ sorusunu sorabiliyorsan iş fiilidir: onu okudu."),
              ("Oluş fiili ile durum fiili farkı nedir?", "Oluş fiili zaman içinde bir değişimi anlatır (sararmak); durum fiili öznenin hâlini anlatır (oturmak).")],
             lambda K: S5(K, [("Fiil grupları", FIIL_ANLAM),
                              ("Cümlede fiilin anlamı", FIIL_S, "{k} Altı çizili fiil hangi türdür?", "Hangi cümlede {v} vardır?", dict(match=False, extra=["yardımcı fiil"], fe="{k} ({v})")),
                              ("Tanımlar", FIIL_ANLAM_P + [(x, "iş fiilleri") for x in ["‘Neyi?’ sorusuna cevap veren bir nesne alabilen fiiller"]] + [("Kendi kendine, zamanla gerçekleşen değişimi anlatan fiiller", "oluş fiilleri"), ("Öznenin hâlini anlatan, ‘onu’ sorusu sorulamayan fiiller", "durum fiilleri")],
                               "{k} hangileridir?", "Hangisi {v} için doğru bir tanımdır?", dict(fe="{k}: {v}"))],
                          ["Kesmek bir iş fiilidir.", "Uyumak bir durum fiilidir.", "Sararmak bir oluş fiilidir.", "İş fiilleri nesne alabilir.",
                           "Oluş fiilleri zamanla kendiliğinden gerçekleşir.", "Durum fiilleri nesne almaz."],
                          [("Büyümek bir iş fiilidir.", "Büyümek oluş fiilidir."), ("Okumak bir durum fiilidir.", "Okumak iş fiilidir."),
                           ("Durum fiilleri nesne alır.", "Durum fiilleri nesne almaz."), ("Oturmak bir oluş fiilidir.", "Oturmak durum fiilidir."),
                           ("Oluş fiilleri bir anda, birinin isteğiyle olur.", "Oluş fiilleri zamanla kendiliğinden olur.")], "fiillerde anlam",
                          mix=[(K.G(FIIL_ANLAM), 8), (K.P(FIIL_S, "{k} Altı çizili fiil hangi türdür?", "Hangi cümlede {v} vardır?", match=False, extra=["yardımcı fiil"], fe="{k} ({v})"), 12)]))


def k7_haber(g):
    return I("Y", "haber-kipleri", "Haber Kipleri: Zamanlar", "Haber kipleri",
             "Fiillerin haber kipleriyle (görülen ve öğrenilen geçmiş, şimdiki, gelecek, geniş zaman) çekimlenmesini ayırt eder.",
             "-di, -miş, -yor, -ecek, -r",
             "Haber kipleri işin zamanını bildirir", "geldi (görülen geçmiş), gelmiş (öğrenilen geçmiş), geliyor, gelecek, gelir.",
             ["Haber kipleri işin hangi zamanda yapıldığını bildirir.", "-dı/-di: görülen geçmiş zaman; konuşan işi görmüştür: ‘Kar yağdı.’",
              "-mış/-miş: öğrenilen geçmiş zaman; konuşan işi sonradan öğrenmiştir: ‘Kar yağmış.’", "-yor şimdiki, -acak/-ecek gelecek, -r/-ar/-er geniş zamandır."],
             [("‘Elif yarışmayı kazanmış.’ hangi zaman?", ["-miş eki var.", "Olay sonradan öğrenilmiş."], "öğrenilen geçmiş zaman"),
              ("‘Dünya Güneş’in çevresinde döner.’ hangi zaman?", ["-er eki, her zaman olan bir durum."], "geniş zaman")],
             [("‘Gelmiş’ görülen geçmiş zamandır.", "-miş öğrenilen geçmiş zamandır."), ("Geniş zaman yalnız şu anı anlatır.", "Her zaman olan ya da olabilecek işleri anlatır.")],
             [("Görülen ile öğrenilen geçmiş farkı nedir?", "-di ile konuşan işi gördüğünü, -miş ile sonradan öğrendiğini anlatır."),
              ("Geniş zaman ne anlatır?", "Her zaman yapılan, alışkanlık hâline gelmiş ya da genel geçer işleri.")],
             lambda K: S5(K, [("Hangi zaman?", [(K.F(G.kip_q, KIP_HABER, KIP_HABER + ["gereklilik"]), 20)]),
                              ("Boşluğa uygun çekim", [(K.F(G.gap, KIP_GAP[3:8] + KIP_GAP[14:]), 7), (K.F(G.zaman_gap), 13)]),
                              ("Kiplerin anlamı", KIP_P, "{k}. Bu hangi kiptir?", "‘{v}’ ne bildirir?", dict(fe="{k}: {v}"))],
                          ["-di görülen geçmiş zaman ekidir.", "-miş öğrenilen geçmiş zaman ekidir.", "-yor şimdiki zaman ekidir.", "-acak gelecek zaman ekidir.",
                           "Geniş zaman her zaman yapılan işleri anlatır.", "Haber kipleri işin zamanını bildirir."],
                          [("-miş görülen geçmiş zaman ekidir.", "-miş öğrenilen geçmiş zaman ekidir."), ("-yor gelecek zaman ekidir.", "-yor şimdiki zaman ekidir."),
                           ("Gelir şimdiki zamandır.", "Gelir geniş zamandır."), ("Haber kipleri dilek ve istek bildirir.", "Bunlar dilek kipleridir."),
                           ("Gelecek zamanın eki -di’dir.", "Gelecek zamanın eki -acak/-ecek’tir.")], "haber kipleri",
                          mix=[(K.F(G.kip_q, KIP_HABER, KIP_HABER + ["gereklilik"]), 8), (K.F(G.zaman_q), 12)]))


def k7_dilek(g):
    return I("Y", "dilek-kipleri", "Dilek Kipleri: Gereklilik, İstek, Şart, Emir", "Dilek kipleri",
             "Fiillerin dilek kipleriyle (gereklilik, istek, şart, emir) çekimlenmesini ayırt eder; haber ve dilek kiplerini karşılaştırır.",
             "-meli, -e, -se, emir",
             "Dilek kipleri istek ve gerekliliği anlatır", "gelmeli (gereklilik), gelelim (istek), gelse (şart), gelsin (emir).",
             ["Dilek kipleri işin zamanını değil, dilek, istek, gereklilik ya da emir anlamını bildirir.", "-malı/-meli gereklilik: ‘Erken yatmalısın.’",
              "-a/-e istek: ‘Parka gidelim.’; -sa/-se şart: ‘Çalışsan başarırsın.’", "Emir kipinin 2. tekil kişide eki yoktur: ‘Gel!’; 3. kişide -sın/-sin alır: ‘Gelsin.’"],
             [("‘Her gün kitap okumalıyız.’ hangi kip?", ["-malı eki gereklilik bildirir."], "gereklilik kipi"),
              ("‘Hava güzel olursa pikniğe gideriz.’ ‘olursa’ hangi çekim?", ["-r + -sa: geniş zamanın şartı."], "şart")],
             [("‘Gelsin’ istek kipidir.", "-sin emir kipinin 3. kişi ekidir."), ("‘Okumalı’ gelecek zamandır.", "-malı gereklilik kipidir.")],
             [("Haber kipi ile dilek kipi farkı nedir?", "Haber kipleri zaman bildirir; dilek kipleri istek, gereklilik, şart ya da emir bildirir."),
              ("Emir kipinin eki var mıdır?", "İkinci tekil kişide eki yoktur (gel); öteki kişilerde -sın, -in, -ınız, -sınlar gibi ekler alır.")],
             lambda K: S5(K, [("Hangi dilek kipi?", [(K.F(G.kip_q, KIP_DILEK, KIP_DILEK + ["gecmis", "gelecek"]), 20)]),
                              ("Haber mi, dilek mi?", [(K.F(G.kip_tur), 20)]),
                              ("Boşluğa uygun kip", [(K.F(G.gap, KIP_GAP[:3] + KIP_GAP[8:14]), 7), (K.P(KIP_P, "{k}. Bu hangi kiptir?", "‘{v}’ ne bildirir?", fe="{k}: {v}"), 13)])],
                          ["-meli gereklilik kipinin ekidir.", "Gelelim istek kipiyle çekimlenmiştir.", "Gelse şart kipiyle çekimlenmiştir.", "Gelsin emir kipiyle çekimlenmiştir.",
                           "Dilek kipleri zaman bildirmez.", "Emir kipinin 2. tekil kişide eki yoktur."],
                          [("Gelsin gereklilik kipidir.", "Gelsin emir kipidir."), ("-se gereklilik kipinin ekidir.", "-se şart kipinin ekidir."),
                           ("Dilek kipleri işin zamanını bildirir.", "Zamanı haber kipleri bildirir."), ("Okumalı şart kipidir.", "Okumalı gereklilik kipidir."),
                           ("Gidelim emir kipidir.", "Gidelim istek kipidir.")], "dilek kipleri",
                          mix=[(K.F(G.kip_q, KIP_DILEK, KIP_DILEK + ["gecmis", "gelecek"]), 10), (K.F(G.kip_tur), 10)]))


def k7_ekfiil(g):
    return I("Y", "ek-fiil-ve-birlesik-zamanlar", "Ek-Fiil ve Birleşik Zamanlı Fiiller", "Ek-fiil ve birleşik zaman",
             "Ek-fiilin isimleri yüklem yaptığını ve çekimli fiillere gelerek birleşik zaman oluşturduğunu kavrar.",
             "-di, -miş, -se, -dir; hikâye, rivayet, şart birleşik zamanları",
             "Ek-fiil isimleri yüklem yapar", "Hasta → hastaydı, hastaymış, hastaysa, hastadır. Fiillere gelince birleşik zaman yapar: geliyordu.",
             ["Ek-fiil isim soylu kelimelere gelerek onları yüklem yapar: ‘Kardeşim hastaydı.’", "Ek-fiilin ekleri: -dı/-di (hikâye), -mış/-miş (rivayet), -sa/-se (şart), -dır/-dir (genişletme).",
              "Ek-fiil çekimli fiillere gelince birleşik zamanlı fiil oluşur: geliyordu (şimdiki zamanın hikâyesi).",
              "Ünlüyle biten kelimelerde ek-fiil ‘y’ ile bağlanır: hastaydı, evdeyse."],
             [("<b>yorgunmuş</b> kelimesindeki ek-fiil hangisi?", ["Yorgun bir isimdir.", "-muş ile yüklem olmuş: rivayet."], "rivayet (-miş)"),
              ("<b>okuyacaktı</b> hangi birleşik zaman?", ["-acak gelecek zaman, -tı hikâye."], "gelecek zamanın hikâyesi")],
             [("‘Hastaydı’ kelimesinde -ydı fiil çekim ekidir.", "Hasta bir isimdir; -ydı ek-fiildir."), ("‘Geliyordu’ basit zamanlıdır.", "Şimdiki zamanın hikâyesidir; birleşik zamanlıdır.")],
             [("Ek-fiil nedir?", "İsimleri yüklem yapan ve fiillerle birleşik zaman kuran -di, -miş, -se, -dir ekleridir."),
              ("Birleşik zamanlı fiil nasıl oluşur?", "Haber ya da dilek kipiyle çekimlenmiş fiile ek-fiilin -di, -miş ya da -se eki gelir: gelecekmiş.")],
             lambda K: S5(K, [("İsimlerde ek-fiil", [(K.F(G.ekfiil_q), 20)]),
                              ("Birleşik zaman", [(K.F(G.birlesik_q), 20)]),
                              ("Ek-fiilin ekleri", EKFIIL_G, "Hangi kelimede {g} vardır?", "Hangi kelimede {g} yoktur?")],
                          ["Ek-fiil isimleri yüklem yapar.", "Hastaydı kelimesinde hikâye eki vardır.", "Yorgunmuş kelimesinde rivayet eki vardır.",
                           "Geliyordu şimdiki zamanın hikâyesidir.", "Gelirse geniş zamanın şartıdır.", "Öğretmendir kelimesinde -dir ek-fiildir."],
                          [("Ek-fiil yalnız fiillere gelir.", "İsimlere de gelir ve onları yüklem yapar."), ("Geliyordu basit zamanlı bir fiildir.", "Birleşik zamanlıdır."),
                           ("Hastaymış kelimesinde hikâye eki vardır.", "-ymış rivayet ekidir."), ("Okuyacakmış gelecek zamanın hikâyesidir.", "Gelecek zamanın rivayetidir."),
                           ("-dir eki şart bildirir.", "-dir genişletme ekidir.")], "ek-fiil",
                          mix=[(K.F(G.ekfiil_q), 7), (K.F(G.birlesik_q), 7), (K.G(EKFIIL_G, "Hangi kelimede {g} vardır?", "Hangi kelimede {g} yoktur?"), 6)]))


def k7_bozuk(g):
    return I("Y", "anlatim-bozukluklari", "Anlatım Bozuklukları", "Anlatım bozuklukları",
             "Cümlelerdeki gereksiz sözcük kullanımını, anlamca çelişen sözcükleri, yanlış anlamda kullanılan sözcükleri ve mantık hatalarını bulup düzeltir.",
             "gereksiz sözcük, çelişen sözcük, yanlış anlam, mantık hatası",
             "Açık ve doğru cümle kurmalıyız", "Gereksiz sözcükleri at, çelişen sözcükleri birlikte kullanma, sözcüğü doğru anlamda kullan.",
             ["Aynı anlamı veren iki sözcüğü birlikte kullanmak gereksiz sözcük kullanımıdır: ‘geri iade etmek’.",
              "Anlamca birbiriyle çelişen sözcükleri birlikte kullanmak bozukluktur: ‘kesinlikle belki’.",
              "Bir sözcüğü yanlış anlamda kullanmak anlatımı bozar: ‘kitabın sonucu’ yerine ‘kitabın sonu’.",
              "Sebep ile sonuç birbirine uymuyorsa mantık hatası vardır: ‘Hava soğuk olduğu için tişörtle çıktı.’"],
             [("‘Yaklaşık on kadar kişi geldi.’ cümlesini düzelt.", ["‘yaklaşık’ ile ‘kadar’ aynı anlamı veriyor."], "Yaklaşık on kişi geldi."),
              ("‘Kesinlikle belki gelirim.’ neden bozuk?", ["‘Kesinlikle’ kesinlik, ‘belki’ olasılık bildirir."], "anlamca çelişen sözcükler")],
             [("‘Geri iade etmek’ doğru bir kullanımdır.", "‘İade etmek’ zaten geri vermek demektir."), ("‘Aşağı yukarı tam’ sözü doğrudur.", "Tahmin ile kesinlik çelişir.")],
             [("Anlatım bozukluğunu nasıl bulurum?", "Cümleyi dikkatlice oku; gereksiz, çelişen ya da yanlış anlamda kullanılan sözcük var mı, sebep ile sonuç uyuyor mu bak."),
              ("Gereksiz sözcük nasıl anlaşılır?", "Sözcüğü çıkarınca anlam değişmiyorsa gereksizdir.")],
             lambda K: S5(K, [("Bozukluğun nedeni", [(K.F(bozuk_tur), 20)]),
                              ("Hangi cümle bozuk?", [(K.F(bozuk_var), 20)]),
                              ("Hangi cümle doğru?", [(K.F(bozuk_yok), 20)])],
                          ["‘Geri iade etmek’ sözünde gereksiz sözcük vardır.", "‘Kesinlikle’ ile ‘belki’ anlamca çelişir.", "Sözcüğü çıkarınca anlam değişmiyorsa o sözcük gereksizdir.",
                           "‘Kitabın sonucu’ yerine ‘kitabın sonu’ denmelidir.", "Sebep ve sonuç uyuşmazsa mantık hatası olur.", "Açık cümleler okuyucunun işini kolaylaştırır."],
                          [("‘Yaklaşık on kadar’ sözü doğrudur.", "‘Yaklaşık’ ve ‘kadar’ aynı anlamı verir; biri gereksizdir."),
                           ("Çelişen sözcükler cümleyi güçlendirir.", "Çelişen sözcükler anlatımı bozar."), ("‘Tüm öğrencilerin hepsi’ doğru bir kullanımdır.", "‘Tüm öğrenciler’ yeterlidir."),
                           ("Mantık hatası yazım yanlışıdır.", "Mantık hatası anlamla ilgilidir."), ("‘Galiba kesin’ sözü doğrudur.", "Tahmin ve kesinlik birbirini tutmaz.")], "anlatım bozuklukları",
                          mix=[(K.F(bozuk_tur), 7), (K.F(bozuk_var), 7), (K.F(bozuk_yok), 6)]))


def k8_fiilimsi(g):
    return I("Y", "fiilimsiler", "Fiilimsiler: İsim-Fiil, Sıfat-Fiil, Zarf-Fiil", "Fiilimsiler",
             "Fiilimsileri tanır; isim-fiil, sıfat-fiil ve zarf-fiilleri eklerinden ve cümledeki görevlerinden ayırt eder.",
             "isim-fiil, sıfat-fiil, zarf-fiil ekleri",
             "Fiilimsi fiilden türer ama çekimli değildir", "Okumak (isim-fiil), okuyan çocuk (sıfat-fiil), okuyunca (zarf-fiil).",
             ["Fiillerden türeyen, cümlede isim, sıfat ya da zarf görevinde kullanılan kelimelere fiilimsi denir.",
              "İsim-fiil ekleri: -mak, -mek, -ma, -me, -ış, -iş: ‘Okumak güzeldir.’", "Sıfat-fiil ekleri: -an, -ası, -mez, -ar, -dık, -acak, -mış: ‘gülen çocuk’.",
              "Zarf-fiil ekleri: -ıp, -arak, -ınca, -dıkça, -madan, -ken: ‘Eve gelince ararım.’", "Fiilimsiler çekimli fiil değildir; yüklem olamazlar."],
             [("‘Gülen çocuklar bahçede oynuyordu.’ fiilimsi hangisi?", ["‘oynuyordu’ çekimli fiil, yüklem.", "‘gülen’ -en ekiyle ‘çocuklar’ı niteliyor."], "gülen (sıfat-fiil)"),
              ("‘Eve gelince seni arayacağım.’ fiilimsinin türü?", ["-ince eki zaman bildiriyor."], "zarf-fiil")],
             [("‘Oynuyordu’ bir fiilimsidir.", "Çekimli fiildir; fiilimsi değildir."), ("-me ekini olumsuzluk eki ile karıştırmak.", "‘Okuma yazma öğrendi’ (isim-fiil); ‘Okuma!’ (olumsuz emir).")],
             [("Fiilimsiyi çekimli fiilden nasıl ayırırım?", "Fiilimsiler kip ve kişi eki almaz, cümlede yüklem olmaz; isim, sıfat ya da zarf görevindedir."),
              ("Kalıcı isimler fiilimsi midir?", "Hayır. ‘dondurma, çakmak, yazar’ gibi bir varlığın adı olmuş kelimeler fiilimsi sayılmaz.")],
             lambda K: S5(K, [("Fiilimsiyi bul", [(K.F(G.mark_find, FIILIMSI, FIILIMSI_FIND), 20)]),
                              ("Fiilimsinin türü", [(K.F(G.mark_name, FIILIMSI, FIILIMSI_LAB, "Altı çizili fiilimsinin türü nedir?<br>%s", ["çekimli fiil"]), 20)]),
                              ("Fiilimsi grupları", FIILIMSI_G)],
                          ["Okumak bir isim-fiildir.", "Gülen çocuk sözünde gülen sıfat-fiildir.", "Gelince bir zarf-fiildir.", "Fiilimsiler yüklem olamaz.",
                           "-arak bir zarf-fiil ekidir.", "-an bir sıfat-fiil ekidir."],
                          [("Fiilimsiler çekimli fiildir.", "Fiilimsiler çekimli değildir."), ("-ınca bir isim-fiil ekidir.", "-ınca zarf-fiil ekidir."),
                           ("‘Okuyan’ bir isim-fiildir.", "‘Okuyan’ sıfat-fiildir."), ("‘Dondurma’ bir fiilimsidir.", "Kalıcı isimdir, fiilimsi sayılmaz."),
                           ("Fiilimsiler yüklem olur.", "Fiilimsiler yüklem olamaz.")], "fiilimsiler",
                          mix=[(K.F(G.mark_find, FIILIMSI, FIILIMSI_FIND), 4), (K.G(FIILIMSI_G), 10), (K.P(FIILIMSI_EK, "‘{k}’ ekleri hangi gruptur?", "Hangisi {v}dir?", fe="{k}: {v}"), 6)]))


def k8_oge(g):
    return I("Y", "cumlenin-ogeleri", "Cümlenin Ögeleri", "Cümlenin ögeleri",
             "Cümlenin temel ve yardımcı ögelerini (yüklem, özne, nesne, dolaylı tümleç, zarf tümleci) bulur.",
             "yüklem, özne, nesne, dolaylı tümleç, zarf tümleci",
             "Önce yüklemi bul, sonra soru sor", "Kim/ne? → özne, neyi? → nesne, nereye/nerede/nereden? → dolaylı tümleç, ne zaman/nasıl? → zarf tümleci.",
             ["Cümlede iş, oluş ya da hareket bildiren temel öge yüklemdir; ögeleri bulmaya yüklemden başlarız.",
              "Yükleme ‘kim, ne?’ sorusu sorulur, cevap öznedir.", "Yükleme ‘neyi, ne?’ sorusu sorulur, cevap nesnedir.",
              "‘Nereye, nerede, nereden, kime, kimde?’ sorularının cevabı dolaylı tümleçtir.", "‘Ne zaman, nasıl, niçin, ne kadar?’ sorularının cevabı zarf tümlecidir."],
             [("‘Annem sabah mutfakta kek yaptı.’ nesne hangisi?", ["Yüklem: yaptı.", "Neyi yaptı? — kek."], "kek"),
              ("Aynı cümlede dolaylı tümleç?", ["Nerede yaptı? — mutfakta."], "mutfakta")],
             [("Ögeleri bulurken özneden başlamak.", "Önce yüklem bulunur, sonra yükleme sorular sorulur."), ("‘bahçeye’ zarf tümlecidir.", "‘Nereye?’ sorusunun cevabı dolaylı tümleçtir.")],
             [("Ögeleri hangi sırayla bulurum?", "Önce yüklem, sonra özne, sonra nesne, dolaylı tümleç ve zarf tümleci."),
              ("Gizli özne nedir?", "Cümlede yazılmayan ama yüklemin kişi ekinden anlaşılan öznedir: ‘(Ben) ödevlerimi bitirdim.’")],
             lambda K: S5(K, [("Ögeyi bul", [(K.F(G.mark_find, OGE, OGE_LAB), 20)]),
                              ("Altı çizili öge", [(K.F(G.mark_name, OGE, OGE_LAB, "Altı çizili bölüm hangi ögedir?<br>%s"), 20)]),
                              ("Ögeler ve sorular", OGE_P, "{k} hangi ögedir?", None, dict(fe="{k}: {v}"))],
                          ["Ögeleri bulmaya yüklemden başlanır.", "Yükleme ‘kim?’ sorusu sorularak özne bulunur.", "‘Neyi?’ sorusunun cevabı nesnedir.",
                           "‘Nereye?’ sorusunun cevabı dolaylı tümleçtir.", "‘Ne zaman?’ sorusunun cevabı zarf tümlecidir.", "Özne cümlede yazılmayabilir."],
                          [("Ögeleri bulmaya özneden başlanır.", "Yüklemden başlanır."), ("‘Nerede?’ sorusunun cevabı zarf tümlecidir.", "Dolaylı tümleçtir."),
                           ("Her cümlede nesne bulunur.", "Nesne bulunmayabilir."), ("‘Nasıl?’ sorusunun cevabı nesnedir.", "Zarf tümlecidir."),
                           ("Yüklem cümlenin yardımcı ögesidir.", "Yüklem temel ögedir.")], "cümlenin ögeleri",
                          mix=[(K.F(G.mark_find, OGE, OGE_LAB), 7), (K.F(G.mark_name, OGE, OGE_LAB, "Altı çizili bölüm hangi ögedir?<br>%s"), 7),
                               (K.P(OGE_P, "{k} hangi ögedir?", None, fe="{k}: {v}"), 6)]))


def cati_q(R):
    s_, t = R.choice(CATI)
    return G.it("‘%s’ cümlesinin yüklemi hangi çatıdadır?" % s_, t, [x for x in CATI_T if x != t], "‘%s’: %s." % (s_, t))


def cati_cumle(R):
    t = R.choice(CATI_T[:3])
    good = [s_ for s_, x in CATI if x == t]
    bad = [s_ for s_, x in CATI if x != t]
    a = R.choice(good)
    return G.it("Hangi cümlenin yüklemi %s çatıdadır?" % t, a, R.sample(bad, 3), "‘%s’: %s." % (a, t))


def k8_cati(g):
    return I("Y", "fiilde-cati", "Fiilde Çatı: Etken-Edilgen, Geçişli-Geçişsiz", "Fiilde çatı",
             "Fiilleri öznesine göre etken ve edilgen, nesnesine göre geçişli ve geçişsiz olarak sınıflandırır.",
             "etken ve edilgen, geçişli ve geçişsiz fiiller",
             "Özne belli mi? Nesne alıyor mu?", "Özne belliyse etken (Ali camı kırdı), belli değilse edilgen (Cam kırıldı). Nesne alıyorsa geçişli, almıyorsa geçişsiz.",
             ["Öznesi belli olan fiillere etken fiil denir: ‘Ali camı kırdı.’", "Öznesi belli olmayan, -ıl, -ın ekleriyle kurulan fiillere edilgen fiil denir: ‘Cam kırıldı.’",
              "Nesne alabilen fiillere geçişli fiil denir: okumak, yazmak.", "Nesne almayan fiillere geçişsiz fiil denir: uyumak, gülmek.",
              "Edilgen fiiller nesne almaz; bu yüzden geçişsizdir."],
             [("‘Mektup dün yazıldı.’ çatısı?", ["Mektubu kim yazdı? Belli değil: edilgen.", "Nesne yok: geçişsiz."], "edilgen ve geçişsiz"),
              ("‘Annem çamaşırları yıkadı.’ çatısı?", ["Özne belli: annem.", "Neyi? çamaşırları: geçişli."], "etken ve geçişli")],
             [("‘Koşmak’ geçişli bir fiildir.", "Nesne almaz; geçişsizdir."), ("‘Kırıldı’ etken bir fiildir.", "Öznesi belli değildir; edilgendir.")],
             [("Edilgen fiil nasıl anlaşılır?", "Fiilde -ıl/-ın eki vardır ve işi yapan belli değildir: ‘Kapı açıldı.’"),
              ("Geçişli fiil nasıl anlaşılır?", "Fiile ‘neyi, kimi?’ sorusu sorulabiliyorsa geçişlidir.")],
             lambda K: S5(K, [("Cümlenin çatısı", [(K.F(cati_q), 20)]),
                              ("Geçişli mi, geçişsiz mi?", CATI_G),
                              ("Etken mi, edilgen mi?", CATI_E)],
                          ["Ali camı kırdı cümlesinin yüklemi etkendir.", "Cam kırıldı cümlesinin yüklemi edilgendir.", "Okumak geçişli bir fiildir.", "Uyumak geçişsiz bir fiildir.",
                           "Edilgen fiiller nesne almaz.", "Edilgen fiillerde -ıl ya da -ın eki bulunur."],
                          [("Koşmak geçişli bir fiildir.", "Koşmak geçişsizdir."), ("Yazıldı etken bir fiildir.", "Yazıldı edilgendir."),
                           ("Edilgen fiillerin öznesi bellidir.", "Edilgen fiillerin öznesi belli değildir."), ("Geçişsiz fiiller nesne alır.", "Geçişsiz fiiller nesne almaz."),
                           ("Kırdı edilgen bir fiildir.", "Kırdı etkendir.")], "fiilde çatı",
                          mix=[(K.F(cati_cumle), 8), (K.G(CATI_G), 6), (K.G(CATI_E), 6)]))


def tur_q(rows, kinds, stem):
    def mk(R):
        s_, t = R.choice(rows)
        return G.it(stem % s_, t, [x for x in kinds if x != t], "‘%s’: %s." % (s_, t))
    return mk


def k8_cumle(g):
    return I("Y", "cumle-turleri", "Cümle Türleri", "Cümle türleri",
             "Cümleleri yapısına (basit, birleşik, sıralı, bağlı), yükleminin türüne ve yerine (isim-fiil, kurallı-devrik) ve anlamına (olumlu, olumsuz, soru, ünlem) göre sınıflandırır.",
             "basit, birleşik, sıralı, bağlı; kurallı, devrik; isim ve fiil cümlesi",
             "Cümleyi dört açıdan inceleriz", "Yapısı, yükleminin türü, yükleminin yeri ve anlamı: ‘Okudum bu kitabı.’ devrik bir fiil cümlesidir.",
             ["Yapısına göre: tek yüklemli basit; fiilimsi, şart ya da ‘ki’ ile yan cümle içeren birleşik; virgülle ya da noktalı virgülle bağlanan sıralı; bağlaçla bağlanan bağlı cümle.",
              "Yükleminin türüne göre: yüklemi çekimli fiil olan fiil cümlesi, yüklemi isim olan isim cümlesi.",
              "Yükleminin yerine göre: yüklemi sonda olan kurallı, yüklemi sonda olmayan devrik cümle.", "Anlamına göre: olumlu, olumsuz, soru ve ünlem cümleleri."],
             [("‘Kapıyı açtım, içeri girdim.’ yapısına göre?", ["İki yüklem var, virgülle bağlanmış."], "sıralı cümle"),
              ("‘Geldi sonunda beklediğimiz gün.’ yüklemin yeri ve türü?", ["Yüklem ‘geldi’ başta, çekimli fiil."], "devrik fiil cümlesi")],
             [("‘Bu kitap çok güzel.’ fiil cümlesidir.", "Yüklemi isim olduğu için isim cümlesidir."), ("‘Çok çalıştı ama kazanamadı.’ sıralı cümledir.", "‘ama’ bağlacıyla bağlandığı için bağlı cümledir.")],
             [("Devrik cümle nasıl anlaşılır?", "Yüklem cümlenin sonunda değilse cümle devriktir."), ("Birleşik cümleyi nasıl anlarım?", "Cümlede yüklemden başka fiilimsi, şart eki ya da ‘ki’ ile kurulan bir yan cümle varsa birleşiktir.")],
             lambda K: S5(K, [("Yapısına göre", [(K.F(tur_q(YAPI, YAPI_T, "‘%s’ cümlesi yapısına göre hangisidir?")), 20)]),
                              ("Yüklemin türü ve yeri", [(K.F(tur_q(DIZILIS, DIZILIS_T, "‘%s’ cümlesi hangisidir?")), 20)]),
                              ("Anlamına göre", [(K.F(tur_q(ANLAMCA, ANLAMCA_T, "‘%s’ cümlesi anlamına göre hangisidir?")), 20)])],
                          ["Yüklemi sonda olan cümle kurallıdır.", "Yüklemi isim olan cümle isim cümlesidir.", "Bağlaçla bağlanan cümleler bağlı cümledir.",
                           "Virgülle bağlanan cümleler sıralı cümledir.", "Tek yüklemli cümle basit cümledir.", "Soru cümlesinin sonuna soru işareti konur."],
                          [("Yüklemi başta olan cümle kurallıdır.", "Devriktir."), ("Bu kitap çok güzel cümlesi fiil cümlesidir.", "İsim cümlesidir."),
                           ("Bağlaçla bağlanan cümleler sıralıdır.", "Bağlıdır."), ("Basit cümlede birden çok yüklem vardır.", "Basit cümlede tek yüklem vardır."),
                           ("Olumsuz cümlede yargı gerçekleşmiştir.", "Olumsuz cümlede yargı gerçekleşmemiştir.")], "cümle türleri",
                          mix=[(K.F(tur_q(YAPI, YAPI_T, "‘%s’ cümlesi yapısına göre hangisidir?")), 3), (K.F(tur_q(DIZILIS, DIZILIS_T, "‘%s’ cümlesi hangisidir?")), 3),
                               (K.F(tur_q(ANLAMCA, ANLAMCA_T, "‘%s’ cümlesi anlamına göre hangisidir?")), 2),
                               (K.G({"birleşik cümleler": [s_ for s_, t in YAPI if t == "birleşik cümle"], "bağlı cümleler": [s_ for s_, t in YAPI if t == "bağlı cümle"],
                                     "sıralı cümleler": [s_ for s_, t in YAPI if t == "sıralı cümle"]}), 12)]))


def k8_yazim(g):
    return I("Y", "yazim-kurallari", "Yazım Kuralları", "Yazım kuralları",
             "Birleşik kelimelerin, sayıların, kısaltmaların, ‘her’, ‘hiç’, ‘bir’ ile kurulan kelimelerin ve tarihlerin yazımına ilişkin kuralları uygular.",
             "bitişik ve ayrı yazılan kelimeler, sayılar, kısaltmalar, tarih",
             "Bazı kelimeler bitişik, bazıları ayrı yazılır", "Herkes, hiçbir, birçok bitişik; her şey, bir şey, on beş ayrı yazılır. Kısaltma ve rakamlara gelen ek kesmeyle ayrılır.",
             ["Sayılar ayrı yazılır: on beş, yüz kırk iki.", "‘Herkes, hiçbir, birçok, birdenbire, yalnızca’ bitişik; ‘her şey, bir şey, pek çok’ ayrı yazılır.",
              "Kısaltmalara ve rakamlara gelen ekler kesmeyle ayrılır: TBMM’de, 3’üncü.", "Belirli bir tarih bildiren ay ve gün adları büyük harfle başlar: 19 Mayıs 1919.",
              "Anlam kayması olan birleşik kelimeler bitişik yazılır: ayakkabı, hanımeli, Karadeniz."],
             [("‘Herşey’ mi, ‘her şey’ mi?", ["‘her’ ile kurulan bu kelime ayrı yazılır."], "her şey"),
              ("‘TBMM de’ nasıl yazılır?", ["Kısaltmaya gelen ek kesmeyle ayrılır."], "TBMM’de")],
             [("hiç bir", "hiçbir"), ("herşey", "her şey"), ("onbeş", "on beş")],
             [("‘Hiçbir’ neden bitişik yazılır?", "Yazım kılavuzunda kalıplaşmış bir kelime olarak bitişik yazılır; ‘her şey’ ise ayrı yazılır."),
              ("Saat nasıl yazılır?", "Saat ve dakika arasına nokta konur: 09.30.")],
             lambda K: S5(K, [("Doğru yazılmış cümle", [(K.F(G.sent_right, YAZIM), 20)]),
                              ("Yanlış yazılmış cümle", [(K.F(G.sent_wrong, YAZIM), 20)]),
                              ("Doğru yazım", [(K.F(G.spell, YAZIM_P), 20)])],
                          ["Sayılar ayrı yazılır.", "‘Herkes’ bitişik yazılır.", "‘Her şey’ ayrı yazılır.", "Kısaltmalara gelen ekler kesmeyle ayrılır.",
                           "Saat ile dakika arasına nokta konur.", "‘Hiçbir’ bitişik yazılır."],
                          [("‘Hiçbir’ ayrı yazılır.", "Bitişik yazılır."), ("‘Herşey’ bitişik yazılır.", "‘Her şey’ ayrı yazılır."), ("Sayılar bitişik yazılır.", "Ayrı yazılır."),
                           ("Kısaltmalara gelen ekler bitişik yazılır.", "Kesmeyle ayrılır."), ("Saat ile dakika arasına virgül konur.", "Nokta konur.")], "yazım kuralları",
                          mix=[(K.F(G.sent_right, YAZIM), 6), (K.F(G.sent_wrong, YAZIM), 6), (K.F(G.spell, YAZIM_P), 8)]))


def UNITS(grade):
    if grade == "7-sinif":
        return [f(grade) for f in (k7_fiilanlam, k7_haber, k7_dilek, k7_ekfiil, k7_bozuk)]
    return [f(grade) for f in (k8_fiilimsi, k8_oge, k8_cati, k8_cumle, k8_yazim)]
