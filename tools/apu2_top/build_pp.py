# -*- coding: utf-8 -*-
"""privacypolicy.html に de fr it es pt tr sv nl pl th nb da を 足す → out/privacypolicy.html"""
import os, re
import brand
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "en_privacy.html"), encoding="utf-8").read()
LINE = "https://line.me/ti/g2/bNMNEcyFfTX1-QEg9Jv48UjSb-_U2iFtuk_90g?utm_source=invitation&amp;utm_medium=link_copy&amp;utm_campaign=default"

P = {
 "de": dict(name="Deutsch", title="Datenschutzerklärung", back="Zurück", hl="de", upd="Erstellt am: 16. Oktober 2026",
  lead="aplus (apu2.com) ist eine kostenlose Lernseite, betrieben von Aplus Inc. (えいぷら Aplus). Hier erklären wir, welche Informationen wir nutzen und wofür.",
  s=[("1. Welche Informationen wir nutzen", ["Dein Lernverlauf und deine Einstellungen (Antworten, Fortschritt, Punkte). Sie werden in deinem Browser und mit einer zufälligen ID auf unserem Server gespeichert. Für die Nutzung brauchen wir weder Namen noch E-Mail-Adresse oder Anschrift.",
       "Zugriffsdaten wie aufgerufene Seiten, Gerät, Browser und ungefährer Standort, die Google Analytics mit Cookies erfasst.",
       "Cookies, die Google AdSense für die Anzeige von Werbung verwendet.", "Nachrichten, die du uns über LINE schickst."]),
     ("2. Wofür wir sie nutzen", ["Um deinen Lernstand zu speichern und passende Aufgaben zu zeigen.", "Um zu verstehen, wie die Seite genutzt wird, und sie zu verbessern.",
       "Um Werbung zu zeigen, damit die Seite kostenlos bleibt.", "Um deine Fragen zu beantworten."]),
     ("3. Dienste, die wir nutzen", ["Google Analytics (Google LLC): {ga}Wie Google Daten verwendet{/a}.",
       "Google AdSense (Google LLC): Google und seine Partner können Cookies verwenden, um Werbung auf Grundlage deiner Besuche auf dieser und anderen Websites zu zeigen. Personalisierte Werbung kannst du in den {ads}Google-Anzeigeneinstellungen{/a} ausschalten.",
       "LINE (LY Corporation): für unsere Community-Gruppe und für Anfragen."]),
     ("4. Weitergabe", ["Wir verkaufen deine Informationen nicht. Wir geben sie nicht an andere weiter, außer an die oben genannten Dienste oder wenn ein Gesetz es verlangt."]),
     ("5. Daten löschen", ["Nutze die Zurücksetzen-Taste auf jeder Seite oder lösche die Browserdaten. Wenn Daten auf unserem Server gelöscht werden sollen, schreib uns über LINE."]),
     ("6. Kinder", ["Wenn du jünger als 13 Jahre bist, nutze die Seite bitte zusammen mit deinen Eltern oder einer erziehungsberechtigten Person."]),
     ("7. Änderungen", ["Wir können diese Erklärung ändern. Die neue Fassung gilt, sobald sie auf dieser Seite steht."]),
     ("8. Kontakt", ["Bitte schreib uns über {line}LINE{/a}."])]),
 "fr": dict(name="Français", title="Politique de confidentialité", back="Retour", hl="fr", upd="Établie le : 16 octobre 2026",
  lead="aplus (apu2.com) est un site d’apprentissage gratuit géré par Aplus Inc. (えいぷら Aplus). Cette page explique quelles informations nous utilisons et pourquoi.",
  s=[("1. Informations utilisées", ["Ton historique d’apprentissage et tes réglages (réponses, progression, scores). Ils sont enregistrés dans ton navigateur et sur notre serveur avec un identifiant aléatoire. Nous ne demandons ni nom, ni e-mail, ni adresse pour utiliser le site.",
       "Les données de connexion, comme les pages vues, l’appareil, le navigateur et la région approximative, collectées par Google Analytics avec des cookies.",
       "Les cookies utilisés par Google AdSense pour afficher des publicités.", "Les messages que tu nous envoies sur LINE."]),
     ("2. Pourquoi nous les utilisons", ["Pour enregistrer ta progression et te proposer les bonnes questions.", "Pour comprendre comment le site est utilisé et l’améliorer.",
       "Pour afficher des publicités qui permettent au site de rester gratuit.", "Pour répondre à tes questions."]),
     ("3. Services utilisés", ["Google Analytics (Google LLC) : {ga}Comment Google utilise les données{/a}.",
       "Google AdSense (Google LLC) : Google et ses partenaires peuvent utiliser des cookies pour afficher des publicités selon tes visites sur ce site et d’autres sites. Tu peux désactiver les annonces personnalisées dans les {ads}paramètres des annonces Google{/a}.",
       "LINE (LY Corporation) : pour notre groupe communautaire et le contact."]),
     ("4. Partage", ["Nous ne vendons pas tes informations. Nous ne les transmettons à personne, sauf aux services ci-dessus ou si la loi l’exige."]),
     ("5. Supprimer tes données", ["Utilise le bouton de réinitialisation de chaque page ou efface les données du navigateur. Pour supprimer les données enregistrées sur notre serveur, contacte-nous sur LINE."]),
     ("6. Enfants", ["Si tu as moins de 13 ans, utilise le site avec un parent ou un tuteur."]),
     ("7. Modifications", ["Cette politique peut être mise à jour. La nouvelle version s’applique dès sa publication sur cette page."]),
     ("8. Contact", ["Contacte-nous sur {line}LINE{/a}."])]),
 "it": dict(name="Italiano", title="Informativa sulla privacy", back="Indietro", hl="it", upd="Redatta il: 16 ottobre 2026",
  lead="aplus (apu2.com) è un sito gratuito per imparare, gestito da Aplus Inc. (えいぷら Aplus). Questa pagina spiega quali informazioni usiamo e perché.",
  s=[("1. Informazioni che usiamo", ["La tua cronologia di studio e le tue impostazioni (risposte, progressi, punteggi). Sono salvate nel tuo browser e sul nostro server con un ID casuale. Per usare il sito non chiediamo nome, e-mail o indirizzo.",
       "Dati di accesso come pagine visitate, dispositivo, browser e posizione approssimativa, raccolti da Google Analytics tramite cookie.",
       "Cookie usati da Google AdSense per mostrare annunci.", "Messaggi che ci invii su LINE."]),
     ("2. Perché le usiamo", ["Per salvare i tuoi progressi e proporti le domande giuste.", "Per capire come viene usato il sito e migliorarlo.",
       "Per mostrare annunci che mantengono il sito gratuito.", "Per rispondere alle tue domande."]),
     ("3. Servizi che usiamo", ["Google Analytics (Google LLC): {ga}Come Google utilizza i dati{/a}.",
       "Google AdSense (Google LLC): Google e i suoi partner possono usare cookie per mostrare annunci in base alle tue visite a questo e ad altri siti. Puoi disattivare gli annunci personalizzati nelle {ads}Impostazioni annunci di Google{/a}.",
       "LINE (LY Corporation): per il nostro gruppo della community e per i contatti."]),
     ("4. Condivisione", ["Non vendiamo le tue informazioni e non le diamo ad altri, tranne ai servizi indicati sopra o quando lo richiede la legge."]),
     ("5. Cancellare i dati", ["Usa il pulsante di azzeramento in ogni pagina oppure cancella i dati del browser. Per cancellare i dati salvati sul nostro server, contattaci su LINE."]),
     ("6. Minori", ["Se hai meno di 13 anni, usa il sito insieme a un genitore o a un tutore."]),
     ("7. Modifiche", ["Possiamo aggiornare questa informativa. La nuova versione vale da quando viene pubblicata su questa pagina."]),
     ("8. Contatti", ["Contattaci su {line}LINE{/a}."])]),
 "es": dict(name="Español", title="Política de privacidad", back="Volver", hl="es", upd="Fecha de creación: 16 de octubre de 2026",
  lead="aplus (apu2.com) es un sitio gratuito para aprender idiomas y matemáticas, gestionado por Aplus Inc. (えいぷら Aplus). Esta página explica qué información usamos y para qué.",
  s=[("1. Información que usamos", ["Tu historial de estudio y tus ajustes (respuestas, progreso, puntuaciones). Se guardan en tu navegador y en nuestro servidor con un identificador aleatorio. Para usar el sitio no pedimos tu nombre, correo electrónico ni dirección.",
       "Datos de acceso como las páginas vistas, el dispositivo, el navegador y la ubicación aproximada, que Google Analytics recoge con cookies.",
       "Cookies que usa Google AdSense para mostrar anuncios.", "Mensajes que nos envías por LINE."]),
     ("2. Para qué la usamos", ["Para guardar tu progreso y mostrarte las preguntas adecuadas.", "Para entender cómo se usa el sitio y mejorarlo.",
       "Para mostrar anuncios que mantienen el sitio gratis.", "Para responder a tus preguntas."]),
     ("3. Servicios que usamos", ["Google Analytics (Google LLC): {ga}Cómo usa Google los datos{/a}.",
       "Google AdSense (Google LLC): Google y sus socios pueden usar cookies para mostrar anuncios según tus visitas a este y a otros sitios. Puedes desactivar los anuncios personalizados en la {ads}configuración de anuncios de Google{/a}.",
       "LINE (LY Corporation): para nuestro grupo de la comunidad y el contacto."]),
     ("4. Cesión", ["No vendemos tu información ni la cedemos a terceros, salvo a los servicios anteriores o cuando lo exija la ley."]),
     ("5. Borrar tus datos", ["Usa el botón de reinicio de cada página o borra los datos del navegador. Para borrar los datos guardados en nuestro servidor, escríbenos por LINE."]),
     ("6. Menores", ["Si tienes menos de 13 años, usa el sitio con tu madre, tu padre o tu tutor."]),
     ("7. Cambios", ["Podemos actualizar esta política. La nueva versión se aplica desde que se publica en esta página."]),
     ("8. Contacto", ["Escríbenos por {line}LINE{/a}."])]),
 "pt": dict(name="Português", title="Política de privacidade", back="Voltar", hl="pt-BR", upd="Data de criação: 16 de outubro de 2026",
  lead="O aplus (apu2.com) é um site gratuito para aprender, mantido pela Aplus Inc. (えいぷら Aplus). Esta página explica quais informações usamos e por quê.",
  s=[("1. Informações que usamos", ["Seu histórico de estudo e suas configurações (respostas, progresso, pontuações). Eles ficam salvos no seu navegador e no nosso servidor com um ID aleatório. Para usar o site, não pedimos nome, e-mail nem endereço.",
       "Dados de acesso, como páginas vistas, dispositivo, navegador e localização aproximada, coletados pelo Google Analytics com cookies.",
       "Cookies usados pelo Google AdSense para mostrar anúncios.", "Mensagens que você nos envia pelo LINE."]),
     ("2. Por que usamos", ["Para salvar seu progresso e mostrar as questões certas.", "Para entender como o site é usado e melhorá-lo.",
       "Para mostrar anúncios que mantêm o site gratuito.", "Para responder às suas perguntas."]),
     ("3. Serviços que usamos", ["Google Analytics (Google LLC): {ga}Como o Google usa os dados{/a}.",
       "Google AdSense (Google LLC): o Google e seus parceiros podem usar cookies para mostrar anúncios com base nas suas visitas a este e a outros sites. Você pode desativar os anúncios personalizados nas {ads}configurações de anúncios do Google{/a}.",
       "LINE (LY Corporation): usado para o nosso grupo da comunidade e para contato."]),
     ("4. Compartilhamento", ["Não vendemos suas informações nem as repassamos a terceiros, exceto aos serviços acima ou quando a lei exigir."]),
     ("5. Apagar seus dados", ["Use o botão de reiniciar em cada página ou apague os dados do navegador. Para apagar os dados salvos no nosso servidor, fale com a gente pelo LINE."]),
     ("6. Crianças", ["Se você tem menos de 13 anos, use o site junto com seus pais ou responsáveis."]),
     ("7. Alterações", ["Podemos atualizar esta política. A nova versão vale a partir do momento em que for publicada nesta página."]),
     ("8. Contato", ["Fale com a gente pelo {line}LINE{/a}."])]),
 "tr": dict(name="Türkçe", title="Gizlilik politikası", back="Geri", hl="tr", upd="Oluşturulma tarihi: 16 Ekim 2026",
  lead="aplus (apu2.com), Aplus Inc. (えいぷら Aplus) tarafından işletilen ücretsiz bir öğrenme sitesidir. Bu sayfada hangi bilgileri neden kullandığımızı açıklıyoruz.",
  s=[("1. Kullandığımız bilgiler", ["Öğrenme geçmişin ve ayarların (cevaplar, ilerleme, puanlar). Bunlar tarayıcında ve rastgele bir kimlikle sunucumuzda saklanır. Siteyi kullanmak için adını, e-posta adresini ya da adresini istemiyoruz.",
       "Google Analytics’in çerezlerle topladığı, görüntülenen sayfalar, cihaz, tarayıcı ve yaklaşık konum gibi erişim verileri.",
       "Google AdSense’in reklam göstermek için kullandığı çerezler.", "LINE üzerinden bize gönderdiğin mesajlar."]),
     ("2. Neden kullanıyoruz", ["İlerlemeni kaydetmek ve sana uygun soruları göstermek için.", "Sitenin nasıl kullanıldığını anlamak ve geliştirmek için.",
       "Sitenin ücretsiz kalmasını sağlayan reklamları göstermek için.", "Sorularını cevaplamak için."]),
     ("3. Kullandığımız hizmetler", ["Google Analytics (Google LLC): {ga}Google verileri nasıl kullanır{/a}.",
       "Google AdSense (Google LLC): Google ve iş ortakları, bu siteye ve başka sitelere yaptığın ziyaretlere göre reklam göstermek için çerez kullanabilir. Kişiselleştirilmiş reklamları {ads}Google Reklam Ayarları{/a} sayfasından kapatabilirsin.",
       "LINE (LY Corporation): topluluk grubumuz ve iletişim için."]),
     ("4. Paylaşım", ["Bilgilerini satmayız. Yukarıdaki hizmetler ve yasaların gerektirdiği durumlar dışında kimseyle paylaşmayız."]),
     ("5. Verilerini silme", ["Her sayfadaki sıfırlama düğmesini kullanabilir ya da tarayıcı verilerini silebilirsin. Sunucumuzdaki verilerin silinmesi için bize LINE üzerinden yaz."]),
     ("6. Çocuklar", ["13 yaşından küçüksen siteyi annen, baban ya da velinle birlikte kullan."]),
     ("7. Değişiklikler", ["Bu politikayı güncelleyebiliriz. Yeni sürüm bu sayfada yayımlandığı andan itibaren geçerlidir."]),
     ("8. İletişim", ["Lütfen bize {line}LINE{/a} üzerinden yaz."])]),
 "sv": dict(name="Svenska", title="Integritetspolicy", back="Tillbaka", hl="sv", upd="Skapad: 26 november 2026",
  lead="aplus (apu2.com) är en gratis webbplats för lärande som drivs av Aplus Inc. (えいぷら Aplus). Här förklarar vi vilken information vi använder och varför.",
  s=[("1. Information vi använder", ["Din studiehistorik och dina inställningar (svar, framsteg, poäng). De sparas i din webbläsare och på vår server med ett slumpmässigt ID. Vi frågar inte efter namn, e-postadress eller adress för att du ska kunna använda webbplatsen.",
       "Åtkomstdata, till exempel besökta sidor, enhet, webbläsare och ungefärlig plats, som Google Analytics samlar in med cookies.",
       "Cookies som Google AdSense använder för att visa annonser.", "Meddelanden som du skickar till oss på LINE."]),
     ("2. Varför vi använder den", ["För att spara dina framsteg och visa rätt frågor.", "För att förstå hur webbplatsen används och göra den bättre.",
       "För att visa annonser som gör att webbplatsen kan vara gratis.", "För att svara på dina frågor."]),
     ("3. Tjänster vi använder", ["Google Analytics (Google LLC): {ga}Hur Google använder data{/a}.",
       "Google AdSense (Google LLC): Google och dess partner kan använda cookies för att visa annonser utifrån dina besök på den här och andra webbplatser. Du kan stänga av anpassade annonser i {ads}Googles annonsinställningar{/a}.",
       "LINE (LY Corporation): för vår gemenskapsgrupp och för kontakt."]),
     ("4. Delning", ["Vi säljer inte din information. Vi lämnar inte ut den till andra, utom till tjänsterna ovan eller när lagen kräver det."]),
     ("5. Radera dina data", ["Använd återställningsknappen på varje sida eller radera webbläsarens data. Om du vill att data på vår server ska raderas, skriv till oss på LINE."]),
     ("6. Barn", ["Om du är yngre än 13 år, använd webbplatsen tillsammans med en förälder eller vårdnadshavare."]),
     ("7. Ändringar", ["Vi kan uppdatera den här policyn. Den nya versionen gäller från det att den publiceras på den här sidan."]),
     ("8. Kontakt", ["Skriv till oss på {line}LINE{/a}."])]),
}

