# -*- coding: utf-8 -*-
"""Etik ve Tıbbi Araştırma Teknikleri – Deneme Sınavı 3 (80 soru)"""

B = "Biyoistatistik"
H = "Halk Sağlığı ve Epidemiyoloji"
A = "Bilimsel Araştırma ve Yazım"
E = "Tıp Etiği ve Laboratuvar Etiği"

S_BIYO = "Dawson & Trapp, Basic & Clinical Biostatistics"
S_PAG = "Pagano & Gauvreau, Principles of Biostatistics"
S_GOR = "Celentano & Szklo, Gordis Epidemiology"
S_ROT = "Rothman, Epidemiology: An Introduction"
S_DAY = "Day & Gastel, How to Write and Publish a Scientific Paper"
S_ICMJE = "ICMJE Recommendations"
S_OCEBM = "OCEBM Levels of Evidence"
S_BC = "Beauchamp & Childress, Principles of Biomedical Ethics"
S_HEL = "WMA Helsinki Bildirgesi"
S_LIZ = "WMA Lizbon Hasta Hakları Bildirgesi; Hasta Hakları Yönetmeliği"
S_BEL = "Belmont Raporu; Nürnberg Kodu"
S_TTB = "TTB Hekimlik Meslek Etiği Kuralları; 1982 T.C. Anayasası"
S_3R = "Russell & Burch (1959), 3R İlkeleri; Hayvan Deneyleri Etik Kurulları Yönetmeliği"

