## Kampanya cümlesi
“500 TL üstü alışveriş **ve** üyelik.” “500 TL üstü alışveriş **veya** üyelik.” Bir sözcük, kasada yüzlerce lira fark eder. Mantık, bu sözcüklere kesin anlam verir.

**Önerme**: doğru (1) ya da yanlış (0) olduğu belli cümle. “Bugün hava güzel mi?” önerme değil. x > 3 de değil, x söylenene kadar.

## Doğruluk tablosu
| p | q | p ∧ q | p ∨ q | p ⇒ q | p ⇔ q |
| 1 | 1 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 1 | **0** | 0 |
| 0 | 1 | 0 | 1 | 1 | 0 |
| 0 | 0 | 0 | 0 | 1 | 1 |

Matematikteki “veya” ikisini birden de kabul eder. “Çay veya kahve?” sorusuna mantıkçı “ikisi de” diyebilir.

## “İse” neden böyle?
Baban: “Yağmur yağarsa seni alırım.” Yağmadı ve yine de aldı. Sözünü bozdu mu? Hayır. Yağmadı ve almadı; yine hayır. **Yalnız yağıp almadığında** sözü yanlış çıkar. Tablodaki tek 0 bu.

p ⇒ q ile q ⇒ p farklı sözlerdir. “Kareyse dikdörtgendir” doğru, “dikdörtgense karedir” yanlış. Ama **karşıt ters** hep eşdeğer: q′ ⇒ p′. “Dikdörtgen değilse kare değildir.”

## Değilini almak
| Cümle | Değili |
| p ∧ q | p′ ∨ q′ |
| p ∨ q | p′ ∧ q′ |
| x < 5 | x ≥ 5 |
| ∀x, P(x) | ∃x, P(x) değil |
| ∃x, P(x) | ∀x, P(x) değil |

“Herkes ödevini yaptı”nın değili “Kimse yapmadı” **değildir**; “En az bir kişi yapmadı”dır. Bir kişi yeter!

::: Değilini yaz
? “Sınavı geçti ve 80’den fazla aldı.”
ve → veya, her parça değillenir
= Sınavı geçmedi veya 80 ya da daha az aldı.
:::

## Her ve bazı
∀x ∈ ℝ, x² ≥ 0: doğru. ∀x ∈ ℝ, x² > x: yanlış, x = {1/2} çürütür. ∃x ∈ ℝ, x² = 2: doğru, √2. ∃x ∈ ℚ, x² = 2: **yanlış**! Aynı koşul, başka küme.

∀ için ispat ya da tek karşıt örnek; ∃ için tek örnek ya da genel çürütme gerekir.

## Programdaki karşılığı
```
EĞER yaş ≥ 18 VE bilet = 1 İSE
    YAZ "Girebilir"
DEĞİLSE
    YAZ "Giremez"
```

Giremeyenler: yaş < 18 **veya** bilet = 0. De Morgan kuralını kapıdaki görevli her akşam kullanıyor.

## Işık düzeneği
Pil, iki anahtar ve küçük bir ampulle bir devre çiz. Anahtarlar **seri** ise ampul ne zaman yanar? **Paralel** ise? Tablolarını doldur, ∧ ve ∨ ile eşle. Merdiven boşluğundaki ışık iki ayrı yerden açılıp kapanıyor; onun tablosu hangi bağlaca benziyor?