P["nl"] = dict(name="Nederlands", title="Privacybeleid", back="Terug", hl="nl", upd="Opgesteld: 30 november 2026",
  lead="aplus (apu2.com) is een gratis leersite van Aplus Inc. (えいぷら Aplus). Hier leggen we uit welke informatie we gebruiken en waarvoor.",
  s=[("1. Welke informatie we gebruiken", ["Je leergeschiedenis en je instellingen (antwoorden, voortgang, scores). Die worden in je browser en met een willekeurige ID op onze server bewaard. Voor het gebruik van de site vragen we geen naam, e-mailadres of adres.",
       "Gegevens over je bezoek, zoals bekeken pagina’s, apparaat, browser en ongeveer je locatie, die Google Analytics met cookies verzamelt.",
       "Cookies die Google AdSense gebruikt om advertenties te tonen.", "Berichten die je ons via LINE stuurt."]),
     ("2. Waarvoor we die gebruiken", ["Om je voortgang te bewaren en je de juiste vragen te geven.", "Om te begrijpen hoe de site wordt gebruikt en hem te verbeteren.",
       "Om advertenties te tonen, zodat de site gratis blijft.", "Om je vragen te beantwoorden."]),
     ("3. Diensten die we gebruiken", ["Google Analytics (Google LLC): {ga}Hoe Google gegevens gebruikt{/a}.",
       "Google AdSense (Google LLC): Google en zijn partners kunnen cookies gebruiken om advertenties te tonen op basis van je bezoeken aan deze en andere websites. Gepersonaliseerde advertenties kun je uitzetten in de {ads}advertentie-instellingen van Google{/a}.",
       "LINE (LY Corporation): voor onze communitygroep en voor contact."]),
     ("4. Delen", ["We verkopen je informatie niet. We geven die niet aan anderen, behalve aan de diensten hierboven of als de wet het eist."]),
     ("5. Gegevens verwijderen", ["Gebruik de resetknop op elke pagina of wis je browsergegevens. Wil je gegevens op onze server laten verwijderen, stuur ons dan een bericht via LINE."]),
     ("6. Kinderen", ["Ben je jonger dan 13 jaar, gebruik de site dan samen met een ouder of voogd."]),
     ("7. Wijzigingen", ["We kunnen dit beleid aanpassen. De nieuwe versie geldt zodra ze op deze pagina staat."]),
     ("8. Contact", ["Neem contact met ons op via {line}LINE{/a}."])])