Q = [
    # ==================== BİYOİSTATİSTİK (35) ====================
    # Konu 1: Veri Tipleri ve Ölçme Düzeyleri (2)
    dict(
        dept=B, topic="1. Veri Tipleri ve Ölçme Düzeyleri",
        stem="Bir araştırmada hastaların kan pH değeri (7,35–7,45), kanser evresi (Evre I–IV), medeni durumu (Evli/Bekâr) ve açlık kan glukozu (mg/dL) ölçülüyor. Bu değişkenlerin ölçme düzeyleri sırasıyla hangisidir?",
        correct="Aralık – Sıralama – Adlandırma – Oran",
        dis=[
            "Oran – Sıralama – Adlandırma – Aralık",
            "Aralık – Adlandırma – Sıralama – Oran",
            "Oran – Aralık – Adlandırma – Sıralama",
            "Sıralama – Aralık – Adlandırma – Oran",
        ],
        expl="Kan pH değeri logaritmik ölçek olup gerçek sıfır içermez (Aralık); kanser evresi sıralı kategoridir (Sıralama); medeni durum sırasız kategoridir (Adlandırma); kan glukozu gerçek sıfıra sahiptir (Oran).",
        src=S_BIYO,
    ),
    dict(
        dept=B, topic="1. Veri Tipleri ve Ölçme Düzeyleri",
        stem="Sistematik hata (bias) ile rastgele hata (random error) arasındaki farkı doğru yansıtan eşleştirme aşağıdakilerden hangisidir?",
        correct="Bozuk kalibrasyonlu bir baskülün herkesi sürekli +3 kg fazla ölçmesi sistematik hata; aynı kişinin art arda ölçümlerinde küçük dalgalanmalar olması rastgele hatadır.",
        dis=[
            "Sistematik hata örneklem büyüklüğü artırılarak tamamen yok edilebilir.",
            "Rastgele hata ölçümün geçerliliğini (doğruluğunu) her zaman tek yönde saptırır.",
            "Baskülün sürekli +3 kg fazla ölçmesi rastgele hatadır.",
            "Rastgele hata yalnızca kalibrasyonu bozuk cihazlardan kaynaklanır.",
        ],
        expl="Sistematik hata (yanlılık) ölçümleri sürekli belirli bir yöne saptırır, geçerliliği bozar ve örneklem büyütülerek giderilemez. Rastgele hata ise şansa bağlı iki yönlü dalgalanmadır, güvenirliği etkiler ve n artırıldıkça azalır.",
        src=S_GOR,
    ),
    # Konu 2: Sıklık Dağılımları ve Grafikler (4)
    dict(
        dept=B, topic="2. Sıklık Dağılımları ve Grafikler",
        stem="Aşağıdaki veri türü – grafik eşleştirmelerinden hangisi YANLIŞTIR?",
        correct="Kan grubu dağılımı – Histogram",
        dis=[
            "Sürekli değişkenin sıklık dağılımı – Histogram",
            "İki sürekli değişkenin ilişkisi – Serpilme (Scatter) diyagramı",
            "Yıllara göre vaka sayısı değişimi – Çizgi (Line) grafiği",
            "Çarpık dağılan sürekli veride 3 grubun karşılaştırılması – Kutu-bıyık (Box-plot) grafiği",
        ],
        expl="Kan grubu nominal (kategorik) bir değişkendir; sütunları bitişik çizilen histogram yerine çubuk (bar) grafiği veya pasta grafiği ile gösterilmelidir.",
        src=S_BIYO,
    ),
    dict(
        dept=B, topic="2. Sıklık Dağılımları ve Grafikler",
        stem="Küçük bir veri setinde hem dağılımın şeklini hem de her bir ham gözlem değerinin tam rakamlarını kaybetmeden göstermek için kullanılan grafik hangisidir?",
        correct="Gövde-yaprak (Stem-and-leaf) grafiği",
        dis=[
            "Pasta (Pie) grafiği",
            "Çubuk (Bar) grafiği",
            "Frekans poligonu",
            "Yığılmış sütun grafiği",
        ],
        expl="Gövde-yaprak diyagramı sayıları baş basamak (gövde) ve son basamak (yaprak) olarak ayırır; hem histogram gibi dağılım şeklini gösterir hem de orijinal sayısal değerleri korur.",
        src=S_PAG,
    ),
    dict(
        dept=B, topic="2. Sıklık Dağılımları ve Grafikler",
        stem="Bir kutu-bıyık (box-plot) grafiğinde kutunun yüksekliği (üst kenar − alt kenar) hangi yaygınlık ölçüsüne eşittir?",
        correct="Çeyrekler arası genişlik (IQR = Q3 − Q1)",
        dis=[
            "Standart sapma (s)",
            "Değişim aralığı (Maks − Min)",
            "Varyans (s²)",
            "Ortalamanın standart hatası (SH)",
        ],
        expl="Kutu-bıyık grafiğinde kutu Q1'den Q3'e uzanır; dolayısıyla kutunun boyu Q3 − Q1 = IQR'dir ve verilerin ortadaki %50'sini kapsar.",
        src=S_BIYO,
    ),
    dict(
        dept=B, topic="2. Sıklık Dağılımları ve Grafikler",
        stem="Bir ilde erkek ve kadın hastaların 4 farklı kronik hastalık türüne göre frekanslarını yan yana karşılaştırmak için en uygun grafik hangisidir?",
        correct="Küme (Gruplandırılmış) çubuk grafiği",
        dis=[
            "Tek pasta grafiği",
            "Serpilme diyagramı",
            "Histogram",
            "Q-Q grafiği",
        ],
        expl="İki kategorik değişkenin (cinsiyet × hastalık türü) frekanslarını karşılaştırmak için küme (clustered) veya yığılmış (stacked) çubuk grafiği kullanılır.",
        src=S_BIYO,
    ),
    # Konu 3: Merkezi Eğilim ve Konum Ölçüleri (5)
    dict(
        dept=B, topic="3. Merkezi Eğilim ve Konum Ölçüleri",
        stem="5 öğrencinin sınav puanları 60, 70, 75, 80, 90 iken, en yüksek puan yanlışlıkla 90 yerine 900 olarak giriliyor. Bu giriş hatası hangi ölçüyü en fazla bozar, hangisini hiç değiştirmez?",
        correct="Aritmetik ortalamayı aşırı artırır, ortancayı (medyanı) hiç değiştirmez.",
        dis=[
            "Ortancayı aşırı artırır, aritmetik ortalamayı değiştirmez.",
            "Her ikisini de eşit miktarda artırır.",
            "İkisini de değiştirmez.",
            "Standart sapmayı azaltır, ortalamayı düşürür.",
        ],
        expl="Ortanca yalnızca sıralamadaki orta konuma (burada 3. değer = 75) bağlı olduğu için 90'ın 900 olmasıyla hiç değişmez; aritmetik ortalama ise 75'ten 237'ye fırlar.",
        src=S_BIYO,
    ),
    dict(
        dept=B, topic="3. Merkezi Eğilim ve Konum Ölçüleri",
        stem="Tam simetrik ve tek tepeli (normal) bir dağılımda aritmetik ortalama, medyan ve mod arasındaki ilişki nasıldır?",
        correct="Ortalama = Medyan = Mod",
        dis=[
            "Ortalama > Medyan > Mod",
            "Ortalama < Medyan < Mod",
            "Medyan > Ortalama = Mod",
            "Mod > Ortalama > Medyan",
        ],
        expl="Normal dağılım gibi tam simetrik ve tek tepeli (unimodal) dağılımlarda ortalama, medyan ve mod aynı merkez noktada çakışır.",
        src=S_PAG,
    ),
    dict(
        dept=B, topic="3. Merkezi Eğilim ve Konum Ölçüleri",
        stem="Dokuz hastanın acil serviste bekleme süreleri (dakika) sırasıyla 5, 8, 10, 12, 15, 18, 22, 25, 45'tir. Bu veri setinin Q1, Medyan (Q2) ve Q3 değerleri sırasıyla hangisine en yakındır?",
        correct="Q1 = 9, Medyan = 15, Q3 = 23,5",
        dis=[
            "Q1 = 10, Medyan = 18, Q3 = 25",
            "Q1 = 5, Medyan = 15, Q3 = 45",
            "Q1 = 12, Medyan = 15, Q3 = 18",
            "Q1 = 8, Medyan = 17,8, Q3 = 22",
        ],
        expl="n = 9 sıralı veride Medyan 5. değer = 15'tir. Alt yarı (5, 8, 10, 12) medyanı Q1 = (8+10)/2 = 9; üst yarı (18, 22, 25, 45) medyanı Q3 = (22+25)/2 = 23,5'tir.",
        src=S_BIYO,
    ),
    dict(
        dept=B, topic="3. Merkezi Eğilim ve Konum Ölçüleri",
        stem="Bir veri dağılımında iki farklı zirve (örneğin bir enfeksiyonun hem çocuklarda hem de yaşlılarda pik yapması) görülüyorsa bu dağılım nasıl adlandırılır?",
        correct="İki tepeli (Bimodal) dağılım",
        dis=[
            "Standart normal dağılım",
            "Tekdüze (Uniform) dağılım",
            "Sola çarpık dağılım",
            "Binom dağılımı",
        ],
        expl="İki belirgin zirvesi (modu) bulunan dağılımlara bimodal (iki tepeli) dağılım denir; genellikle örneklemde iki farklı alt popülasyonun karışık olduğuna işaret eder.",
        src=S_PAG,
    ),
    dict(
        dept=B, topic="3. Merkezi Eğilim ve Konum Ölçüleri",
        stem="Aşağıdaki veri özelliklerinden hangisi için aritmetik ortalama yerine ortanca (medyan) kullanılması daha doğrudur?<br>I. Hastanede kalış süresi (sağa çarpık)<br>II. Ailelerin aylık geliri (aşırı yüksek aykırı değerler içeren)<br>III. 1–5 arası Likert ağrı skoru (ordinal)<br>IV. Normal dağılan sağlıklı erişkin boy uzunluğu",
        correct="I, II ve III",
        dis=[
            "Yalnız I ve II",
            "I, III ve IV",
            "II, III ve IV",
            "I, II, III ve IV",
        ],
        expl="Çarpık sürekli verilerde (I), aykırı değer içeren verilerde (II) ve ordinal verilerde (III) medyan tercih edilir. Normal dağılan boy uzunluğu (IV) ise aritmetik ortalama ± standart sapma ile özetlenir.",
        src=S_BIYO,
    ),
    # Konu 4: Yaygınlık Ölçüleri (3)
    dict(
        dept=B, topic="4. Yaygınlık Ölçüleri",
        stem="A testinin ortalaması 50, standart sapması 5; B testinin ortalaması 200, standart sapması 10'dur. Değişim katsayılarına (VK = [s/x̄]×100) göre hangi test göreceli olarak daha değişken (daha heterojen) bir dağılıma sahiptir?",
        correct="A testi (VK = %10 > B testi VK = %5)",
        dis=[
            "B testi (VK = %20 > A testi VK = %10)",
            "İki testin göreceli değişkenliği eşittir.",
            "B testi çünkü standart sapması (10) daha büyüktür.",
            "Değişim katsayısı bu verilerle hesaplanamaz.",
        ],
        expl="VK_A = (5/50)×100 = %10; VK_B = (10/200)×100 = %5. B'nin mutlak standart sapması büyük olsa da ortalamaya göre göreceli değişkenliği A'da iki kat daha yüksektir.",
        src=S_PAG,
    ),
    dict(
        dept=B, topic="4. Yaygınlık Ölçüleri",
        stem="Yalnızca en büyük değer ile en küçük değer arasındaki farktan (Maks − Min) hesaplandığı için aykırı değerlerden en fazla etkilenen yaygınlık ölçüsü hangisidir?",
        correct="Değişim aralığı (Ranj / Range)",
        dis=[
            "Çeyrekler arası genişlik (IQR)",
            "Ortalamanın standart hatası",
            "Medyan mutlak sapma",
            "Değişim katsayısı",
        ],
        expl="Ranj = Maks − Min yalnızca iki uç değere dayandığından tek bir aykırı değerden aşırı etkilenir ve aradaki verilerin dağılımı hakkında bilgi vermez.",
        src=S_BIYO,
    ),
    dict(
        dept=B, topic="4. Yaygınlık Ölçüleri",
        stem="Örneklem varyansı (s²) hesaplanırken kareler toplamının n yerine (n − 1)'e bölünmesinin (Bessel düzeltmesi) temel nedeni nedir?",
        correct="Evren varyansının (σ²) yansız (unbiased) bir tahmin edicisini elde etmek",
        dis=[
            "Varyansın negatif çıkmasını önlemek",
            "Standart sapmayı ortalama ile eşitlemek",
            "Hesaplamayı kolaylaştırmak",
            "Aykırı değerleri veri setinden çıkarmak",
        ],
        expl="Örneklem ortalaması (x̄) zaten veriden tahmin edildiği için 1 serbestlik derecesi kaybedilir; (n − 1)'e bölmek s²'nin evren varyansı σ²'yi sistematik olarak olduğundan küçük tahmin etmesini önler.",
        src=S_PAG,
    ),
    # Konu 5: Popülasyon ve Örneklem Çeşitleri (2)
    dict(
        dept=B, topic="5. Popülasyon ve Örneklem Çeşitleri",
        stem="Toplumda ulaşılması zor ve damgalanma riski olan bir grupta (örneğin damar içi madde kullanıcıları) bir katılımcının araştırmacıyı başka katılımcılara yönlendirmesiyle ilerleyen olasılıksız örnekleme yöntemi hangisidir?",
        correct="Kartopu (Snowball / Zincir) örnekleme",
        dis=[
            "Tabakalı rastgele örnekleme",
            "Sistematik örnekleme",
            "Basit rastgele örnekleme",
            "Küme örnekleme",
        ],
        expl="Gizli veya ulaşılması güç popülasyonlarda mevcut katılımcıların tanıdıkları diğer uygun bireyleri önermesiyle örneklem büyütülmesi kartopu (snowball) örneklemedir.",
        src=S_GOR,
    ),
    dict(
        dept=B, topic="5. Popülasyon ve Örneklem Çeşitleri",
        stem="Evrendeki her bireyin örnekleme seçilme olasılığının eşit ve birbirinden bağımsız olduğu temel olasılıklı örnekleme yöntemi hangisidir?",
        correct="Basit rastgele örnekleme",
        dis=[
            "Kolayda (uygunluk) örnekleme",
            "Kota örnekleme",
            "Amaçlı (yargısal) örnekleme",
            "Kartopu örnekleme",
        ],
        expl="Basit rastgele örneklemede (kura veya rastgele sayılar tablosu ile) evrendeki her birimin seçilme olasılığı eşittir (n/N) ve seçimler birbirinden bağımsızdır.",
        src=S_BIYO,
    ),
    # Konu 6: Kuramsal Dağılımlar (Normallik) ve Oran Testleri (1)
    dict(
        dept=B, topic="6. Kuramsal Dağılımlar ve Normallik",
        stem="Ortalaması µ = 100 ve standart sapması σ = 15 olan normal dağılımlı bir zekâ testi puanında, 130 puan alan bir bireyin standart normal z puanı kaçtır?",
        correct="+2,0",
        dis=[
            "+1,0",
            "+1,5",
            "+3,0",
            "−2,0",
        ],
        expl="z = (X − µ) / σ = (130 − 100) / 15 = 30 / 15 = +2,0. Bu birey ortalamanın 2 standart sapma üzerindedir (yaklaşık %97,7. persentilde).",
        src=S_BIYO,
    ),
    # Konu 7: Hipotezler, Hata Tipleri, Alfa, p Değeri, Güven Sınırları (5)
    dict(
        dept=B, topic="7. Hipotezler, Hata Tipleri ve p Değeri",
        stem="Hipotez testinde p değeri kavramının doğru bilimsel tanımı aşağıdakilerden hangisidir?",
        correct="Yokluk hipotezi (H0) doğru olduğu varsayımı altında, gözlenen veriyi veya ondan daha uç bir sonucu yalnızca şansa bağlı olarak elde etme olasılığıdır.",
        dis=[
            "Yokluk hipotezinin (H0) doğru olma olasılığıdır.",
            "Alternatif hipotezin (H1) doğru olma olasılığıdır.",
            "İki grup arasındaki farkın büyüklüğünü (etki boyutunu) gösteren katsayıdır.",
            "Araştırmada yapılan ölçüm hatasının yüzdesidir.",
        ],
        expl="p değeri koşullu bir olasılıktır: P(gözlenen veya daha uç veri | H0 doğru). H0'ın doğru olma olasılığı veya etki büyüklüğü değildir.",
        src=S_BIYO,
    ),
    dict(
        dept=B, topic="7. Hipotezler, Hata Tipleri ve p Değeri",
        stem="Bir araştırmada güven düzeyi %95'ten %99'a yükseltildiğinde (örneklem büyüklüğü ve standart sapma sabitken), hesaplanan güven aralığı nasıl değişir?",
        correct="Daha geniş hâle gelir (z değeri 1,96'dan 2,58'e çıktığı için).",
        dis=[
            "Daha dar hâle gelir.",
            "Değişmez.",
            "Sıfıra eşitlenir.",
            "Ortalamanın yeri değişir.",
        ],
        expl="Daha yüksek güven düzeyi (%99 vs. %95) daha büyük kritik değer (2,58 vs. 1,96) gerektirir; bu da güven aralığını genişletir (kesinlikten ödün vererek güven artışı).",
        src=S_PAG,
    ),
    dict(
        dept=B, topic="7. Hipotezler, Hata Tipleri ve p Değeri",
        stem="Bir hipotez testinde karar tablosuyla ilgili aşağıdaki eşleştirmelerden hangileri doğrudur?<br>I. H0 doğru iken H0'ı reddetmek → Tip I hata (α)<br>II. H0 doğru iken H0'ı reddetmemek → Doğru karar (1 − α)<br>III. H0 yanlış iken H0'ı reddetmemek → Tip II hata (β)<br>IV. H0 yanlış iken H0'ı reddetmek → Testin gücü (1 − β)",
        correct="I, II, III ve IV",
        dis=[
            "Yalnız I ve III",
            "I, II ve III",
            "II, III ve IV",
            "I ve IV",
        ],
        expl="Hipotez testi 2×2 karar tablosundaki dört olasılık da doğru verilmiştir: α (Tip I), 1−α (güven düzeyi), β (Tip II) ve 1−β (güç).",
        src=S_BIYO,
    ),
    dict(
        dept=B, topic="7. Hipotezler, Hata Tipleri ve p Değeri",
        stem="Bir çalışmada H0: µ1 = µ2 ve H1: µ1 ≠ µ2 olarak kurulmuştur. Bu hipotez çifti için aşağıdakilerden hangisi doğrudur?",
        correct="Çift yönlü (iki kuyruklu) bir hipotez testidir ve α = 0,05 için red bölgesi iki kuyruğa α/2 = 0,025 olarak bölünür.",
        dis=[
            "Tek yönlü bir hipotez testidir.",
            "Yalnızca µ1 > µ2 durumunu sınar.",
            "α = 0,05 için kritik z değeri 1,65'tir.",
            "H0 hipotezi iki grup arasında fark olduğunu iddia eder.",
        ],
        expl="H1: µ1 ≠ µ2 yön belirtmediğinden çift yönlü testtir; α iki kuyruğa bölünür (α/2 = 0,025, z = ±1,96). H0 daima eşitlik / fark yokluğunu ifade eder.",
        src=S_PAG,
    ),
    dict(
        dept=B, topic="7. Hipotezler, Hata Tipleri ve p Değeri",
        stem="Bir ilaç çalışmasında iki grubun iyileşme oranı farkı p = 0,08 (α = 0,05) olarak bulunuyor. Aşağıdaki yorumlardan hangisi doğrudur?",
        correct="p > α olduğundan H0 reddedilemez; elde edilen veriler α = 0,05 düzeyinde istatistiksel olarak anlamlı bir fark göstermemektedir.",
        dis=[
            "İki ilacın kesin olarak birebir eşit olduğu kanıtlanmıştır.",
            "p = 0,08 < 0,10 olduğu için α = 0,05 düzeyinde H0 reddedilir.",
            "Tip I hata kesin olarak yapılmıştır.",
            "Veriler analiz edilmeden çalışma sonlandırılmalıdır.",
        ],
        expl="'H0 reddedilemez' ifadesi, farkın varlığına dair yeterli kanıt bulunamadığı anlamına gelir; yokluğun kanıtı değildir (örneklem yetersizliğine bağlı Tip II hata olabilir).",
        src=S_BIYO,
    ),
    # Konu 8: İki Bağımsız Grup Karşılaştırması (2)
    dict(
        dept=B, topic="8. İki Bağımsız Grup Karşılaştırması",
        stem="Sigara içen (n=35) ve içmeyen (n=35) iki bağımsız grubun FEV1 değerleri karşılaştırılacaktır. Parametrik Student-t testini uygulayabilmek için kontrol edilmesi gereken iki temel ön varsayım nedir?",
        correct="Her iki grupta normal dağılım (Shapiro-Wilk) ve varyans homojenliği (Levene testi)",
        dis=[
            "Beklenen gözeneğin ≥ 5 olması ve doğrusallık",
            "Yalnızca örneklem sayılarının eşit olması",
            "Medyanların birbirine eşit olması",
            "Değişkenlerin nominal ölçekte olması",
        ],
        expl="Bağımsız örneklemlerde Student-t testi bağımsız gözlemler, normal dağılım ve varyansların eşitliği (homoskedastisite) varsayımlarına dayanır.",
        src=S_BIYO,
    ),
    dict(
        dept=B, topic="8. İki Bağımsız Grup Karşılaştırması",
        stem="Kırsal ve kentsel bölgede yaşayan iki bağımsız hasta grubunun 5'li Likert memnuniyet puanlarını (ordinal) karşılaştırmak için en uygun test hangisidir?",
        correct="Mann-Whitney U testi",
        dis=[
            "Bağımsız örneklemlerde Student-t testi",
            "Eşleştirilmiş t testi",
            "Wilcoxon işaretli sıralar testi",
            "Tek yönlü ANOVA",
        ],
        expl="İki bağımsız grupta sıralı (ordinal) veya normal dağılmayan verileri karşılaştırmak için non-parametrik Mann-Whitney U testi kullanılır.",
        src=S_PAG,
    ),
    # Konu 9: İki Bağımlı Grup Karşılaştırması (2)
    dict(
        dept=B, topic="9. İki Bağımlı Grup Karşılaştırması",
        stem="Eşleştirilmiş (bağımlı) t testinde normal dağılım varsayımı hangi değerler üzerinde kontrol edilir?",
        correct="İki ölçüm arasındaki farklar (d = X_sonra − X_önce) üzerinde",
        dis=[
            "Yalnızca cinsiyet dağılımı üzerinde",
            "İki grubun örneklem sayıları üzerinde",
            "Yalnızca mod değerleri üzerinde",
            "Normal dağılım varsayımı gerekmez",
        ],
        expl="Eşleştirilmiş t testi, her birey için hesaplanan fark değerlerinin (d_i) ortalamasının sıfırdan farklı olup olmadığını sınar; dolayısıyla normallik fark dizisi üzerinde değerlendirilir.",
        src=S_BIYO,
    ),
    dict(
        dept=B, topic="9. İki Bağımlı Grup Karşılaştırması",
        stem="On iki hastada bir göz damlasının göz içi basıncına etkisi ölçülüyor: her hastanın sağ gözüne yeni damla, sol gözüne standart damla uygulanıyor (farklar normal dağılmıyor). Hangi test seçilmelidir?",
        correct="Wilcoxon işaretli sıralar testi",
        dis=[
            "Mann-Whitney U testi",
            "Student-t testi",
            "Kruskal-Wallis testi",
            "Pearson ki-kare testi",
        ],
        expl="Aynı hastanın iki gözü birbirine bağımlı (eşleştirilmiş) ölçümlerdir; farklar normal dağılmadığı için eşleştirilmiş t testinin non-parametrik karşılığı olan Wilcoxon işaretli sıralar testi kullanılır.",
        src=S_PAG,
    ),
    # Konu 10: Üç ve Daha Fazla Grup Karşılaştırması (4)
    dict(
        dept=B, topic="10. Üç ve Daha Fazla Grup Karşılaştırması",
        stem="Aynı 30 hastanın tedavi öncesi, 1. ay, 3. ay ve 6. ay HbA1c değerleri (normal dağılımlı, küresellik varsayımı sağlanıyor) karşılaştırılmak isteniyor. En uygun parametrik test hangisidir?",
        correct="Tekrarlı ölçümlerde ANOVA (Repeated Measures ANOVA)",
        dis=[
            "Tek yönlü bağımsız ANOVA",
            "Kruskal-Wallis testi",
            "Mann-Whitney U testi",
            "Eşleştirilmiş t testi",
        ],
        expl="Üç veya daha fazla BAĞIMLI (tekrarlı) ölçümde normal dağılım varsa Tekrarlı Ölçümlerde ANOVA kullanılır (non-parametrik karşılığı Friedman testidir).",
        src=S_BIYO,
    ),
    dict(
        dept=B, topic="10. Üç ve Daha Fazla Grup Karşılaştırması",
        stem="Dört bağımsız grupta yapılan tek yönlü ANOVA sonucunda p = 0,41 bulunmuştur. Bu aşamada hangi işlem yapılmalıdır?",
        correct="Gruplar arasında anlamlı fark bulunmadığından H0 reddedilmez ve post-hoc çoklu karşılaştırma yapılmaz.",
        dis=[
            "Tukey HSD testi yapılarak anlamlı ikili aranır.",
            "Bonferroni düzeltmesiyle yeni p değerleri üretilir.",
            "Tamhane T2 testi mutlaka uygulanır.",
            "Aynı veriye 6 kez Student-t testi uygulanır.",
        ],
        expl="Genel ANOVA (veya Kruskal-Wallis) anlamlı çıkmadığında (p > 0,05) gruplar arasında fark olmadığı sonucuna varılır ve post-hoc testlere geçilmez.",
        src=S_BIYO,
    ),
    dict(
        dept=B, topic="10. Üç ve Daha Fazla Grup Karşılaştırması",
        stem="Beş farklı çalışma grubunun (bağımsız) ağrı skorları (ordinal, 1–5) karşılaştırılmak isteniyor. Hangi test kullanılmalıdır?",
        correct="Kruskal-Wallis H testi",
        dis=[
            "Tek yönlü ANOVA",
            "Friedman testi",
            "Wilcoxon testi",
            "Mann-Whitney U testi",
        ],
        expl="3 ve daha fazla bağımsız grupta ordinal veya normal dağılmayan veriler için Kruskal-Wallis H testi uygulanır.",
        src=S_PAG,
    ),
    dict(
        dept=B, topic="10. Üç ve Daha Fazla Grup Karşılaştırması",
        stem="Bonferroni düzeltmesiyle ilgili aşağıdaki ifadelerden hangisi doğrudur?",
        correct="Çoklu karşılaştırma sayısına (m) bölünerek (α_yeni = α / m) aile boyu Tip I hata oranını kontrol altında tutar.",
        dis=[
            "α düzeyini karşılaştırma sayısıyla çarpar.",
            "Yalnızca 2 gruplu t testinde kullanılır.",
            "Varyans homojenliğini test etmek için kullanılır.",
            "Normal dağılımı test etmek için kullanılır.",
        ],
        expl="Bonferroni düzeltmesi, m adet ikili karşılaştırma yapıldığında her test için anlamlılık eşiğini α/m olarak daraltıp (veya p değerini m ile çarpıp) Tip I hata şişmesini önler.",
        src=S_BIYO,
    ),
    # Konu 11: Kategorik Veri Analizleri (2)
    dict(
        dept=B, topic="11. Kategorik Veri Analizleri",
        stem="Sigara içme durumu (İçiyor / İçmiyor) ile kronik bronşit varlığı (Var / Yok) arasındaki ilişki 300 kişilik bir örneklemde (tüm beklenen gözenek değerleri > 20) test edilecektir. En uygun test hangisidir?",
        correct="Pearson ki-kare bağımsızlık testi",
        dis=[
            "Student-t testi",
            "Tek yönlü ANOVA",
            "Pearson korelasyon testi",
            "Wilcoxon işaretli sıralar testi",
        ],
        expl="İki bağımsız kategorik değişken arasındaki ilişkiyi sınamak için (beklenen değerler yeterliyse, ≥ 5) Pearson ki-kare testi kullanılır.",
        src=S_BIYO,
    ),
    dict(
        dept=B, topic="11. Kategorik Veri Analizleri",
        stem="Bir tarama testi 400 kişide uygulanıyor: Hasta olan 100 kişiden 95'inde test pozitif (GP=95, YN=5); sağlıklı 300 kişiden 240'ında test negatif (GN=240, YP=60) çıkıyor. Bu testin özgüllüğü (spesifite) ve negatif öngörü değeri (NPV) nedir?",
        correct="Özgüllük = %80 (240/300), NPV = %98,0 (240/245)",
        dis=[
            "Özgüllük = %95 (95/100), NPV = %80 (240/300)",
            "Özgüllük = %80 (240/300), NPV = %61,3 (95/155)",
            "Özgüllük = %98 (240/245), NPV = %95 (95/100)",
            "Özgüllük = %61,3 (95/155), NPV = %80 (240/300)",
        ],
        expl="Özgüllük = GN / (GN + YP) = 240 / (240 + 60) = 240 / 300 = %80. Negatif Öngörü Değeri NPV = GN / (GN + YN) = 240 / (240 + 5) = 240 / 245 ≈ %98,0. (Yüksek duyarlılıklı testler taramada dışlama / SnNout için idealdir.)",
        src=S_GOR,
    ),
    # Konu 12: Korelasyon (1)
    dict(
        dept=B, topic="12. Korelasyon",
        stem="Aşağıdaki korelasyon katsayılarından hangisi iki değişken arasındaki EN ZAYIF doğrusal ilişkiyi gösterir?",
        correct="r = −0,08",
        dis=[
            "r = −0,92",
            "r = +0,65",
            "r = −0,45",
            "r = +0,30",
        ],
        expl="Korelasyonun gücü işaretine değil mutlak değerine (|r|) göre belirlenir; 0'a en yakın olan |−0,08| = 0,08 en zayıf ilişkiyi, |−0,92| = 0,92 ise en güçlü ilişkiyi gösterir.",
        src=S_BIYO,
    ),
    # Konu 13: Regresyon (2)
    dict(
        dept=B, topic="13. Regresyon",
        stem="Bir basit doğrusal regresyon analizinde Pearson korelasyon katsayısı r = 0,70 olarak bulunmuştur. Bu modelin belirleme katsayısı (R²) kaçtır ve ne anlama gelir?",
        correct="R² = 0,49; bağımlı değişkendeki (Y) toplam değişkenliğin %49'u bağımsız değişken (X) ile açıklanmaktadır.",
        dis=[
            "R² = 0,70; Y'deki değişkenliğin %70'i X ile açıklanır.",
            "R² = 1,40; model %140 doğrulukla tahmin yapar.",
            "R² = 0,35; X'teki değişimin %35'i Y'yi belirler.",
            "R² = −0,49; negatif eğim vardır.",
        ],
        expl="Basit doğrusal regresyonda belirleme katsayısı R² = r² = (0,70)² = 0,49 (%49) olup Y'deki varyansın model tarafından açıklanan oranını verir.",
        src=S_BIYO,
    ),
    dict(
        dept=B, topic="13. Regresyon",
        stem="Birden fazla bağımsız değişkenin (örneğin yaş, BKİ, günlük tuz alımı) sürekli bir bağımlı değişken (sistolik kan basıncı) üzerindeki ortak ve bağımsız etkilerini incelemek için hangi yöntem kullanılır?",
        correct="Çoklu doğrusal regresyon",
        dis=[
            "Basit doğrusal regresyon",
            "Mann-Whitney U testi",
            "Pearson ki-kare testi",
            "Wilcoxon işaretli sıralar testi",
        ],
        expl="Sürekli bir bağımlı değişken üzerinde birden fazla bağımsız değişkenin (karıştırıcıları kontrol ederek) eşzamanlı etkisini modellemek için çoklu doğrusal regresyon kullanılır.",
        src=S_PAG,
    ),

    # ==================== HALK SAĞLIĞI VE EPİDEMİYOLOJİ (13) ====================
    # Konu 14: Epidemiyolojinin Tanımı ve Kullanım Alanları (2)
    dict(
        dept=H, topic="14. Epidemiyolojinin Tanımı ve Kullanım Alanları",
        stem="Klasik enfeksiyon epidemiyolojisinde hastalığın ortaya çıkışını açıklayan 'epidemiyolojik üçgen' hangi üç bileşenden oluşur?",
        correct="Etken (Ajan) – Konak (Birey) – Çevre",
        dis=[
            "Duyarlılık – Özgüllük – Prevalans",
            "Giriş – Yöntem – Tartışma",
            "Özerklik – Adalet – Yarar sağlama",
            "Ortalama – Medyan – Mod",
        ],
        expl="Epidemiyolojik üçgen; hastalık etkeni (biyolojik, kimyasal, fiziksel), konak (yaş, bağışıklık, genetik) ve çevre (fiziksel, biyolojik, sosyal) arasındaki dinamik etkileşimi açıklar.",
        src=S_GOR,
    ),
    dict(
        dept=H, topic="14. Epidemiyolojinin Tanımı ve Kullanım Alanları",
        stem="Koruyucu hekimlikte henüz hastalık ortaya çıkmadan sağlıklı bireyleri aşılamak veya sigara içmesini önlemek hangi koruma düzeyidir?",
        correct="Birincil (Primer) koruma",
        dis=[
            "İkincil (Sekonder) koruma",
            "Üçüncül (Tersiyer) koruma",
            "Dördüncül (Kuaterner) koruma",
            "Palyatif bakım",
        ],
        expl="Birincil koruma (aşılama, sağlık eğitimi) hastalığın oluşumunu (insidansı) önler; ikincil koruma (tarama — mamografi, Pap smear) erken tanı/tedavi sağlar; üçüncül koruma rehabilitasyon ve sakatlıkları azaltmayı hedefler.",
        src=S_GOR,
    ),
    # Konu 15: Sağlık Düzeyi Ölçütleri (2)
    dict(
        dept=H, topic="15. Sağlık Düzeyi Ölçütleri",
        stem="Yaş dağılımları çok farklı olan iki ülkenin (örneğin genç nüfuslu bir ülke ile yaşlı nüfuslu bir ülkenin) toplam ölüm hızlarını adil biçimde karşılaştırmak için hangi ölçüt kullanılmalıdır?",
        correct="Yaşa göre standardize (düzeltilmiş) ölüm hızı",
        dis=[
            "Kaba ölüm hızı",
            "Doğurganlık hızı",
            "Nokta prevalansı",
            "Fatalite hızı",
        ],
        expl="Kaba ölüm hızı nüfusun yaş yapısından çok etkilenir (yaşlı nüfusta yüksek çıkar). İki toplumu karşılaştırmak için doğrudan veya dolaylı yaş standardizasyonu yapılır.",
        src=S_GOR,
    ),
    dict(
        dept=H, topic="15. Sağlık Düzeyi Ölçütleri",
        stem="Aşağıdakilerden hangisi bir 'hız (rate)' ölçütü için zaman boyutunu ve risk altındaki kişi-zaman paydasını içeren en hassas insidans ölçütüdür?",
        correct="İnsidans yoğunluğu (Kişi-yıl başına yeni vaka sayısı)",
        dis=[
            "Nokta prevalansı",
            "Orantılı ölüm oranı",
            "Cinsiyet oranı",
            "Kaba doğum sayısı",
        ],
        expl="İnsidans yoğunluğu (incidence density / rate) = Yeni vaka sayısı / Toplam risk altındaki kişi-zaman (örneğin 1.000 kişi-yıl). İzlem süreleri farklı bireylerin bulunduğu dinamik kohortlarda en doğru insidans ölçütüdür.",
        src=S_ROT,
    ),
    # Konu 16: Veri Kaynakları (1)
    dict(
        dept=H, topic="16. Veri Kaynakları",
        stem="Bulaşıcı hastalıkların (örneğin kızamık, kolera, kuduz) sağlık kurumları tarafından sağlık otoritelerine zorunlu olarak raporlanmasına dayanan sürekli izlem sistemine ne ad verilir?",
        correct="Sürveyans (Pasif / Aktif sürveyans)",
        dis=[
            "Meta-analiz",
            "Randomizasyon",
            "Çift körleme",
            "Vaka-kontrol eşleştirmesi",
        ],
        expl="Sürveyans; halk sağlığı eylemlerini planlamak ve salgınları erken saptamak amacıyla sağlık verilerinin sistematik ve sürekli toplanması, analizi ve geri bildirimidir.",
        src=S_GOR,
    ),
    # Konu 17: Tanımlayıcı Araştırmalar (1)
    dict(
        dept=H, topic="17. Tanımlayıcı Araştırmalar",
        stem="Tanımlayıcı epidemiyolojik araştırmalarla ilgili aşağıdaki ifadelerden hangisi doğrudur?",
        correct="Kontrol grubu içermezler; hastalıkların kişi, yer ve zaman dağılımını ortaya koyarak analitik çalışmalar için hipotez üretirler.",
        dis=[
            "Hipotez test etmede en yüksek kanıt düzeyini sağlarlar.",
            "Rölatif risk ve NNT değerlerini doğrudan hesaplarlar.",
            "Mutlaka randomizasyon ve körleme içerirler.",
            "Etken ile hastalık arasında kesin nedensellik kanıtlarlar.",
        ],
        expl="Tanımlayıcı çalışmalar (olgu sunumu, olgu serisi, ekolojik çalışma, tanımlayıcı kesitsel) 'Kim, nerede, ne zaman?' sorularını yanıtlar ve analitik/deneysel çalışmalar için hipotez oluşturur.",
        src=S_GOR,
    ),
    # Konu 18: Kesitsel Araştırmalar (1)
    dict(
        dept=H, topic="18. Kesitsel Araştırmalar",
        stem="Kesitsel araştırmalarda 'uzun süreli (kronik) vakaların kısa sürede ölen veya hızla iyileşen vakalara göre örneklemde daha fazla yakalanması' eğilimine ne ad verilir?",
        correct="Prevalans–insidans (Neyman / Sağkalım) yanlılığı",
        dis=[
            "Hatırlama yanlılığı",
            "Yayın yanlılığı",
            "Hawthorne etkisi",
            "Plasebo etkisi",
        ],
        expl="Kesitsel taramalar belirli bir andaki mevcut vakaları yakaladığından, hızla ölümcül seyreden veya çok kısa süren vakalar örneklemde az temsil edilir (Neyman / prevalans–insidans yanlılığı).",
        src=S_GOR,
    ),
    # Konu 19: Vaka-Kontrol Araştırmaları (2)
    dict(
        dept=H, topic="19. Vaka-Kontrol Araştırmaları",
        stem="Vaka-kontrol araştırmalarında neden Rölatif Risk (RR) yerine Odds Ratio (OR) hesaplanır?",
        correct="Vaka ve kontrol sayıları araştırmacı tarafından belirlendiği için gerçek toplum insidansı doğrudan hesaplanamaz; hastalık nadir olduğunda OR, RR'ye iyi bir yaklaşım sağlar.",
        dis=[
            "OR hesaplaması için 2×2 tabloya gerek yoktur.",
            "RR yalnızca retrospektif çalışmalarda kullanılır.",
            "OR her zaman RR'den küçük çıkar.",
            "Vaka-kontrol çalışmalarında maruziyet ölçülmez.",
        ],
        expl="Vaka-kontrol tasarımlarında paydadaki gerçek risk altındaki nüfus ve insidans bilinmez; bu yüzden RR doğrudan hesaplanamaz, OR = (ad)/(bc) kullanılır (nadir hastalık varsayımı altında OR ≈ RR).",
        src=S_GOR,
    ),
    dict(
        dept=H, topic="19. Vaka-Kontrol Araştırmaları",
        stem="Bir vaka-kontrol çalışmasında vakalarla kontrollerin yaş ve cinsiyet açısından benzer olmasını sağlamak için her vaka karşısına aynı yaş ve cinsiyette bir kontrol seçilmesine ne ad verilir?",
        correct="Eşleştirme (Matching)",
        dis=[
            "Körleme (Blinding)",
            "Randomizasyon",
            "Standardizasyon",
            "Tabakalı örnekleme",
        ],
        expl="Eşleştirme (matching), yaş veya cinsiyet gibi bilinen güçlü karıştırıcıların (confounders) vaka ve kontrol grupları arasında dengelenmesini sağlayan tasarım aşaması kontrol yöntemidir.",
        src=S_GOR,
    ),
    # Konu 20: Kohort Araştırmaları (2)
    dict(
        dept=H, topic="20. Kohort Araştırmaları",
        stem="Bir kohort çalışmasında maruz kalan grupta insidans 1000'de 30, maruz kalmayan grupta insidans 1000'de 10 bulunmuştur. Maruz kalanlarda gelişen vakaların yüzde kaçı bu maruziyete atfedilebilir (Atfedilen Risk Yüzdesi = [(Ie − Io) / Ie] × 100)?",
        correct="%66,7",
        dis=[
            "%33,3",
            "%20,0",
            "%30,0",
            "%50,0",
        ],
        expl="AR% = [(Ie − Io) / Ie] × 100 = [(30 − 10) / 30] × 100 = (20 / 30) × 100 = %66,7. Yani maruz kalanlardaki hastalığın yaklaşık üçte ikisi maruziyet ortadan kaldırıldığında önlenebilir.",
        src=S_GOR,
    ),
    dict(
        dept=H, topic="20. Kohort Araştırmaları",
        stem="Mesleksel bir kohort çalışmasında fabrika işçilerinin genel toplumla karşılaştırıldığında ölüm hızlarının beklenenden düşük çıkmasının (çünkü ağır hasta bireylerin zaten işe alınamaması veya çalışamaması) nedeni hangi yanlılıktır?",
        correct="Sağlıklı işçi etkisi (Healthy worker effect)",
        dis=[
            "Hatırlama yanlılığı",
            "Ekolojik yanılgı",
            "Berkson yanlılığı",
            "Lead-time yanlılığı",
        ],
        expl="Çalışan popülasyonlar genel nüfusa göre (ağır kronik hasta/engelli bireyleri daha az içerdiği için) başlangıçta daha sağlıklıdır; bu seçim yanlılığına sağlıklı işçi etkisi denir.",
        src=S_ROT,
    ),
    # Konu 21: Müdahale Araştırmaları (1)
    dict(
        dept=H, topic="21. Müdahale Araştırmaları",
        stem="Randomize kontrollü bir çalışmada katılımcıların bazıları tedaviyi yarım bıraksa veya diğer kola geçse bile, analizde herkesin başlangıçta rastgele atandığı grupta tutulmasına ne ad verilir?",
        correct="Tedavi amaçlı analiz (Intention-to-Treat / ITT analizi)",
        dis=[
            "Protokole göre (Per-protocol) analiz",
            "Ara (Interim) analiz",
            "Alt grup (Subgroup) analizi",
            "Duyarlılık analizi",
        ],
        expl="Intention-to-Treat (ITT) analizi randomizasyonun sağladığı grup dengesini korur, yanlılığı önler ve gerçek klinik uygulamadaki tedavi etkinliğini yansıtır.",
        src=S_GOR,
    ),
    # Konu 22: Epidemiyolojide Neden Kavramı (1)
    dict(
        dept=H, topic="22. Epidemiyolojide Neden Kavramı",
        stem="Günlük sigara tüketimi arttıkça (10, 20, 40 adet/gün) akciğer kanseri riskinin basamaklı biçimde yükselmesi, Bradford Hill'in hangi nedensellik kriterine örnektir?",
        correct="Biyolojik gradiyent (Doz–yanıt ilişkisi)",
        dis=[
            "Özgüllük",
            "Analoji",
            "Deneysel kanıt",
            "Tutarlılık",
        ],
        expl="Maruziyet dozu veya süresi arttıkça hastalık riskinin düzenli olarak artması (veya koruyucu etkende azalması) Bradford Hill'in biyolojik gradiyent (doz–yanıt) kriterini destekler.",
        src=S_ROT,
    ),

    # ==================== BİLİMSEL ARAŞTIRMA VE YAZIM (14) ====================
    # Konu 23: Bilim Nedir / Bilimsel Araştırma Aşamaları (3)
    dict(
        dept=A, topic="23. Bilim ve Bilimsel Araştırma Aşamaları",
        stem="Bir araştırmacının istatistiksel olarak anlamlı (p < 0,05) sonuç elde edebilmek için veri setindeki bazı gerçek gözlemleri kasıtlı olarak değiştirmesi veya silmesi hangi bilimsel yanıltma türüdür?",
        correct="Çarpıtma (Falsification)",
        dis=[
            "Uydurma (Fabrication)",
            "İntihal (Plagiarism)",
            "Çoklu yayın (Duplikasyon)",
            "Hayalet yazarlık",
        ],
        expl="Mevcut araştırma materyallerini, cihazlarını, süreçlerini veya verilerini kasıtlı olarak değiştirmek ya da bazı sonuçları gizleyip/silip araştırma kaydını doğru yansıtmamak çarpıtma (falsification) olarak tanımlanır.",
        src=S_ICMJE,
    ),
    dict(
        dept=A, topic="23. Bilim ve Bilimsel Araştırma Aşamaları",
        stem="Araştırmada nedensel olarak etkisi incelenen faktör (örneğin verilen ilaç dozu) ile bu faktöre göre değişen sonuç ölçümü (örneğin kan basıncı) sırasıyla hangi değişken türleridir?",
        correct="Bağımsız değişken – Bağımlı değişken",
        dis=[
            "Bağımlı değişken – Bağımsız değişken",
            "Karıştırıcı değişken – Nominal değişken",
            "Süreksiz değişken – Parametre",
            "Kontrol değişkeni – Aracı değişken",
        ],
        expl="Bağımsız değişken (X) araştırmacının manipüle ettiği veya maruziyet olarak incelediği etken; bağımlı değişken (Y) ise bundan etkilenmesi beklenen sonuç ölçütüdür.",
        src=S_BIYO,
    ),
    dict(
        dept=A, topic="23. Bilim ve Bilimsel Araştırma Aşamaları",
        stem="Tümdengelim (dedüksiyon) ile tümevarım (endüksiyon) akıl yürütme yöntemleri arasındaki fark hangisidir?",
        correct="Tümdengelim genel kuramdan tekil öngörü/hipoteze, tümevarım ise tekil gözlemlerden genel ilke/kurama ulaşır.",
        dis=[
            "Tümevarım yalnızca matematikte, tümdengelim yalnızca tarihte kullanılır.",
            "Tümdengelim tekil gözlemlerden genel yasa üretir.",
            "Bilimsel yöntemde bu ikisinden yalnızca biri kullanılabilir.",
            "İkisi tamamen aynı anlama gelir.",
        ],
        expl="Bilimsel süreçte her iki akıl yürütme birlikte kullanılır: gözlemlerden genel hipotez/kuram çıkarma (tümevarım) ve kuramdan sınanabilir tekil öngörüler türetme (tümdengelim).",
        src=S_DAY,
    ),
    # Konu 24: Anket Hazırlama (2)
    dict(
        dept=A, topic="24. Anket Hazırlama",
        stem="Açık uçlu ve kapalı uçlu anket sorularının karşılaştırılmasıyla ilgili aşağıdakilerden hangisi doğrudur?",
        correct="Kapalı uçlu sorular kodlama ve istatistiksel analiz kolaylığı sağlarken, açık uçlu sorular katılımcının kendi ifadeleriyle derinlemesine bilgi vermesine olanak tanır.",
        dis=[
            "Açık uçlu soruların istatistiksel analizi kapalı uçlu sorulardan çok daha hızlıdır.",
            "Kapalı uçlu sorularda yanıt seçeneklerinin birbirini dışlaması gerekmez.",
            "Anketlerde yaş ve cinsiyet mutlaka açık uçlu uzun paragraf olarak sorulmalıdır.",
            "Kapalı uçlu sorularda 'Diğer' seçeneği asla kullanılmaz.",
        ],
        expl="Kapalı uçlu sorular hızlı doldurulur ve kolay nicel analiz edilir; açık uçlu sorular ise nitel/derinlemesine görüş toplamak için değerlidir ancak analizi daha zahmetlidir.",
        src=S_GOR,
    ),
    dict(
        dept=A, topic="24. Anket Hazırlama",
        stem="Bir ölçeğin maddelerinin kendi içinde ne kadar tutarlı olduğunu (iç tutarlılık güvenirliğini) değerlendirmek için en yaygın kullanılan katsayı hangisidir?",
        correct="Cronbach alfa (α) katsayısı",
        dis=[
            "Pearson ki-kare katsayısı",
            "Odds Ratio",
            "Student-t katsayısı",
            "Determinasyon katsayısı",
        ],
        expl="Likert tipi çok maddeli ölçeklerin iç tutarlılık güvenirliği Cronbach alfa katsayısı ile ölçülür (genellikle ≥ 0,70 kabul edilebilir güvenirlik göstergesidir).",
        src=S_BIYO,
    ),
    # Konu 25: Kanıta Ulaşmada Bilgi Kaynakları (2)
    dict(
        dept=A, topic="25. Kanıta Ulaşmada Bilgi Kaynakları",
        stem="Kanıta dayalı tıp uygulamalarında, sistematik derlemeleri ve yüksek kaliteli klinik kanıt özetlerini sunan en tanınmış uluslararası iş birliği ağı ve veri tabanı hangisidir?",
        correct="Cochrane Library (Cochrane Collaboration)",
        dis=[
            "Wikipedia",
            "Instagram Sağlık",
            "Google Maps",
            "Günlük haber portalları",
        ],
        expl="Cochrane Library, sağlık girişimlerinin etkinliğine ilişkin titiz metodolojiyle hazırlanmış sistematik derlemelerin (Cochrane Reviews) başlıca güvenilir kaynağıdır.",
        src=S_OCEBM,
    ),
    dict(
        dept=A, topic="25. Kanıta Ulaşmada Bilgi Kaynakları",
        stem="Bir bilimsel derginin son 2 yılda yayımladığı makalelerin o yıl içinde aldığı ortalama atıf sayısını gösteren ölçüt hangisidir?",
        correct="Etki faktörü (Impact Factor / IF)",
        dis=[
            "h-indeksi",
            "DOI numarası",
            "ISBN numarası",
            "p değeri",
        ],
        expl="Impact Factor (Journal Citation Reports / Clarivate), bir derginin önceki 2 yılda yayımlanan makalelerinin ilgili yılda aldığı toplam atıfın bu makale sayısına bölünmesiyle hesaplanır. h-indeksi ise genellikle bireysel yazarların üretkenlik ve atıf etkisini ölçer.",
        src=S_DAY,
    ),
    # Konu 26: Makalede Giriş Bölümü (1)
    dict(
        dept=A, topic="26. Makalede Giriş Bölümü",
        stem="Bilimsel makalenin IMRAD yapısında yer alan dört ana bölüm sırasıyla hangileridir?",
        correct="Introduction (Giriş) – Methods (Yöntem) – Results (Bulgular) – Discussion (Tartışma)",
        dis=[
            "Index – Materials – References – Appendix",
            "Idea – Model – Review – Decision",
            "Introduction – Meta-analysis – Regression – Data",
            "Information – Management – Reporting – Design",
        ],
        expl="IMRAD (Introduction, Methods, Results, And Discussion) özgün bilimsel araştırma makalelerinin uluslararası standart organizasyon yapısıdır.",
        src=S_DAY,
    ),
    # Konu 27: Gereç ve Yöntem Yazımı (1)
    dict(
        dept=A, topic="27. Gereç ve Yöntem Yazımı",
        stem="Gözlemsel epidemiyolojik çalışmaların (kohort, vaka-kontrol, kesitsel) raporlanmasında kullanılan uluslararası kontrol listesi hangisidir?",
        correct="STROBE",
        dis=[
            "CONSORT",
            "PRISMA",
            "ARRIVE",
            "CARE",
        ],
        expl="STROBE (Strengthening the Reporting of Observational Studies in Epidemiology) gözlemsel çalışmaların şeffaf ve eksiksiz raporlanması için geliştirilmiş rehberdir.",
        src=S_ICMJE,
    ),
    # Konu 28: Bulguların Yazımı (1)
    dict(
        dept=A, topic="28. Bulguların Yazımı",
        stem="Bilimsel bir makalede 'Bulgular' bölümünde istatistiksel sonuçlar raporlanırken aşağıdaki yaklaşımlardan hangisi en doğrudur?",
        correct="Yalnızca 'p < 0,05' demek yerine kesin p değeri (örneğin p = 0,014), etki büyüklüğü ve %95 güven aralığı birlikte sunulmalıdır.",
        dis=[
            "Yalnızca 'anlamlı çıktı' yazılması yeterlidir, sayısal değer gerekmez.",
            "p = 0,000 şeklinde yazılmalıdır.",
            "Örneklem büyüklüğü ve kayıp veriler gizlenmelidir.",
            "İstatistiksel testlerin adları Bulgular'da değil Kaynaklar'da yazılır.",
        ],
        expl="ICMJE ve biyoistatistik raporlama ilkeleri; kesin p değerinin (p < 0,001 ise bu şekilde, asla p = 0,000 değil), etki büyüklüğünün ve %95 güven aralığının birlikte raporlanmasını önerir.",
        src=S_ICMJE,
    ),
    # Konu 29: Tartışma ve Kaynakların Yazımı (2)
    dict(
        dept=A, topic="29. Tartışma ve Kaynakların Yazımı",
        stem="Tek bir araştırmadan elde edilen bütüncül verileri yapay olarak parçalara bölüp birden fazla küçük makale olarak yayımlamaya çalışmak hangi yayın etiği ihlalidir?",
        correct="Dilimleme (Salami slicing / Salamizasyon)",
        dis=[
            "İntihal (Plagiarism)",
            "Uydurma (Fabrication)",
            "Hayalet yazarlık",
            "Açık erişim yayıncılık",
        ],
        expl="Tek bir bütün çalışma olarak yayımlanması gereken verileri yayın sayısını yapay olarak artırmak amacıyla bölüp birkaç makaleye dönüştürmek dilimleme (salami slicing) olarak adlandırılır.",
        src=S_ICMJE,
    ),
    dict(
        dept=A, topic="29. Tartışma ve Kaynakların Yazımı",
        stem="Bir makalede kaynak gösterimi yapılırken uyulması gereken temel etik ve bilimsel ilke hangisidir?",
        correct="Atıf yapılan makalenin tam metni doğrudan okunmuş olmalı; başka bir makalenin kaynakçasından okumadan aktarma yapılmamalıdır.",
        dis=[
            "Mümkünse yalnızca 50 yıl önceki kitaplara atıf yapılmalıdır.",
            "Sadece yazarın kendi eski makaleleri kaynak gösterilmelidir.",
            "Kaynak listesindeki makalelerin yarısı metin içinde hiç anılmamalıdır.",
            "Yalnızca çalışma sonuçlarını destekleyen makaleler kaynak gösterilip çelişenler yok sayılmalıdır.",
        ],
        expl="İkincil (okunmamış) atıf ciddi doğruluk hatalarına yol açar; yazarlar atıf yaptıkları birincil kaynakları doğrudan incelemeli ve çelişen literatürü de nesnel biçimde tartışmalıdır.",
        src=S_DAY,
    ),
    # Konu 30: Yazar Seçimi, Başlık ve Özet (2)
    dict(
        dept=A, topic="30. Yazar Seçimi, Başlık ve Özet",
        stem="Bilimsel bir makalede dergi editörüyle yazışmaları yürüten, hakem revizyonlarını koordine eden ve yayın sonrası iletişimden sorumlu olan yazar kimdir?",
        correct="Sorumlu yazar (Corresponding author)",
        dis=[
            "Armağan yazar (Gift author)",
            "Hayalet yazar (Ghost author)",
            "Dergi hakemi",
            "İstatistik danışmanı",
        ],
        expl="Sorumlu yazar (corresponding author), makalenin gönderim, hakemlik, düzeltme ve yayın sonrası tüm idari/bilimsel yazışmalarını yürütmekle görevli yazardır.",
        src=S_ICMJE,
    ),
    dict(
        dept=A, topic="30. Yazar Seçimi, Başlık ve Özet",
        stem="Bilimsel dergilerde gönderilen bir makalenin yayımlanmadan önce konuyla ilgili bağımsız uzmanlar tarafından bilimsel nitelik ve yöntem açısından değerlendirilmesi sürecine ne ad verilir?",
        correct="Hakem değerlendirmesi (Peer review)",
        dis=[
            "Körleme (Blinding) analizi",
            "Meta-analiz",
            "Dilimleme",
            "İndeksleme",
        ],
        expl="Hakem değerlendirmesi (peer review — tek kör, çift kör veya açık), bilimsel yayınların özgünlük, metodolojik sağlamlık ve etik uygunluk açısından kalite kontrolünü sağlayan temel mekanizmadır.",
        src=S_DAY,
    ),

    # ==================== TIP ETİĞİ VE LABORATUVAR ETİĞİ (18) ====================
    # Konu 31: Tıp Etiğinin Temel İlkeleri (4)
    dict(
        dept=E, topic="31. Tıp Etiğinin Temel İlkeleri",
        stem="Çifte etki doktrini (Doctrine of Double Effect) klinik tıpta hangi duruma klasik örnek oluşturur?",
        correct="Terminal dönem kanser hastasında şiddetli ağrıyı dindirmek amacıyla verilen opioid dozunun, amaçlanmayan ancak öngörülebilen bir yan etki olarak solunumu baskılayabilmesi",
        dis=[
            "Hastanın rızası olmadan iki farklı ameliyatın yapılması",
            "Bir ilacın aynı anda iki farklı firmaya ruhsatlanması",
            "Hekimin hem kamu hem özel hastanede çalışması",
            "İki farklı istatistiksel testin aynı veriye uygulanması",
        ],
        expl="Çifte etki ilkesi, iyi bir amaçla (ağrıyı dindirmek) yapılan ahlaken meşru bir eylemin, kasıtlı olarak amaçlanmayan ancak öngörülebilen kötü bir yan etkiyi (yaşamın kısalması riski) doğurabilmesinin etik değerlendirmesinde kullanılır.",
        src=S_BC,
    ),
    dict(
        dept=E, topic="31. Tıp Etiğinin Temel İlkeleri",
        stem="Hekimin mesleki kararlarını etkileyebilecek maddi veya kişisel bir menfaatinin (örneğin bir ilaç firmasından ücret/hediye alması) hastanın yararıyla çatışma potansiyeli taşıması hangi kavramla adlandırılır?",
        correct="Çıkar çatışması (Conflict of interest)",
        dis=[
            "Aydınlatılmış onam",
            "Tıbbi malpraktis",
            "Paternalizm",
            "Sır saklama",
        ],
        expl="Çıkar çatışması, birincil mesleki çıkarın (hasta yararı, bilimsel nesnellik) ikincil bir çıkar (maddi kazanç, akademik çıkar) tarafından uygunsuz biçimde etkilenme riskidir; şeffafça beyan edilmeli ve yönetilmelidir.",
        src=S_ICMJE,
    ),
    dict(
        dept=E, topic="31. Tıp Etiğinin Temel İlkeleri",
        stem="Hekimin tıbbi uygulamalarda hastanın ırkı, dini, cinsiyeti, sosyoekonomik durumu veya siyasi görüşü nedeniyle ayrımcılık yapmaması hangi temel etik ilkenin gereğidir?",
        correct="Adalet (Justice)",
        dis=[
            "Paternalizm",
            "Çifte etki",
            "Yararcılık",
            "İyileştirme (Refinement)",
        ],
        expl="Adalet ilkesi (ve Cenevre Bildirgesi / TTB kuralları) tüm hastalara eşit, hakkaniyetli ve ayrımcılıktan uzak sağlık hizmeti sunulmasını zorunlu kılar.",
        src=S_BC,
    ),
    dict(
        dept=E, topic="31. Tıp Etiğinin Temel İlkeleri",
        stem="Komplikasyon ile tıbbi malpraktis (hatalı tıbbi uygulama) arasındaki temel ayrım aşağıdakilerden hangisidir?",
        correct="Komplikasyon tıp biliminin standartlarına uygun özenli müdahaleye rağmen öngörülebilen/istenmeyen sonuçtur; malpraktis ise bilgisizlik, deneyimsizlik veya ihmal sonucu standart dışı uygulamayla hastaya zarar verilmesidir.",
        dis=[
            "Her istenmeyen tıbbi sonuç mutlaka malpraktistir.",
            "Komplikasyon yalnızca cerrahi branşlarda, malpraktis yalnızca dahili branşlarda görülür.",
            "Onam formu imzalanmışsa hekim malpraktisten sorumlu tutulamaz.",
            "Komplikasyon kasıtlı zarar verme, malpraktis ise kaçınılmaz sonuçtur.",
        ],
        expl="TTB Hekimlik Meslek Etiği Kuralları Madde 13'e göre malpraktis, bilgisizlik, deneyimsizlik ya da ilgisizlik nedeniyle hastanın zarar görmesidir; aydınlatılmış onam komplikasyon riskini kapsar ama malpraktisi (kusuru) meşrulaştırmaz.",
        src=S_TTB,
    ),
    # Konu 32: Hasta Hak ve Sorumlulukları (5)
    dict(
        dept=E, topic="32. Hasta Hak ve Sorumlulukları",
        stem="Hasta Hakları Yönetmeliği'ne göre bir hastanın 'bilgi verilmesini istememe (bilmeme)' hakkı ile ilgili aşağıdakilerden hangisi doğrudur?",
        correct="Hasta, kendi sağlığıyla ilgili bilginin kendisine veya yakınlarına verilmemesini talep edebilir; bu talebe (başkalarına ciddi zarar verme istisnası dışında) saygı duyulur.",
        dis=[
            "Hastanın böyle bir hakkı yoktur; hekim her ayrıntıyı zorla anlatmalıdır.",
            "Bilmeme hakkı yalnızca 18 yaş altı hastalar için geçerlidir.",
            "Hasta bilgi istemezse tedavisinden de mahrum bırakılır.",
            "Bu hak yalnızca klinik araştırmalarda geçerlidir.",
        ],
        expl="WMA Lizbon Bildirgesi ve Hasta Hakları Yönetmeliği, hastanın açık talebi doğrultusunda bilgi almama hakkını (başka bir kişinin yaşamını korumak için gerekli olmadıkça) güvence altına alır.",
        src=S_LIZ,
    ),
    dict(
        dept=E, topic="32. Hasta Hak ve Sorumlulukları",
        stem="Hasta Hakları Yönetmeliği kapsamında hastanın 'ikinci görüş (konsültasyon) isteme' ve 'hekimini/sağlık kuruluşunu seçme' haklarıyla ilgili hangisi doğrudur?",
        correct="Hasta mevzuat çerçevesinde sağlık kuruluşunu ve hekimini seçme, değiştirme ve başka bir uzmandan ikinci görüş alma hakkına sahiptir.",
        dis=[
            "Hasta bir kez kayıt olduğu hekimi bir daha değiştiremez.",
            "Başka bir hekimden görüş almak ilk hekime saygısızlık olup yasaktır.",
            "Hekim seçme hakkı yalnızca özel hastanelerde geçerlidir.",
            "İkinci görüş yalnızca başhekim izniyle alınabilir.",
        ],
        expl="Lizbon Bildirgesi ve Hasta Hakları Yönetmeliği hastaya hekimini özgürce seçme/değiştirme ve herhangi bir aşamada başka bir hekimden ikinci görüş alma hakkı tanır.",
        src=S_LIZ,
    ),
    dict(
        dept=E, topic="32. Hasta Hak ve Sorumlulukları",
        stem="1948 Birleşmiş Milletler İnsan Hakları Evrensel Bildirgesi'nin 25. maddesi ve Dünya Sağlık Örgütü (DSÖ) Anayasası sağlık hakkını nasıl tanımlar?",
        correct="Ulaşılabilecek en yüksek sağlık standardından yararlanmak, ırk, din, siyasi inanç, ekonomik veya sosyal durum ayrımı olmaksızın her insanın temel hakkıdır.",
        dis=[
            "Sağlık yalnızca hastalık ve sakatlığın bulunmaması hâlidir.",
            "Sağlık hakkı yalnızca çalışan sigortalı bireyler için geçerlidir.",
            "Sağlık hizmeti tamamen ticari bir ayrıcalıktır.",
            "Devletlerin koruyucu sağlık hizmeti sunma yükümlülüğü yoktur.",
        ],
        expl="DSÖ Anayasası sağlığı yalnızca hastalık/sakatlık yokluğu değil, fiziksel, ruhsal ve sosyal yönden tam bir iyilik hâli olarak ve ayrımcılıksız temel insan hakkı olarak tanımlar.",
        src=S_LIZ,
    ),
    dict(
        dept=E, topic="32. Hasta Hak ve Sorumlulukları",
        stem="Bir hastane odasında muayene yapılırken hastanın rızası olmadan tıbbi gereklilik taşımayan kişilerin ortamda bulunmaması ve fiziksel mahremiyetin korunması hangi hasta hakkı kapsamındadır?",
        correct="Mahremiyete saygı gösterilmesi hakkı",
        dis=[
            "İkinci görüş alma hakkı",
            "Refakatçi bulundurma hakkı",
            "Ziyaretçi kabul etme hakkı",
            "Dini vecibeleri yerine getirme hakkı",
        ],
        expl="Hasta Hakları Yönetmeliği Madde 21 gereği hastanın bedensel ve bilgisel mahremiyetine saygı esastır; tıbbi gereklilik ve hastanın rızası olmadan üçüncü kişiler muayene ortamında bulunamaz.",
        src=S_LIZ,
    ),
    dict(
        dept=E, topic="32. Hasta Hak ve Sorumlulukları",
        stem="Hastanın tıbbi müdahaleye ilişkin verdiği onam (rıza) ile ilgili aşağıdaki ifadelerden hangisi doğrudur?",
        correct="Hasta verdiği onamı, tıbbi müdahale başlamadan önce veya tıbbi sakınca yoksa süreç içinde her zaman geri çekebilir.",
        dis=[
            "Bir kez imzalanan onam formu asla geri çekilemez.",
            "Onam yalnızca sözlü olarak alınır, yazılı onam gerekmez.",
            "Genel (boş) bir onam formu tüm gelecek ameliyatlar için geçerlidir.",
            "Acil olmayan durumlarda onam ameliyat bittikten sonra alınabilir.",
        ],
        expl="Onam belirli ve somut bir girişim için önceden alınır (genel/boş onam geçersizdir) ve hasta özerkliği gereği müdahale öncesi rızasını serbestçe geri alabilir.",
        src=S_LIZ,
    ),
    # Konu 33: Hasta Hekim İlişkisi (1)
    dict(
        dept=E, topic="33. Hasta-Hekim İlişkisi",
        stem="Modern Hipokrat Yemini olarak bilinen ve Dünya Tabipler Birliği tarafından 1948'de kabul edilip 2017'de güncellenen, hekimlerin mesleğe başlarken ettikleri andın yer aldığı belge hangisidir?",
        correct="WMA Cenevre Bildirgesi (Hekimlik Andı)",
        dis=[
            "WMA Helsinki Bildirgesi",
            "WMA Lizbon Bildirgesi",
            "Belmont Raporu",
            "Nürnberg Kodu",
        ],
        expl="WMA Cenevre Bildirgesi (1948, 2017 güncellemesi) modern Hekimlik Andı'dır; 2017 revizyonuyla hastanın özerkliğine ve onuruna saygı ile hekimin kendi sağlığını gözetmesi de metne eklenmiştir.",
        src=S_TTB,
    ),
    # Konu 34: Klinik Araştırma Etiği (3)
    dict(
        dept=E, topic="34. Klinik Araştırma Etiği",
        stem="Yeni bir ilacın etkinliğini ve güvenliliğini standart tedaviye (veya plaseboya) karşı doğrulamak amacıyla çok merkezli, geniş hasta gruplarında (yüzlerce–binlerce hasta) yürütülen ve ruhsat başvurusuna temel oluşturan faz hangisidir?",
        correct="Faz III",
        dis=[
            "Faz 0",
            "Faz I",
            "Faz II",
            "Faz IV",
        ],
        expl="Faz III çalışmaları, ilacın etkinliğini ve güvenliliğini geniş hasta gruplarında mevcut standart tedaviyle karşılaştırarak doğrulayan ve ruhsatlandırma (FDA/EMA/TİTCK) dosyasına dayanak oluşturan aşamadır.",
        src=S_HEL,
    ),
    dict(
        dept=E, topic="34. Klinik Araştırma Etiği",
        stem="1932–1972 yılları arasında ABD'de etkili tedavi (penisilin) bulunduğu hâlde yoksul Afrikalı-Amerikalı hastalara tedavi verilmeden hastalığın doğal seyrinin izlendiği ve Belmont Raporu'nun hazırlanmasına yol açan tarihsel etik skandal hangisidir?",
        correct="Tuskegee Sifiliz Çalışması",
        dis=[
            "Framingham Kalp Çalışması",
            "John Snow Kolera Araştırması",
            "Nurses' Health Study",
            "British Doctors Study",
        ],
        expl="Tuskegee Sifiliz Çalışması (1932–1972), bilgilendirilmiş onam alınmaması ve penisilin erişilebilir olduğu hâlde kasıtlı olarak verilmemesi nedeniyle tıp tarihinin en ağır araştırma etiği ihlallerinden biri olmuş ve 1979 Belmont Raporu'nu doğurmuştur.",
        src=S_BEL,
    ),
    dict(
        dept=E, topic="34. Klinik Araştırma Etiği",
        stem="WMA Helsinki Bildirgesi'ne göre insan gönüllüler üzerinde yürütülen klinik araştırmaların sonuçlarının yayımlanmasına ilişkin etik yükümlülük nedir?",
        correct="Yalnızca olumlu (anlamlı) sonuçlar değil, olumsuz ve sonuçsuz (negatif) araştırma bulguları da kamuya açık biçimde raporlanmalı/yayımlanmalıdır.",
        dis=[
            "Yalnızca p < 0,05 çıkan olumlu çalışmalar yayımlanmalıdır.",
            "Sponsor firma isterse olumsuz sonuçlar tamamen gizlenebilir.",
            "Klinik çalışmaların kamuya açık bir kayıt sistemine kaydedilmesi gerekmez.",
            "Araştırma sonuçları yalnızca ücretli kongrelerde paylaşılmalıdır.",
        ],
        expl="Helsinki Bildirgesi Madde 35–36 gereği her klinik çalışma ilk gönüllü alınmadan önce kamuya açık bir veri tabanına (örneğin ClinicalTrials.gov) kaydedilmeli ve negatif/sonuçsuz bulgular da yayın yanlılığını önlemek için şeffafça paylaşılmalıdır.",
        src=S_HEL,
    ),
    # Konu 35: Etik Kurullar ve Çalışma İlkeleri (2)
    dict(
        dept=E, topic="35. Etik Kurullar ve Çalışma İlkeleri",
        stem="İyi Klinik Uygulamalar (GCP — Good Clinical Practice) kılavuzunun iki temel hedefi aşağıdakilerden hangisidir?",
        correct="Araştırma gönüllülerinin haklarını, güvenliğini ve esenliğini korumak — klinik çalışma verilerinin bilimsel kalitesini ve güvenilirliğini sağlamak",
        dis=[
            "İlaç fiyatlarını belirlemek — reklam stratejisi oluşturmak",
            "Etik kurul onay süresini ortadan kaldırmak — hayvan deneylerini artırmak",
            "Yalnızca istatistiksel p değerini küçültmek — yayın sayısını artırmak",
            "Gönüllülerin çalışmadan ayrılmasını zorlaştırmak — maliyeti sıfırlamak",
        ],
        expl="ICH-GCP (İyi Klinik Uygulamalar), Helsinki Bildirgesi ilkelerine dayalı uluslararası etik ve bilimsel kalite standardıdır; hem gönüllü güvenliğini hem veri bütünlüğünü güvence altına alır.",
        src=S_HEL,
    ),
    dict(
        dept=E, topic="35. Etik Kurullar ve Çalışma İlkeleri",
        stem="Bir klinik araştırmada gönüllülerden birinde beklenmeyen ciddi bir advers olay (SUSAR / ciddi istenmeyen etki) geliştiğinde sorumlu araştırmacı ne yapmalıdır?",
        correct="Öncelikle gönüllünün tıbbi güvenliğini sağlar ve olayı yasal süreler içinde destekleyiciye, etik kurula ve sağlık otoritesine (TİTCK) bildirir.",
        dis=[
            "Çalışma aksamasın diye olayı yalnızca çalışma bitiminde makalede dipnot olarak yazar.",
            "Gönüllüyü kayıtlardan silerek veri setinden çıkarır.",
            "Etik kurula bilgi vermeden protokolü tek başına değiştirir.",
            "Olayı yalnızca diğer gönüllülere duyurur, kurula bildirmez.",
        ],
        expl="Ciddi advers olayların (SAE/SUSAR) ivedilikle etik kurula, destekleyiciye ve ilgili sağlık otoritesine raporlanması gönüllü güvenliği ve GCP açısından zorunludur.",
        src=S_HEL,
    ),
    # Konu 36: Hayvan Araştırmalarında Temel İlkeler (2)
    dict(
        dept=E, topic="36. Hayvan Araştırmalarında Temel İlkeler",
        stem="Aşağıdakilerden hangisi deney hayvanı araştırmalarında uyulması gereken temel etik ve yasal kurallardan biri DEĞİLDİR?",
        correct="Hayvan deneylerine HADYEK onayı beklemeden başlayıp onay yazısını çalışma sonunda almak",
        dis=[
            "Araştırmacıların geçerli Deney Hayvanları Kullanım Sertifikası'na sahip olması",
            "Hayvanların yalnızca ruhsatlı üretim/tedarik merkezlerinden temin edilmesi",
            "Mümkün olan her durumda hayvan kullanmayan alternatif yöntemlerin (Replacement) öncelenmesi",
            "Ağrı ve stresi önlemek için uygun anestezi, analjezi ve insancıl sonlandırma uygulanması",
        ],
        expl="Tüm hayvan deneylerinde çalışmaya başlamadan önce HADYEK (Hayvan Deneyleri Yerel Etik Kurulu) onayı alınması mutlak zorunluluktur.",
        src=S_3R,
    ),
    dict(
        dept=E, topic="36. Hayvan Araştırmalarında Temel İlkeler",
        stem="Deney hayvanı kullanılan çalışmaların şeffaf, eksiksiz ve tekrarlanabilir biçimde raporlanması (böylece gereksiz hayvan tekrarlarının önlenmesi) için geliştirilen uluslararası rehber hangisidir?",
        correct="ARRIVE rehberi",
        dis=[
            "CONSORT rehberi",
            "STROBE rehberi",
            "PRISMA rehberi",
            "CARE rehberi",
        ],
        expl="ARRIVE (Animal Research: Reporting of In Vivo Experiments) rehberi, hayvan deneylerinin yöntem, örneklem büyüklüğü, randomizasyon, körleme ve anestezi/refah detaylarının eksiksiz raporlanmasını sağlar.",
        src=S_3R,
    ),
    # Konu 37: İn Vitro – İn Vivo Çalışmalar (1)
    dict(
        dept=E, topic="37. İn Vitro – İn Vivo Çalışmalar",
        stem="Yeni bir molekülün ilaç geliştirme sürecindeki standart bilimsel ve etik araştırma sırası aşağıdakilerden hangisidir?",
        correct="İn silico / İn vitro (hücre-doku) → İn vivo (preklinik hayvan deneyleri) → Klinik Faz I → Faz II → Faz III → Ruhsat → Faz IV",
        dis=[
            "Klinik Faz I → İn vitro → İn vivo hayvan deneyleri → Faz III",
            "İn vivo insan deneyleri → İn vitro hücre kültürü → Preklinik hayvan deneyleri",
            "Faz IV → Faz III → Faz II → Faz I → İn vitro",
            "Yalnızca in vitro testlerle doğrudan ruhsat verilmesi",
        ],
        expl="Helsinki Bildirgesi ve ilaç geliştirme standartlarına göre insan çalışmalarına (Faz I–III) geçilebilmesi için önce yeterli in vitro ve in vivo preklinik (hayvan) güvenlilik ve farmakoloji kanıtlarının elde edilmiş olması gerekir.",
        src=S_HEL,
    ),
]