P["pl"] = dict(name="Polski", title="Polityka prywatności", back="Wstecz", hl="pl", upd="Data utworzenia: 30 listopada 2026 r.",
  lead="aplus (apu2.com) to darmowa strona do nauki prowadzona przez Aplus Inc. (えいぷら Aplus). Wyjaśniamy tu, jakich informacji używamy i w jakim celu.",
  s=[("1. Jakich informacji używamy", ["Twojej historii nauki i ustawień (odpowiedzi, postępy, wyniki). Są zapisywane w twojej przeglądarce oraz na naszym serwerze z losowym identyfikatorem. Do korzystania ze strony nie potrzebujemy imienia i nazwiska, adresu e-mail ani adresu zamieszkania.",
       "Danych o odwiedzinach, takich jak oglądane strony, urządzenie, przeglądarka i przybliżona lokalizacja, które Google Analytics zbiera za pomocą plików cookie.",
       "Plików cookie, których Google AdSense używa do wyświetlania reklam.", "Wiadomości, które wysyłasz nam przez LINE."]),
     ("2. W jakim celu", ["Żeby zapisać twoje postępy i pokazywać odpowiednie zadania.", "Żeby zrozumieć, jak strona jest używana, i ją ulepszać.",
       "Żeby wyświetlać reklamy, dzięki którym strona pozostaje darmowa.", "Żeby odpowiadać na twoje pytania."]),
     ("3. Usługi, z których korzystamy", ["Google Analytics (Google LLC): {ga}Jak Google wykorzystuje dane{/a}.",
       "Google AdSense (Google LLC): Google i jego partnerzy mogą używać plików cookie, aby wyświetlać reklamy na podstawie twoich wizyt na tej i innych stronach. Reklamy spersonalizowane możesz wyłączyć w {ads}ustawieniach reklam Google{/a}.",
       "LINE (LY Corporation): do naszej grupy społeczności i kontaktu."]),
     ("4. Udostępnianie", ["Nie sprzedajemy twoich informacji. Nie przekazujemy ich innym, z wyjątkiem usług wymienionych powyżej lub gdy wymaga tego prawo."]),
     ("5. Usuwanie danych", ["Użyj przycisku resetowania na każdej stronie albo usuń dane przeglądarki. Aby usunąć dane zapisane na naszym serwerze, napisz do nas przez LINE."]),
     ("6. Dzieci", ["Jeśli masz mniej niż 13 lat, korzystaj ze strony razem z rodzicem lub opiekunem."]),
     ("7. Zmiany", ["Możemy zmieniać tę politykę. Nowa wersja obowiązuje od chwili opublikowania jej na tej stronie."]),
     ("8. Kontakt", ["Napisz do nas przez {line}LINE{/a}."])])
P["th"] = dict(name="ไทย", title="นโยบายความเป็นส่วนตัว", back="กลับ", hl="th", upd="จัดทำเมื่อ: 30 พฤศจิกายน 2569",
  lead="aplus (apu2.com) เป็นเว็บไซต์เรียนฟรีที่ดำเนินการโดย Aplus Inc. (えいぷら Aplus) หน้านี้อธิบายว่าเราใช้ข้อมูลอะไรและใช้เพื่ออะไร",
  s=[("1. ข้อมูลที่เราใช้", ["ประวัติการเรียนและการตั้งค่าของคุณ (คำตอบ ความก้าวหน้า คะแนน) ซึ่งบันทึกไว้ในเบราว์เซอร์ของคุณและบนเซิร์ฟเวอร์ของเราพร้อมรหัสแบบสุ่ม การใช้เว็บไซต์ไม่ต้องให้ชื่อ อีเมล หรือที่อยู่",
       "ข้อมูลการเข้าชม เช่น หน้าที่ดู อุปกรณ์ เบราว์เซอร์ และตำแหน่งโดยประมาณ ซึ่ง Google Analytics เก็บด้วยคุกกี้",
       "คุกกี้ที่ Google AdSense ใช้เพื่อแสดงโฆษณา", "ข้อความที่คุณส่งถึงเราทาง LINE"]),
     ("2. วัตถุประสงค์", ["เพื่อบันทึกความก้าวหน้าและแสดงคำถามที่เหมาะกับคุณ", "เพื่อเข้าใจว่าเว็บไซต์ถูกใช้อย่างไรและปรับปรุงให้ดีขึ้น",
       "เพื่อแสดงโฆษณาที่ช่วยให้เว็บไซต์ใช้ได้ฟรี", "เพื่อตอบคำถามของคุณ"]),
     ("3. บริการที่เราใช้", ["Google Analytics (Google LLC): {ga}วิธีที่ Google ใช้ข้อมูล{/a}",
       "Google AdSense (Google LLC): Google และพาร์ทเนอร์อาจใช้คุกกี้เพื่อแสดงโฆษณาตามการเข้าชมเว็บไซต์นี้และเว็บไซต์อื่นของคุณ คุณปิดโฆษณาที่ปรับตามความสนใจได้ใน {ads}การตั้งค่าโฆษณาของ Google{/a}",
       "LINE (LY Corporation): ใช้สำหรับกลุ่มชุมชนและการติดต่อ"]),
     ("4. การเปิดเผยข้อมูล", ["เราไม่ขายข้อมูลของคุณ และไม่ให้ข้อมูลแก่ผู้อื่น ยกเว้นบริการข้างต้นหรือเมื่อกฎหมายกำหนด"]),
     ("5. การลบข้อมูล", ["ใช้ปุ่มรีเซ็ตในแต่ละหน้า หรือล้างข้อมูลเบราว์เซอร์ หากต้องการลบข้อมูลบนเซิร์ฟเวอร์ของเรา โปรดติดต่อเราทาง LINE"]),
     ("6. เด็ก", ["หากคุณอายุต่ำกว่า 13 ปี โปรดใช้เว็บไซต์ร่วมกับผู้ปกครอง"]),
     ("7. การเปลี่ยนแปลง", ["เราอาจปรับปรุงนโยบายนี้ ฉบับใหม่มีผลตั้งแต่เผยแพร่บนหน้านี้"]),
     ("8. ติดต่อเรา", ["โปรดติดต่อเราทาง {line}LINE{/a}"])])


def link(s, hl):
    s = s.replace("{ga}", '<a href="https://policies.google.com/technologies/partner-sites?hl=%s" target="_blank" rel="noopener">' % hl)
    s = s.replace("{ads}", '<a href="https://adssettings.google.com/" target="_blank" rel="noopener">')
    s = s.replace("{line}", '<a href="%s" target="_blank" rel="noopener">' % LINE)
    return s.replace("{/a}", "</a>")

P["nb"] = dict(name="Norsk", title="Personvernerklæring", back="Tilbake", hl="nb", upd="Opprettet: 9. desember 2026",
  lead="aplus (apu2.com) er et gratis læringsnettsted som drives av Aplus Inc. (えいぷら Aplus). Her forklarer vi hvilken informasjon vi bruker og hvorfor.",
  s=[("1. Informasjon vi bruker", ["Læringshistorikken og innstillingene dine (svar, framgang, poeng). De lagres i nettleseren din og på serveren vår med en tilfeldig ID. Vi ber ikke om navn, e-postadresse eller adresse for at du skal kunne bruke nettstedet.",
       "Tilgangsdata, for eksempel besøkte sider, enhet, nettleser og omtrentlig sted, som Google Analytics samler inn med informasjonskapsler.",
       "Informasjonskapsler som Google AdSense bruker for å vise annonser.", "Meldinger du sender oss på LINE."]),
     ("2. Hvorfor vi bruker den", ["For å lagre framgangen din og vise riktige oppgaver.", "For å forstå hvordan nettstedet brukes, og gjøre det bedre.",
       "For å vise annonser som gjør at nettstedet kan være gratis.", "For å svare på spørsmålene dine."]),
     ("3. Tjenester vi bruker", ["Google Analytics (Google LLC): {ga}Hvordan Google bruker data{/a}.",
       "Google AdSense (Google LLC): Google og partnerne deres kan bruke informasjonskapsler for å vise annonser basert på besøkene dine på dette og andre nettsteder. Du kan slå av tilpassede annonser i {ads}Googles annonseinnstillinger{/a}.",
       "LINE (LY Corporation): for fellesskapsgruppen vår og for kontakt."]),
     ("4. Deling", ["Vi selger ikke informasjonen din. Vi gir den ikke videre til andre, unntatt til tjenestene ovenfor eller når loven krever det."]),
     ("5. Slette dataene dine", ["Bruk tilbakestillingsknappen på hver side, eller slett nettleserdataene. Hvis du vil at data på serveren vår skal slettes, skriv til oss på LINE."]),
     ("6. Barn", ["Hvis du er yngre enn 13 år, bruk nettstedet sammen med en forelder eller foresatt."]),
     ("7. Endringer", ["Vi kan oppdatere denne erklæringen. Den nye versjonen gjelder fra den blir publisert på denne siden."]),
     ("8. Kontakt", ["Skriv til oss på {line}LINE{/a}."])])
P["da"] = dict(name="Dansk", title="Privatlivspolitik", back="Tilbage", hl="da", upd="Oprettet: 9. december 2026",
  lead="aplus (apu2.com) er et gratis læringssite, der drives af Aplus Inc. (えいぷら Aplus). Her forklarer vi, hvilke oplysninger vi bruger, og hvorfor.",
  s=[("1. Oplysninger, vi bruger", ["Din læringshistorik og dine indstillinger (svar, fremskridt, point). De gemmes i din browser og på vores server med et tilfældigt ID. Vi beder ikke om navn, e-mailadresse eller adresse, for at du kan bruge sitet.",
       "Adgangsdata, for eksempel besøgte sider, enhed, browser og omtrentlig placering, som Google Analytics indsamler med cookies.",
       "Cookies, som Google AdSense bruger til at vise annoncer.", "Beskeder, du sender os på LINE."]),
     ("2. Hvorfor vi bruger dem", ["For at gemme dine fremskridt og vise de rigtige opgaver.", "For at forstå, hvordan sitet bruges, og gøre det bedre.",
       "For at vise annoncer, så sitet kan være gratis.", "For at svare på dine spørgsmål."]),
     ("3. Tjenester, vi bruger", ["Google Analytics (Google LLC): {ga}Sådan bruger Google data{/a}.",
       "Google AdSense (Google LLC): Google og deres partnere kan bruge cookies til at vise annoncer ud fra dine besøg på dette og andre websteder. Du kan slå tilpassede annoncer fra i {ads}Googles annonceindstillinger{/a}.",
       "LINE (LY Corporation): til vores fællesskabsgruppe og til kontakt."]),
     ("4. Deling", ["Vi sælger ikke dine oplysninger. Vi giver dem ikke videre til andre, undtagen til tjenesterne ovenfor, eller når loven kræver det."]),
     ("5. Slet dine data", ["Brug nulstillingsknappen på hver side, eller slet browserens data. Hvis du vil have data på vores server slettet, så skriv til os på LINE."]),
     ("6. Børn", ["Hvis du er under 13 år, så brug sitet sammen med en forælder eller værge."]),
     ("7. Ændringer", ["Vi kan opdatere denne politik. Den nye version gælder fra det tidspunkt, hvor den bliver offentliggjort på denne side."]),
     ("8. Kontakt", ["Skriv til os på {line}LINE{/a}."])])


def fr(s):
    return re.sub(r" ([:;?!])", " \\1", s)


arts, tabs = "", ""
for L, d in P.items():
    body = '<h1>%s</h1><p class="upd">%s</p><p class="lead">%s</p>' % (d["title"], d["upd"], d["lead"])
    for h, items in d["s"]:
        body += "<h2>%s</h2><ul>%s</ul>" % (h, "".join("<li>%s</li>" % link(x, d["hl"]) for x in items))
    if L == "fr":
        body = fr(body)
    arts += '<article id="pp-%s" lang="%s" data-title="%s" data-back="%s" hidden>\n%s\n</article>\n' % (L, L, d["title"], d["back"], body)
    tabs += '<button type="button" data-l="%s" lang="%s">%s</button>' % (L, L, d["name"])

s = src
s = s.replace("</nav>\n<article id=\"pp-en\"", tabs + "</nav>\n<article id=\"pp-en\"", 1)
s = s.replace("</article>\n</main>", "</article>\n" + arts + "</main>", 1)
a = "var ORDER=['en', 'ja', 'vi', 'id', 'zh', 'tw', 'ko'];"
assert a in s
s = s.replace(a, "var ORDER=['en', 'ja', 'vi', 'id', 'zh', 'tw', 'ko', 'de', 'fr', 'it', 'es', 'pt', 'tr', 'sv', 'nl', 'pl', 'th', 'nb', 'da'];")
s = s.replace("(location.search.match(/[?&]lang=([a-z]+)/)||[])[1]", "(location.search.match(/[?&]lang=([a-z]+)/)||[])[1]")
assert s.count("<article") == 19
os.makedirs(os.path.join(HERE, "out"), exist_ok=True)
open(os.path.join(HERE, "out", "privacypolicy.html"), "w", encoding="utf-8").write(brand.fix(s))
print("ok")
