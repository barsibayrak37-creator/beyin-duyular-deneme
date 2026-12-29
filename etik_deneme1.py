# -*- coding: utf-8 -*-
"""Etik ve Tıbbi Araştırma Teknikleri – Deneme Sınavı 1 (80 soru)"""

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
        stem="Bir kardiyoloji kliniğinde hastaların serum potasyum düzeyi (mmol/L), hipertansiyon evresi (Evre 1, Evre 2, Evre 3), kan grubu (A, B, AB, 0) ve vücut sıcaklığı (°C) kaydediliyor. Bu değişkenlerin ölçme düzeyleri sırasıyla aşağıdakilerden hangisidir?",
        correct="Oran – Sıralama – Adlandırma – Aralık",
        dis=[
            "Aralık – Sıralama – Adlandırma – Oran",
            "Oran – Adlandırma – Sıralama – Aralık",
            "Oran – Aralık – Adlandırma – Sıralama",
            "Aralık – Adlandırma – Sıralama – Oran",
        ],
        expl="Serum potasyum (mmol/L) gerçek sıfır noktasına sahip olduğundan Oran (Ratio); hipertansiyon evresi büyüklük sırası taşıdığından Sıralama (Ordinal); kan grubu sırasız kategori olduğundan Adlandırma (Nominal); °C cinsinden sıcaklık ise gerçek sıfır içermediğinden Aralık (Interval) ölçeğindedir.",
        src=S_BIYO,
    ),
    dict(
        dept=B, topic="1. Veri Tipleri ve Ölçme Düzeyleri",
        stem="Evren (popülasyon) ve örneklem kavramlarıyla ilgili aşağıdaki ifadelerden hangisi doğrudur?",
        correct="Evren ortalaması (µ) bir parametre, örneklem standart sapması (s) ise bir istatistiktir.",
        dis=[
            "Örneklem ortalaması (x̄) bir parametre, evren varyansı (σ²) bir istatistiktir.",
            "Evrenden hesaplanan sayısal ölçülere istatistik, örneklemden hesaplananlara parametre denir.",
            "Kesikli nicel değişkenler ölçüm aletleriyle elde edilen ondalıklı değerlerdir.",
            "Hastaların çocuk sayısı sürekli nicel bir değişkendir.",
        ],
        expl="Evreni (popülasyonu) tanımlayan sayısal ölçüler parametre (µ, σ, σ², p), örneklemden hesaplanan ölçüler ise istatistik (x̄, s, s², p̂) olarak adlandırılır. Çocuk sayısı sayım ile elde edilen kesikli (discrete) nicel değişkendir.",
        src=S_PAG,
    ),
    # Konu 2: Sıklık Dağılımları ve Grafikler (4)
    dict(
        dept=B, topic="2. Sıklık Dağılımları ve Grafikler",
        stem="Sürekli bir nicel değişkenin (örneğin açlık kan şekeri değerlerinin) gruplandırılmış sıklık dağılımını göstermek için sütunlar arasında boşluk bırakılmadan çizilen grafik türü hangisidir?",
        correct="Histogram",
        dis=[
            "Çubuk (Bar) grafiği",
            "Pasta (Pie) grafiği",
            "Serpilme (Scatter) diyagramı",
            "Çizgi (Line) grafiği",
        ],
        expl="Histogram sürekli nicel verilerin sınıf aralıklarına göre frekans dağılımını gösterir ve sürekliliği vurgulamak için sütunlar birbirine bitişiktir. Çubuk ve pasta grafikleri kategorik (nitel) veriler için, serpilme diyagramı ise iki sayısal değişken arasındaki ilişki için kullanılır.",
        src=S_BIYO,
    ),
    dict(
        dept=B, topic="2. Sıklık Dağılımları ve Grafikler",
        stem="Kutu-bıyık (Box-plot) grafiği ile ilgili aşağıdaki ifadelerden hangileri doğrudur?<br>I. Kutunun alt ve üst kenarları 1. çeyreklik (Q1) ile 3. çeyrekliği (Q3) gösterir.<br>II. Kutunun içindeki kalın çizgi ortancayı (medyanı) temsil eder.<br>III. Bıyıkların dışında nokta veya yıldızla işaretlenen değerler aykırı değerleri (outlier) gösterir.<br>IV. Yalnızca normal dağılan verilerde çizilebilir.",
        correct="I, II ve III",
        dis=[
            "Yalnız I ve II",
            "I, III ve IV",
            "II, III ve IV",
            "I, II, III ve IV",
        ],
        expl="Kutu-bıyık grafiği Q1, medyan (Q2), Q3, çeyrekler arası genişlik (IQR = Q3 − Q1) ve aykırı değerleri gösterir; özellikle çarpık dağılımlarda ve grup karşılaştırmalarında parametrik olmayan özet için idealdir (normal dağılım şartı yoktur).",
        src=S_PAG,
    ),
    dict(
        dept=B, topic="2. Sıklık Dağılımları ve Grafikler",
        stem="İki sürekli nicel değişken (örneğin beden kütle indeksi ile sistolik kan basıncı) arasındaki ilişkinin yönünü ve doğrusallığını görsel olarak değerlendirmek için en uygun grafik hangisidir?",
        correct="Serpilme (Scatter) diyagramı",
        dis=[
            "Pasta grafiği",
            "Küme çubuk grafiği",
            "Histogram",
            "Gövde-yaprak (Stem-and-leaf) grafiği",
        ],
        expl="Serpilme diyagramı (scatter plot) yatay eksende X, dikey eksende Y değişkenini yerleştirerek iki sayısal değişken arasındaki korelasyonun yönünü, gücünü ve doğrusal olup olmadığını gösterir.",
        src=S_BIYO,
    ),
    dict(
        dept=B, topic="2. Sıklık Dağılımları ve Grafikler",
        stem="Bir hastanede acil servise başvuran 200 hastanın kan gruplarına göre yüzdelik dağılımını göstermek için en uygun grafikler aşağıdakilerden hangisidir?",
        correct="Çubuk (Bar) grafiği veya Pasta (Pie) grafiği",
        dis=[
            "Histogram veya Kutu-bıyık grafiği",
            "Serpilme diyagramı veya Histogram",
            "Frekans poligonu veya Serpilme diyagramı",
            "Kutu-bıyık grafiği veya Çizgi grafiği",
        ],
        expl="Kan grubu nominal (adlandırma) düzeyinde kategorik bir değişkendir. Kategorik verilerin frekans veya yüzdelerini göstermek için çubuk (bar) grafiği veya pasta (pie) grafiği kullanılır.",
        src=S_BIYO,
    ),
    # Konu 3: Merkezi Eğilim ve Konum Ölçüleri (5)
    dict(
        dept=B, topic="3. Merkezi Eğilim ve Konum Ölçüleri",
        stem="Bir serviste yatan 7 hastanın hastanede kalış süreleri (gün) sırasıyla 2, 3, 3, 4, 5, 6, 40 olarak kaydedilmiştir. Bu veri setinin ortancası (medyan) ve tepedeğeri (mod) sırasıyla nedir?",
        correct="Medyan = 4, Mod = 3",
        dis=[
            "Medyan = 9, Mod = 3",
            "Medyan = 4, Mod = 4",
            "Medyan = 5, Mod = 3",
            "Medyan = 3, Mod = 4",
        ],
        expl="Sıralı 7 veride ortanca (7+1)/2 = 4. değer olan 4'tür. En sık tekrarlanan değer 3 (iki kez) olduğundan mod = 3'tür. Aritmetik ortalama ise 63/7 = 9 olup 40 gün aykırı değerinden aşırı etkilenmiştir.",
        src=S_BIYO,
    ),
    dict(
        dept=B, topic="3. Merkezi Eğilim ve Konum Ölçüleri",
        stem="Sağa çarpık (pozitif çarpık) tek tepeli bir dağılımda aritmetik ortalama, ortanca (medyan) ve tepedeğer (mod) arasındaki tipik sıralama nasıldır?",
        correct="Ortalama > Medyan > Mod",
        dis=[
            "Mod > Medyan > Ortalama",
            "Ortalama = Medyan = Mod",
            "Medyan > Ortalama > Mod",
            "Mod > Ortalama > Medyan",
        ],
        expl="Sağa çarpık dağılımlarda sağ kuyruktaki yüksek aykırı değerler aritmetik ortalamayı sağa çeker; bu nedenle Ortalama > Medyan > Mod sıralaması oluşur. Sola çarpık dağılımlarda ise tam tersi (Ortalama < Medyan < Mod) görülür.",
        src=S_PAG,
    ),
    dict(
        dept=B, topic="3. Merkezi Eğilim ve Konum Ölçüleri",
        stem="Aykırı değerler (outliers) içeren ve normal dağılıma uymayan bir sürekli değişkenin özetlenmesinde hangi merkezi eğilim ve yaygınlık ölçüsü çiftinin kullanılması en uygundur?",
        correct="Ortanca (Medyan) ve Çeyrekler arası genişlik (IQR)",
        dis=[
            "Aritmetik ortalama ve Standart sapma",
            "Aritmetik ortalama ve Varyans",
            "Mod ve Değişim katsayısı",
            "Geometrik ortalama ve Standart hata",
        ],
        expl="Aritmetik ortalama ve standart sapma uç değerlerden çok etkilenir. Çarpık dağılımlarda veya aykırı değer varlığında uç değerlere dirençli olan ortanca (medyan) ile çeyrekler arası genişlik (IQR = Q3 − Q1 veya min–maks) raporlanır.",
        src=S_BIYO,
    ),
    dict(
        dept=B, topic="3. Merkezi Eğilim ve Konum Ölçüleri",
        stem="Küçükten büyüğe sıralanmış bir veri dizisinde 50. yüzdelik (P50) ile 25. yüzdelik (P25) sırasıyla hangi konum ölçülerine eşittir?",
        correct="Medyan (Q2) ve 1. çeyreklik (Q1)",
        dis=[
            "Aritmetik ortalama ve 1. çeyreklik (Q1)",
            "Mod ve 3. çeyreklik (Q3)",
            "Medyan (Q2) ve Çeyrekler arası genişlik (IQR)",
            "3. çeyreklik (Q3) ve 1. çeyreklik (Q1)",
        ],
        expl="P25 = Q1 (1. çeyreklik), P50 = Q2 = Medyan (ortanca) ve P75 = Q3 (3. çeyreklik) olarak tanımlanır. Verilerin ortadaki %50'si Q1 ile Q3 arasında yer alır.",
        src=S_PAG,
    ),
    dict(
        dept=B, topic="3. Merkezi Eğilim ve Konum Ölçüleri",
        stem="Bir laboratuvar testinde elde edilen antikor titreleri (1:2, 1:4, 1:8, 1:16, 1:32) gibi katlanarak artan logaritmik ölçekli verilerin merkezi eğilimini özetlemek için en uygun ortalama türü hangisidir?",
        correct="Geometrik ortalama",
        dis=[
            "Aritmetik ortalama",
            "Harmonik ortalama",
            "Mod",
            "Kırpılmış ortalama",
        ],
        expl="Serolojik antikor titreleri, bakteri üreme sayıları ve log-normal dağılan biyolojik ölçümler katlanarak (çarpımsal) arttığı için geometrik ortalama ile özetlenir.",
        src=S_BIYO,
    ),
    # Konu 4: Yaygınlık Ölçüleri (3)
    dict(
        dept=B, topic="4. Yaygınlık Ölçüleri",
        stem="Bir örneklemde n = 100 bireyin sistolik kan basıncı ortalaması 120 mmHg ve standart sapması (s) 15 mmHg bulunmuştur. Bu örneklemin ortalamasının standart hatası (SH = s / √n) kaç mmHg'dır?",
        correct="1,5",
        dis=[
            "0,15",
            "15",
            "3,0",
            "2,25",
        ],
        expl="Ortalamanın standart hatası SH = s / √n = 15 / √100 = 15 / 10 = 1,5 mmHg'dır. Örneklem büyüklüğü (n) arttıkça standart hata küçülür ve örneklem ortalaması evren ortalamasına daha hassas yaklaşır.",
        src=S_BIYO,
    ),
    dict(
        dept=B, topic="4. Yaygınlık Ölçüleri",
        stem="Ölçüm birimleri farklı olan iki değişkenin (örneğin yenidoğan doğum ağırlığı [gram] ile boy uzunluğu [cm]) göreceli değişkenliğini karşılaştırmak için hangi yaygınlık ölçüsü kullanılır?",
        correct="Değişim (Varyasyon) katsayısı (VK)",
        dis=[
            "Standart sapma",
            "Varyans",
            "Değişim aralığı (Ranj)",
            "Çeyrekler arası genişlik (IQR)",
        ],
        expl="Değişim (varyasyon) katsayısı VK = (s / x̄) × 100 formülüyle hesaplanır ve birimsiz (%) olduğu için farklı birim veya farklı ortalamaya sahip değişkenlerin değişkenliğini karşılaştırmada kullanılır.",
        src=S_PAG,
    ),
    dict(
        dept=B, topic="4. Yaygınlık Ölçüleri",
        stem="Bir veri setindeki her bir gözlem değerine 10 eklenirse, bu veri setinin aritmetik ortalaması ve standart sapması nasıl değişir?",
        correct="Aritmetik ortalama 10 artar, standart sapma değişmez.",
        dis=[
            "Hem aritmetik ortalama hem standart sapma 10 artar.",
            "Aritmetik ortalama değişmez, standart sapma 10 artar.",
            "Aritmetik ortalama 10 artar, standart sapma 100 artar.",
            "İkisi de değişmez.",
        ],
        expl="Tüm verilere sabit bir c sayısı eklendiğinde dağılım sadece eksen boyunca kayar: ortalama c kadar artar, ancak verilerin ortalamadan uzaklıkları değişmediği için varyans ve standart sapma sabit kalır.",
        src=S_PAG,
    ),
    # Konu 5: Popülasyon ve Örneklem Çeşitleri (2)
    dict(
        dept=B, topic="5. Popülasyon ve Örneklem Çeşitleri",
        stem="Bir ildeki 1000 tıp öğrencisi arasından 100 kişilik örneklem seçilirken her sınıftan (1–6. sınıflar) kendi evren oranlarıyla orantılı sayıda öğrenci rastgele seçiliyor. Bu örnekleme yöntemi hangisidir?",
        correct="Tabakalı (Stratified) rastgele örnekleme",
        dis=[
            "Küme (Cluster) örnekleme",
            "Sistematik örnekleme",
            "Basit rastgele örnekleme",
            "Kartopu (Snowball) örnekleme",
        ],
        expl="Evrenin sınıf, cinsiyet veya yaş grubu gibi homojen alt tabakalara ayrılıp her tabakadan orantılı rastgele seçim yapılması tabakalı (stratified) rastgele örneklemedir.",
        src=S_GOR,
    ),
    dict(
        dept=B, topic="5. Popülasyon ve Örneklem Çeşitleri",
        stem="Aşağıdaki örnekleme yöntemlerinden hangisi olasılıklı (rastgele) örnekleme yöntemlerinden biri DEĞİLDİR?",
        correct="Kolayda (Uygunluk / Convenience) örnekleme",
        dis=[
            "Basit rastgele örnekleme",
            "Sistematik örnekleme",
            "Tabakalı rastgele örnekleme",
            "Küme örnekleme",
        ],
        expl="Basit rastgele, sistematik, tabakalı ve küme örnekleme olasılıklı yöntemlerdir (her bireyin seçilme olasılığı bilinir). Kolayda (convenience), amaçlı (purposive), kota ve kartopu örnekleme ise olasılıksız yöntemlerdir ve seçim yanlılığına açıktır.",
        src=S_BIYO,
    ),
    # Konu 6: Kuramsal Dağılımlar (Normallik) ve Oran Testleri (1)
    dict(
        dept=B, topic="6. Kuramsal Dağılımlar ve Normallik",
        stem="Normal dağılıma uyan bir populasyonda bireylerin yaklaşık %95'i ortalama (µ) etrafında hangi aralıkta yer alır?",
        correct="µ ± 1,96σ (yaklaşık µ ± 2σ)",
        dis=[
            "µ ± 1σ",
            "µ ± 2,58σ",
            "µ ± 3σ",
            "µ ± 0,67σ",
        ],
        expl="Normal dağılımda gözlemlerin yaklaşık %68'i µ ± 1σ, %95'i µ ± 1,96σ (≈ ±2σ) ve %99,7'si µ ± 3σ (%99'u ±2,58σ) aralığındadır.",
        src=S_BIYO,
    ),
    # Konu 7: Hipotezler, Hata Tipleri, Alfa, p Değeri, Güven Sınırları (5)
    dict(
        dept=B, topic="7. Hipotezler, Hata Tipleri ve p Değeri",
        stem="Gerçekte iki tedavi arasında hiçbir fark olmadığı (H0 doğru olduğu) hâlde, istatistiksel test sonucunda fark varmış gibi H0 hipotezinin reddedilmesi hangi hatadır?",
        correct="Tip I hata (α hatası)",
        dis=[
            "Tip II hata (β hatası)",
            "Testin gücü (1 − β)",
            "Güven düzeyi (1 − α)",
            "Sistematik ölçüm hatası",
        ],
        expl="Doğru olan H0 hipotezini reddetmek Tip I (α) hatasıdır (yalancı pozitiflik). Yanlış olan H0'ı reddedememek Tip II (β) hatası, yanlış H0'ı doğru biçimde reddetme olasılığı ise testin gücüdür (1 − β).",
        src=S_BIYO,
    ),
    dict(
        dept=B, topic="7. Hipotezler, Hata Tipleri ve p Değeri",
        stem="Bir klinik araştırmada iki ilacın kan basıncını düşürme etkisi α = 0,05 anlamlılık düzeyinde karşılaştırılıyor ve p = 0,018 bulunuyor. Bu sonuç nasıl yorumlanır?",
        correct="p < α olduğundan H0 reddedilir; iki ilaç arasında istatistiksel olarak anlamlı fark vardır.",
        dis=[
            "p < α olduğundan H0 kabul edilir; iki ilaç arasında anlamlı fark yoktur.",
            "H0 hipotezinin doğru olma olasılığı %1,8'dir.",
            "İlaçlar arasındaki farkın klinik olarak çok büyük olduğu kesinleşmiştir.",
            "Tip II hata yapma olasılığı %1,8'dir.",
        ],
        expl="p < α (0,018 < 0,05) olduğunda yokluk hipotezi (H0) reddedilir ve fark istatistiksel olarak anlamlı bulunur. Ancak p değeri H0'ın doğru olma olasılığı değildir ve tek başına klinik etkinin büyüklüğünü göstermez.",
        src=S_PAG,
    ),
    dict(
        dept=B, topic="7. Hipotezler, Hata Tipleri ve p Değeri",
        stem="İki grubun ortalamaları arasındaki fark için hesaplanan %95 güven aralığı (−1,4 ile +4,8) olarak bulunuyor. α = 0,05 düzeyinde çift yönlü test sonucuna ilişkin aşağıdakilerden hangisi doğrudur?",
        correct="Güven aralığı 0 değerini içerdiğinden fark istatistiksel olarak anlamlı değildir (p > 0,05).",
        dis=[
            "Güven aralığı 0 değerini içerdiğinden H0 reddedilir (p < 0,05).",
            "Üst sınır pozitif olduğundan p < 0,01'dir.",
            "Ortalama fark istatistiksel olarak anlamlıdır çünkü aralık geniştir.",
            "Bu bilgiyle H0 hakkında hiçbir yorum yapılamaz.",
        ],
        expl="İki ortalama arasındaki farkın %95 güven aralığı 0'ı (etkisizlik değerini) içeriyorsa α = 0,05 düzeyinde çift yönlü testte p > 0,05'tir ve fark anlamlı değildir. Oran/OR/RR için etkisizlik değeri ise 1'dir.",
        src=S_BIYO,
    ),
    dict(
        dept=B, topic="7. Hipotezler, Hata Tipleri ve p Değeri",
        stem="Bir araştırmada istatistiksel testin gücünü (1 − β) artıran faktörler aşağıdakilerden hangileridir?<br>I. Örneklem büyüklüğünün (n) artırılması<br>II. Gruplar arasındaki gerçek etki büyüklüğünün artması<br>III. Ölçüm varyansının (standart sapmanın) azaltılması<br>IV. α anlamlılık düzeyinin 0,05'ten 0,001'e düşürülmesi",
        correct="I, II ve III",
        dis=[
            "Yalnız I ve II",
            "I, II ve IV",
            "II, III ve IV",
            "I, II, III ve IV",
        ],
        expl="Örneklem büyüklüğünün artması, etki büyüklüğünün artması ve varyansın azalması testin gücünü (1 − β) artırır. α'nın 0,05'ten 0,001'e küçültülmesi ise H0'ı reddetmeyi zorlaştırarak β hatasını artırır ve gücü azaltır.",
        src=S_PAG,
    ),
    dict(
        dept=B, topic="7. Hipotezler, Hata Tipleri ve p Değeri",
        stem="Bir hipotez testinde H0: µ = 100 ve H1: µ > 100 şeklinde kurulmuş olup α = 0,05 düzeyinde zHesap = 1,40 bulunmuştur (tek yönlü zTablo[0,05] = 1,65; çift yönlü zTablo[0,025] = 1,96). Aşağıdakilerden hangisi doğrudur?",
        correct="Tek yönlü testtir; zHesap < 1,65 olduğundan H0 reddedilemez.",
        dis=[
            "Çift yönlü testtir; kritik değer 1,96'dır.",
            "zHesap > 1 olduğundan H0 reddedilir.",
            "Güven düzeyi %99'dur.",
            "Tip I hata olasılığı %95'tir.",
        ],
        expl="H1: µ > 100 yön belirttiği için tek yönlü (sağ kuyruk) testtir ve α = 0,05 için kritik tablo değeri 1,65'tir. zHesap (1,40) < zTablo (1,65) olduğundan H0 reddedilemez.",
        src=S_BIYO,
    ),
    # Konu 8: İki Bağımsız Grup Karşılaştırması (2)
    dict(
        dept=B, topic="8. İki Bağımsız Grup Karşılaştırması",
        stem="Normal dağılıma uyan ve varyansları homojen (Levene testi p = 0,42) olan iki bağımsız grubun (erkek vs. kadın) hemoglobin ortalamalarını karşılaştırmak için en uygun test hangisidir?",
        correct="Bağımsız örneklemlerde Student-t testi",
        dis=[
            "Eşleştirilmiş (Paired) t testi",
            "Mann-Whitney U testi",
            "Wilcoxon işaretli sıralar testi",
            "Kruskal-Wallis testi",
        ],
        expl="İki bağımsız grubun sayısal verileri normal dağılıma uyuyor ve varyanslar eşitse (Levene p > 0,05) parametrik Student-t testi uygulanır. Varyanslar eşit değilse Welch-t, normal dağılım yoksa Mann-Whitney U testi seçilir.",
        src=S_BIYO,
    ),
    dict(
        dept=B, topic="8. İki Bağımsız Grup Karşılaştırması",
        stem="İki bağımsız grupta (n1 = 14, n2 = 15) ölçülen CRP düzeylerinin normal dağılıma uymadığı (Shapiro-Wilk p < 0,01) belirlenmiştir. İki grubu karşılaştırmak için hangi test kullanılmalıdır?",
        correct="Mann-Whitney U testi",
        dis=[
            "Bağımsız örneklemlerde t testi",
            "Wilcoxon işaretli sıralar testi",
            "Tek yönlü ANOVA",
            "McNemar testi",
        ],
        expl="Bağımsız örneklemlerde t testinin parametrik olmayan (non-parametrik) karşılığı Mann-Whitney U testidir. Wilcoxon testi bağımlı (eşli) iki grup içindir.",
        src=S_PAG,
    ),
    # Konu 9: İki Bağımlı Grup Karşılaştırması (2)
    dict(
        dept=B, topic="9. İki Bağımlı Grup Karşılaştırması",
        stem="Aynı 30 hipertansiyon hastasının ilaç tedavisi öncesi ve 8 hafta sonrası sistolik kan basıncı değerleri ölçülüyor. Fark değerleri normal dağılıma uyuyorsa tedavi etkinliğini değerlendirmek için hangi test kullanılır?",
        correct="Eşleştirilmiş (Bağımlı örneklemlerde) t testi",
        dis=[
            "Bağımsız örneklemlerde Student-t testi",
            "Mann-Whitney U testi",
            "Tek yönlü ANOVA",
            "Pearson ki-kare testi",
        ],
        expl="Aynı bireylerden tekrarlı (önce–sonra) ölçüm alındığında gruplar bağımlıdır. Farklar normal dağılıyorsa eşleştirilmiş (paired) t testi, normal dağılmıyorsa Wilcoxon işaretli sıralar testi kullanılır.",
        src=S_BIYO,
    ),
    dict(
        dept=B, topic="9. İki Bağımlı Grup Karşılaştırması",
        stem="Aynı 20 hastanın fizik tedavi öncesi ve sonrası 1–10 arası görsel analog ağrı skoru (VAS — sıralı/normal dağılmayan) karşılaştırılmak isteniyor. En uygun istatistiksel test hangisidir?",
        correct="Wilcoxon işaretli sıralar testi",
        dis=[
            "Mann-Whitney U testi",
            "Eşleştirilmiş t testi",
            "Kruskal-Wallis testi",
            "Student-t testi",
        ],
        expl="İki bağımlı (önce–sonra) grupta ordinal veya normal dağılmayan verileri karşılaştırmak için non-parametrik Wilcoxon işaretli sıralar testi uygulanır.",
        src=S_PAG,
    ),
    # Konu 10: Üç ve Daha Fazla Bağımsız Grup Karşılaştırması (4)
    dict(
        dept=B, topic="10. Üç ve Daha Fazla Grup Karşılaştırması",
        stem="Üç farklı diyet programına (A, B, C) rastgele atanan hastaların 3 ay sonundaki kilo kaybı (normal dağılımlı, varyanslar homojen) karşılaştırılıyor. Genel farkı test etmek için en uygun yöntem hangisidir?",
        correct="Tek yönlü varyans analizi (One-way ANOVA)",
        dis=[
            "Kruskal-Wallis testi",
            "Bağımsız örneklemlerde t testi",
            "Friedman testi",
            "Ki-kare testi",
        ],
        expl="Üç veya daha fazla bağımsız grupta normal dağılan ve varyansları homojen sürekli verileri karşılaştırmak için tek yönlü ANOVA (F testi) kullanılır. Birden fazla t testi yapmak Tip I hata oranını şişirir.",
        src=S_BIYO,
    ),
    dict(
        dept=B, topic="10. Üç ve Daha Fazla Grup Karşılaştırması",
        stem="Tek yönlü ANOVA sonucunda F = 6,42 ve p = 0,003 bulunmuştur. Hangi ikili gruplar arasında anlamlı fark olduğunu belirlemek için aşağıdakilerden hangisi uygulanır?",
        correct="Post-hoc çoklu karşılaştırma testi (örneğin Tukey veya Bonferroni)",
        dis=[
            "Shapiro-Wilk testi",
            "Levene testi",
            "Pearson korelasyon testi",
            "McNemar testi",
        ],
        expl="ANOVA anlamlı çıktığında (p < 0,05) en az bir grubun farklı olduğunu gösterir ama hangi grupların farklı olduğunu söylemez; bunun için Tukey, Bonferroni, Scheffé (varyanslar eşitse) veya Tamhane T2 / Games-Howell (varyanslar eşit değilse) gibi post-hoc testler yapılır.",
        src=S_BIYO,
    ),
    dict(
        dept=B, topic="10. Üç ve Daha Fazla Grup Karşılaştırması",
        stem="Dört farklı hastanenin acil servis bekleme süreleri (sağa çarpık, normal dağılmıyor) karşılaştırılmak isteniyor. En uygun non-parametrik test hangisidir?",
        correct="Kruskal-Wallis H testi",
        dis=[
            "Tek yönlü ANOVA",
            "Mann-Whitney U testi",
            "Wilcoxon işaretli sıralar testi",
            "Friedman testi",
        ],
        expl="Üç veya daha fazla bağımsız grupta normal dağılım varsayımı sağlanmadığında tek yönlü ANOVA yerine Kruskal-Wallis H testi kullanılır (ardından Dunn-Bonferroni post-hoc). Friedman testi 3+ bağımlı ölçüm içindir.",
        src=S_PAG,
    ),
    dict(
        dept=B, topic="10. Üç ve Daha Fazla Grup Karşılaştırması",
        stem="Tek yönlü ANOVA analizinde varyansların homojen olmadığı (Levene testi p = 0,004) saptanmıştır. Bu durumda post-hoc karşılaştırma için hangisinin seçilmesi en uygundur?",
        correct="Tamhane T2 veya Games-Howell",
        dis=[
            "Tukey HSD",
            "LSD (Least Significant Difference)",
            "Scheffé",
            "Student-Newman-Keuls",
        ],
        expl="Varyans homojenliği bozulduğunda (Levene p < 0,05) Welch/Brown-Forsythe ANOVA ve post-hoc olarak varyans eşitliği varsaymayan Tamhane T2 veya Games-Howell testleri tercih edilir.",
        src=S_BIYO,
    ),
    # Konu 11: Kategorik Veri Analizleri (2)
    dict(
        dept=B, topic="11. Kategorik Veri Analizleri",
        stem="Bir 2×2 çapraz tabloda beklenen gözeneğe düşen değerlerden biri 5'ten küçük (örneğin 3,2) bulunduğunda iki kategorik değişken arasındaki ilişkiyi test etmek için hangisi kullanılmalıdır?",
        correct="Fisher'ın kesin (Exact) testi",
        dis=[
            "Pearson ki-kare testi",
            "Student-t testi",
            "Mann-Whitney U testi",
            "Tek yönlü ANOVA",
        ],
        expl="2×2 tablolarda beklenen değerlerden herhangi biri 5'ten küçükse Pearson ki-kare yaklaşımı güvenilir değildir; bunun yerine Fisher'ın kesin (exact) testi uygulanır.",
        src=S_PAG,
    ),
    dict(
        dept=B, topic="11. Kategorik Veri Analizleri",
        stem="Yeni bir hızlı tanı testi 200 kişide deneniyor: Hasta olan 100 kişiden 80'inde test pozitif, sağlıklı 100 kişiden 90'ında test negatif bulunuyor. Bu testin duyarlılığı (sensitivite) ve pozitif öngörü değeri (PPV) sırasıyla nedir?",
        correct="Duyarlılık = %80 (80/100), PPV = %88,9 (80/90)",
        dis=[
            "Duyarlılık = %90 (90/100), PPV = %80 (80/100)",
            "Duyarlılık = %80 (80/100), PPV = %81,8 (90/110)",
            "Duyarlılık = %88,9 (80/90), PPV = %80 (80/100)",
            "Duyarlılık = %90 (90/100), PPV = %88,9 (80/90)",
        ],
        expl="GP = 80, YN = 20, GN = 90, YP = 10. Duyarlılık = GP / (GP + YN) = 80 / 100 = %80. Pozitif öngörü değeri PPV = GP / (GP + YP) = 80 / (80 + 10) = 80 / 90 = %88,9. (90/110 ise NPV'dir.)",
        src=S_GOR,
    ),
    # Konu 12: Korelasyon (1)
    dict(
        dept=B, topic="12. Korelasyon",
        stem="İki sürekli değişken arasındaki korelasyon katsayısı r = −0,84 (p < 0,001) olarak hesaplanmıştır. Bu bulgu nasıl yorumlanır?",
        correct="İki değişken arasında güçlü, negatif (ters) yönlü ve istatistiksel olarak anlamlı bir ilişki vardır.",
        dis=[
            "İki değişken arasında çok zayıf bir ilişki vardır çünkü r negatiftir.",
            "X değişkenindeki artış kesin olarak Y'deki azalışın nedenidir.",
            "İki değişken arasında ilişki yoktur.",
            "Y'deki değişimin %84'ü X tarafından açıklanmaktadır.",
        ],
        expl="Korelasyon gücünü |r| (mutlak değer) belirler: |−0,84| = 0,84 güçlü ilişki, eksi işareti ise ters (negatif) yön gösterir. Korelasyon tek başına nedensellik kanıtlamaz ve açıklanan varyans r² = (−0,84)² ≈ %70,6'dır.",
        src=S_BIYO,
    ),
    # Konu 13: Regresyon (2)
    dict(
        dept=B, topic="13. Regresyon",
        stem="Basit doğrusal regresyon modelinde Y = 42 + 1,5X (R² = 0,64) denklemi elde edilmiştir. Aşağıdaki yorumlardan hangisi doğrudur?",
        correct="X değerindeki her 1 birimlik artış Y değerinde ortalama 1,5 birimlik artışla ilişkilidir ve Y'deki değişkenliğin %64'ü X ile açıklanır.",
        dis=[
            "X = 0 iken Y değeri 1,5 olur.",
            "X değerindeki her 1 birimlik artış Y değerinde 42 birimlik artış oluşturur.",
            "Y'deki değişkenliğin %80'i X ile açıklanmaktadır.",
            "Eğim katsayısı 42, kesim noktası 1,5'tir.",
        ],
        expl="Y = a + bX denkleminde a = 42 kesim noktası (X=0 iken Y), b = 1,5 eğim (X'teki 1 birimlik değişime karşılık Y'deki ortalama değişim) ve R² = 0,64 belirleme katsayısı (Y'deki toplam varyansın %64'ünün modelle açıklandığı) anlamına gelir.",
        src=S_BIYO,
    ),
    dict(
        dept=B, topic="13. Regresyon",
        stem="Bağımlı değişkenin iki kategorili (örneğin hastalık var = 1 / yok = 0) olduğu bir çalışmada birden fazla risk faktörünün hastalık olasılığı üzerindeki etkisini modellemek için hangi regresyon yöntemi kullanılır?",
        correct="Lojistik regresyon",
        dis=[
            "Basit doğrusal regresyon",
            "Çoklu doğrusal regresyon",
            "Tek yönlü ANOVA",
            "Pearson korelasyon analizi",
        ],
        expl="Bağımlı değişken ikili (binary: var/yok, öldü/yaşadı) olduğunda lojistik regresyon kullanılır ve sonuçlar Odds Ratio (OR) olarak ifade edilir. Doğrusal regresyon sürekli bağımlı değişkenler içindir.",
        src=S_PAG,
    ),

    # ==================== HALK SAĞLIĞI VE EPİDEMİYOLOJİ (13) ====================
    # Konu 14: Epidemiyolojinin Tanımı ve Kullanım Alanları (2)
    dict(
        dept=H, topic="14. Epidemiyolojinin Tanımı ve Kullanım Alanları",
        stem="Epidemiyolojinin 'kişi, yer ve zaman' özelliklerine göre sağlık olaylarının dağılımını inceleyen temel yaklaşımı aşağıdakilerden hangisidir?",
        correct="Tanımlayıcı epidemiyoloji",
        dis=[
            "Analitik epidemiyoloji",
            "Deneysel epidemiyoloji",
            "Moleküler epidemiyoloji",
            "Farmakoepidemiyoloji",
        ],
        expl="Epidemiyoloji hastalıkların dağılımını (kişi, yer, zaman — tanımlayıcı epidemiyoloji) ve belirleyicilerini/nedenlerini (analitik ve deneysel epidemiyoloji) inceler.",
        src=S_GOR,
    ),
    dict(
        dept=H, topic="14. Epidemiyolojinin Tanımı ve Kullanım Alanları",
        stem="Aşağıdakilerden hangisi epidemiyolojinin temel kullanım alanlarından biri DEĞİLDİR?",
        correct="Bireysel hastanın ameliyat tekniğini seçmek",
        dis=[
            "Toplumun sağlık düzeyini ve hastalık yükünü belirlemek",
            "Hastalıkların etiyolojisini ve risk faktörlerini araştırmak",
            "Sağlık hizmetlerinin ve tarama programlarının etkinliğini değerlendirmek",
            "Hastalıkların doğal seyrini ve prognozunu incelemek",
        ],
        expl="Epidemiyoloji toplum düzeyinde sağlık durumunu saptama, neden araştırma, doğal seyir/prognoz belirleme ve sağlık hizmetlerini planlama-değerlendirme amacıyla kullanılır; bireysel cerrahi teknik seçimi klinik tıbbın alanıdır.",
        src=S_GOR,
    ),
    # Konu 15: Sağlık Düzeyi Ölçütleri (2)
    dict(
        dept=H, topic="15. Sağlık Düzeyi Ölçütleri",
        stem="Bir ilde yıl içinde 100.000 kişilik risk altındaki nüfusta 250 yeni tüberküloz vakası saptanmış, aynı yıl içinde mevcut tüberküloz hastalarının sayısı (yeni + eski) 1.000 olarak kaydedilmiştir. İnsidans hızı ve prevalans sırasıyla hangisidir?",
        correct="İnsidans = 250 / 100.000; Prevalans = 1.000 / 100.000",
        dis=[
            "İnsidans = 1.000 / 100.000; Prevalans = 250 / 100.000",
            "İnsidans = 750 / 100.000; Prevalans = 1.000 / 100.000",
            "İnsidans = 250 / 1.000; Prevalans = 1.000 / 100.000",
            "İnsidans = 250 / 100.000; Prevalans = 750 / 100.000",
        ],
        expl="İnsidans belirli bir sürede ortaya çıkan YENİ vaka sayısının risk altındaki nüfusa oranıdır (250/100.000). Prevalans ise yeni + eski TÜM mevcut vakaların nüfusa oranıdır (1.000/100.000).",
        src=S_GOR,
    ),
    dict(
        dept=H, topic="15. Sağlık Düzeyi Ölçütleri",
        stem="Bir hastalık için tedavi yöntemlerinin gelişmesiyle hastaların yaşam süresi belirgin şekilde uzuyor, ancak yeni vaka oluşumu (insidans) değişmiyor. Bu durumda hastalığın prevalansı nasıl değişir?",
        correct="Prevalans artar.",
        dis=[
            "Prevalans azalır.",
            "Prevalans değişmez.",
            "İnsidans hızı otomatik olarak iki katına çıkar.",
            "Fatalite hızı artar.",
        ],
        expl="Kararlı durumda Prevalans ≈ İnsidans × Hastalık süresi (P ≈ I × D). İnsidans sabitken sağkalım (süre) uzarsa havuzdaki hasta sayısı birikir ve prevalans artar; fatalite hızı ise azalır.",
        src=S_GOR,
    ),
    # Konu 16: Veri Kaynakları (1)
    dict(
        dept=H, topic="16. Veri Kaynakları",
        stem="Ülkemizde doğum, ölüm ve nüfus kayıtlarının düzenli olarak tutulduğu, sağlık ölçütlerinin paydasını sağlayan temel rutin veri kaynağı hangisidir?",
        correct="Vital (hayati) istatistikler ve nüfus kayıt sistemleri (TÜİK / MERNİS / ÖBS)",
        dis=[
            "Yalnızca üniversite hastanesi poliklinik defterleri",
            "Rastgele seçilmiş tek bir anket çalışması",
            "İlaç firmalarının satış raporları",
            "Olgu sunumu derlemeleri",
        ],
        expl="Vital istatistikler (doğum, ölüm, evlenme, boşanma kayıtları) ve nüfus kayıtları (MERNİS/ADNKS, Ölüm Bildirim Sistemi) rutin epidemiyolojik veri kaynaklarının temelini oluşturur.",
        src=S_GOR,
    ),
    # Konu 17: Tanımlayıcı Araştırmalar (1)
    dict(
        dept=H, topic="17. Tanımlayıcı Araştırmalar",
        stem="Ekolojik (korelasyonel) çalışmalarla ilgili aşağıdaki ifadelerden hangisi doğrudur?",
        correct="Gözlem birimi birey değil toplum/grup düzeyindedir; grup düzeyindeki ilişkiden bireysel çıkarım yapmak 'ekolojik yanılgı' doğurur.",
        dis=[
            "Nedenselliği kanıtlamada randomize kontrollü çalışmalardan üstündür.",
            "Bireysel düzeyde maruziyet ve sonuç ölçümü zorunludur.",
            "Maliyeti en yüksek ve en uzun süren araştırma tasarımıdır.",
            "Karıştırıcı (confounder) değişkenleri tamamen kontrol eder.",
        ],
        expl="Ekolojik çalışmalarda analiz birimi ülkeler, iller veya topluluklardır (ucuz ve hızlıdır, hipotez üretir). Ancak grup ortalamalarına bakarak bireyler hakkında çıkarım yapmak ekolojik yanılgıya (ecological fallacy) yol açar.",
        src=S_ROT,
    ),
    # Konu 18: Kesitsel Araştırmalar (1)
    dict(
        dept=H, topic="18. Kesitsel Araştırmalar",
        stem="Bir ilçe merkezinde rastgele seçilen 1.200 yetişkinde aynı anda hem sigara içme durumu hem de KOAH varlığı sorgulanıp spirometri ile değerlendiriliyor. Bu araştırmanın tasarımı ve temel sınırlılığı hangisidir?",
        correct="Kesitsel araştırma; maruziyet ve hastalık aynı anda ölçüldüğü için zamansal (neden–sonuç) ilişki kurulamaz.",
        dis=[
            "Prospektif kohort; izlem kaybı yüksektir.",
            "Vaka-kontrol; hatırlama yanlılığı yoktur.",
            "Müdahale araştırması; körleme yapılamaz.",
            "Kesitsel araştırma; insidans hızını doğrudan ölçer.",
        ],
        expl="Kesitsel (prevalans) araştırmalar belirli bir zaman kesitinde maruziyet ve hastalığı eşzamanlı ölçer; prevalans verir ancak hangisinin önce başladığını (zamansallık) gösteremediği için nedensellik kanıtlayamaz.",
        src=S_GOR,
    ),
    # Konu 19: Vaka-Kontrol Araştırmaları (2)
    dict(
        dept=H, topic="19. Vaka-Kontrol Araştırmaları",
        stem="Nadir görülen ve uzun latent döneme sahip bir kanser türünün risk faktörlerini görece kısa sürede ve düşük maliyetle araştırmak için en uygun analitik tasarım hangisidir?",
        correct="Vaka-kontrol araştırması",
        dis=[
            "Prospektif kohort araştırması",
            "Kesitsel araştırma",
            "Randomize kontrollü klinik çalışma",
            "Saha müdahale çalışması",
        ],
        expl="Vaka-kontrol çalışmaları hastalıktan (vaka ve kontrol gruplarından) başlayıp geriye dönük maruziyeti sorgular; nadir hastalıklar ve uzun latent dönemli durumlar için en pratik ve ekonomik tasarımdır.",
        src=S_GOR,
    ),
    dict(
        dept=H, topic="19. Vaka-Kontrol Araştırmaları",
        stem="Bir vaka-kontrol çalışmasında 100 akciğer kanserli hastanın 80'i, 100 sağlıklı kontrolün ise 40'ı sigara içmektedir. Bu çalışmada hesaplanan Tahmini Rölatif Risk (Odds Ratio / OR) değeri kaçtır?",
        correct="6,0",
        dis=[
            "2,0",
            "3,0",
            "4,0",
            "0,5",
        ],
        expl="2×2 tabloda a = 80 (vaka, sigara+), b = 40 (kontrol, sigara+), c = 20 (vaka, sigara−), d = 60 (kontrol, sigara−). OR = (a × d) / (b × c) = (80 × 60) / (40 × 20) = 4800 / 800 = 6,0.",
        src=S_GOR,
    ),
    # Konu 20: Kohort Araştırmaları (2)
    dict(
        dept=H, topic="20. Kohort Araştırmaları",
        stem="Başlangıçta sağlıklı 500 maruz kalan ve 500 maruz kalmayan birey 5 yıl izleniyor. Maruz kalanlarda 50, maruz kalmayanlarda 10 yeni diyabet vakası gelişiyor. Rölatif Risk (RR) ve Atfedilen Risk (AR) sırasıyla nedir?",
        correct="RR = 5,0; AR = %8 (1000'de 80)",
        dis=[
            "RR = 0,2; AR = %10",
            "RR = 5,0; AR = %12",
            "RR = 4,0; AR = %8",
            "RR = 5,0; AR = %2",
        ],
        expl="Maruz kalanlarda insidans Ie = 50/500 = 0,10 (%10); maruz kalmayanlarda Io = 10/500 = 0,02 (%2). RR = Ie / Io = 0,10 / 0,02 = 5,0. Atfedilen Risk AR = Ie − Io = %10 − %2 = %8.",
        src=S_GOR,
    ),
    dict(
        dept=H, topic="20. Kohort Araştırmaları",
        stem="Prospektif kohort çalışmalarının vaka-kontrol çalışmalarına göre temel üstünlükleri arasında aşağıdakilerden hangileri yer alır?<br>I. İnsidans hızını doğrudan ölçebilmesi<br>II. Zamansal (maruziyet → hastalık) ilişkiyi net gösterebilmesi<br>III. Tek bir maruziyetin birden fazla sağlık sonucunu inceleyebilmesi<br>IV. Hatırlama (recall) yanlılığına daha az açık olması",
        correct="I, II, III ve IV",
        dis=[
            "Yalnız I ve II",
            "I, II ve III",
            "II, III ve IV",
            "I ve IV",
        ],
        expl="Prospektif kohortlar maruziyetten sonuca ileriye dönük izlem yaptığı için insidansı doğrudan ölçer, zamansallığı kesinleştirir, tek maruziyetin çoklu sonuçlarını görebilir ve maruziyet hastalık öncesi kaydedildiği için hatırlama yanlılığı düşüktür.",
        src=S_GOR,
    ),
    # Konu 21: Müdahale Araştırmaları (1)
    dict(
        dept=H, topic="21. Müdahale Araştırmaları",
        stem="Randomize kontrollü klinik çalışmalarda (RKÇ) 'randomizasyon' (rastgele atama) ve 'çift körleme' uygulamalarının temel amaçları sırasıyla nelerdir?",
        correct="Bilinen ve bilinmeyen karıştırıcıları gruplar arasında dengelemek (seçim yanlılığını önlemek) — ölçüm/değerlendirme yanlılığını önlemek",
        dis=[
            "Örneklem büyüklüğünü küçültmek — izlem süresini kısaltmak",
            "Yalnızca maliyet düşürmek — veri girişini hızlandırmak",
            "Hatırlama yanlılığını artırmak — plasebo etkisini güçlendirmek",
            "İnsidans yerine prevalans ölçmek — etik kurul onayını atlamak",
        ],
        expl="Randomizasyon hem bilinen hem bilinmeyen karıştırıcıları (confounders) müdahale ve kontrol gruplarına dengeli dağıtarak seçim yanlılığını önler. Çift körleme (hem hasta hem araştırmacı tedaviyi bilmez) ise bilgi/ölçüm ve plasebo yanlılıklarını en aza indirir.",
        src=S_GOR,
    ),
    # Konu 22: Epidemiyolojide Neden Kavramı (1)
    dict(
        dept=H, topic="22. Epidemiyolojide Neden Kavramı",
        stem="Bradford Hill'in nedensellik kriterleri arasında 'olmazsa olmaz' (zorunlu) tek kriter aşağıdakilerden hangisidir?",
        correct="Zamansal ilişki (Nedenin sonuçtan önce gelmesi)",
        dis=[
            "İlişkinin gücü",
            "Doz-yanıt ilişkisi",
            "Özgüllük",
            "Biyolojik akla yatkınlık",
        ],
        expl="Bradford Hill kriterlerinden zamansallık (temporality — etkenin hastalıktan önce bulunması) nedensellik için mutlak zorunlu tek kriterdir; diğerleri (güç, tutarlılık, doz-yanıt, biyolojik mantık vb.) kanıtı destekler.",
        src=S_ROT,
    ),

    # ==================== BİLİMSEL ARAŞTIRMA VE YAZIM (14) ====================
    # Konu 23: Bilim Nedir / Bilimsel Araştırma Aşamaları (3)
    dict(
        dept=A, topic="23. Bilim ve Bilimsel Araştırma Aşamaları",
        stem="Bilimsel bilginin temel özellikleriyle ilgili aşağıdakilerden hangisi YANLIŞTIR?",
        correct="Bilimsel bilgi mutlak, değişmez ve dogmatiktir.",
        dis=[
            "Gözlem ve deneye dayalıdır (olgusaldır).",
            "Yanlışlanabilir ve sınanabilir önermeler içerir.",
            "Tekrarlanabilir ve denetlenebilir yöntemlerle elde edilir.",
            "Birikimli olarak ilerler ve yeni kanıtlarla güncellenebilir.",
        ],
        expl="Bilimsel bilgi dogmatik ve mutlak değildir; Karl Popper'ın vurguladığı gibi yanlışlanabilir, eleştiriye açık ve yeni kanıtlarla değişebilir niteliktedir.",
        src=S_DAY,
    ),
    dict(
        dept=A, topic="23. Bilim ve Bilimsel Araştırma Aşamaları",
        stem="Bir bilimsel araştırma planlanırken izlenen temel aşamaların doğru mantıksal sırası aşağıdakilerden hangisidir?",
        correct="Araştırma sorusunun/problemin tanımlanması → Literatür taraması → Hipotez ve yöntem geliştirme → Veri toplama ve analiz → Raporlama/Yayınlama",
        dis=[
            "Veri toplama → Hipotez kurma → Literatür taraması → Yayınlama",
            "Yöntem geliştirme → Yayınlama → Araştırma sorusu belirleme → Veri analizi",
            "Literatür taraması → Veri analizi → Araştırma sorusu belirleme → Hipotez kurma",
            "Hipotez kurma → Raporlama → Veri toplama → Literatür taraması",
        ],
        expl="Bilimsel araştırma süreci problemin/araştırma sorusunun netleştirilmesiyle başlar; literatür taraması, hipotez ve tasarım/yöntem planlaması (etik kurul onayı dahil), veri toplama, istatistiksel analiz ve sonuçların yorumlanıp yayımlanması ile devam eder.",
        src=S_DAY,
    ),
    dict(
        dept=A, topic="23. Bilim ve Bilimsel Araştırma Aşamaları",
        stem="İyi bir klinik araştırma sorusu kurmak için kullanılan PICO kısaltması hangi dört bileşeni ifade eder?",
        correct="Population (Hasta/Popülasyon) – Intervention (Müdahale) – Comparison (Karşılaştırma) – Outcome (Sonuç)",
        dis=[
            "Protocol – Index – Control – Observation",
            "Prevalence – Incidence – Cohort – Odds",
            "Publication – Impact – Citation – Open-access",
            "Patient – Informed consent – Confidentiality – Objectivity",
        ],
        expl="PICO çerçevesi (P: Popülasyon/Hasta, I: Müdahale/Maruziyet, C: Karşılaştırma/Kontrol, O: Sonuç/Outcome) odaklanmış, yanıtlanabilir klinik araştırma sorusu oluşturmanın standart yöntemidir.",
        src=S_OCEBM,
    ),
    # Konu 24: Anket Hazırlama (2)
    dict(
        dept=A, topic="24. Anket Hazırlama",
        stem="Anket formu hazırlanırken kaçınılması gereken en önemli soru yazım hatalarından biri aşağıdakilerden hangisidir?",
        correct="Yönlendirici veya tek maddede iki farklı konuyu soran (çift namlulu) sorular yazmak",
        dis=[
            "Kısa, açık ve katılımcının anlayacağı sade bir dil kullanmak",
            "Hassas ve demografik soruları katılımcıyı yormayacak uygun sıraya yerleştirmek",
            "Anketi uygulamadan önce küçük bir grupta pilot (ön) deneme yapmak",
            "Cevap seçeneklerinin birbirini dışlayan ve kapsayıcı olmasını sağlamak",
        ],
        expl="Yönlendirici ('Sigaranın çok zararlı olduğunu düşünmüyor musunuz?') ve çift namlulu ('Hastanenin temizliğinden ve yemeklerinden memnun musunuz?') sorular yanıt yanlılığına yol açar; kesinlikle kaçınılmalıdır.",
        src=S_GOR,
    ),
    dict(
        dept=A, topic="24. Anket Hazırlama",
        stem="Yeni geliştirilen bir anketin sahada uygulanmadan önce hedef kitleye benzer küçük bir grupta denenmesinin (pilot çalışma / ön uygulama) temel amacı nedir?",
        correct="Anlaşılmayan soruları, uygulama süresini ve teknik aksaklıkları önceden saptayıp düzeltmek",
        dis=[
            "Çalışmanın nihai p değerini önceden kesinleştirmek",
            "Etik kurul iznine gerek kalmadan veri toplamak",
            "Örneklem büyüklüğünü yarıya indirmek",
            "Yalnızca araştırmacının hipotezini doğrulayan soruları seçmek",
        ],
        expl="Pilot (ön) uygulama, soruların anlaşılırlığını, yanıt seçeneklerinin yeterliliğini, ortalama doldurma süresini ve geçerlilik/güvenirlik sorunlarını ana çalışma öncesi belirleyerek düzeltme olanağı sağlar.",
        src=S_GOR,
    ),
    # Konu 25: Kanıta Ulaşmada Kullanılan Bilgi Kaynakları (2)
    dict(
        dept=A, topic="25. Kanıta Ulaşmada Bilgi Kaynakları",
        stem="Kanıta dayalı tıp piramidinde (OCEBM) en yüksek kanıt düzeyini temsil eden çalışma türü aşağıdakilerden hangisidir?",
        correct="Randomize kontrollü çalışmaların sistematik derlemeleri ve meta-analizleri",
        dis=[
            "Olgu sunumları ve olgu serileri",
            "Uzman görüşleri ve editöre mektuplar",
            "Kesitsel araştırmalar",
            "Hayvan ve in vitro laboratuvar çalışmaları",
        ],
        expl="Kanıt piramidinin zirvesinde RKÇ'lerin sistematik derlemeleri ve meta-analizleri (Düzey 1a) bulunur; aşağı doğru RKÇ'ler, kohort, vaka-kontrol, kesitsel, olgu sunumu ve uzman görüşü şeklinde sıralanır.",
        src=S_OCEBM,
    ),
    dict(
        dept=A, topic="25. Kanıta Ulaşmada Bilgi Kaynakları",
        stem="PubMed veri tabanında sistematik literatür taraması yapılırken kontrollü tıbbi konu başlıklarını kullanmak için hangi dizinleme sisteminden yararlanılır?",
        correct="MeSH (Medical Subject Headings)",
        dis=[
            "DOI (Digital Object Identifier)",
            "ISSN (International Standard Serial Number)",
            "ORCID",
            "CONSORT",
        ],
        expl="MeSH (Medical Subject Headings), ABD Ulusal Tıp Kütüphanesi (NLM) tarafından PubMed/MEDLINE makalelerini standart terimlerle dizinlemek için kullanılan hiyerarşik kontrollü sözlüktür.",
        src=S_DAY,
    ),
    # Konu 26: Makalede Giriş Bölümü (1)
    dict(
        dept=A, topic="26. Makalede Giriş Bölümü",
        stem="IMRAD yapısındaki bilimsel bir makalenin 'Giriş (Introduction)' bölümüyle ilgili aşağıdakilerden hangisi doğrudur?",
        correct="Genelden özele (huni) yaklaşımıyla bilinenleri özetler, literatürdeki boşluğu vurgular ve son paragrafta çalışmanın amacını/hipotezini açıkça belirtir.",
        dis=[
            "Çalışmanın istatistiksel analiz sonuçlarını ve tablolarını içerir.",
            "Araştırmada kullanılan tüm cihazların marka ve modelini detaylandırır.",
            "Çalışmanın kısıtlılıklarını (limitations) ayrıntılı biçimde tartışır.",
            "Konuyla ilgili tüm tarihsel literatürü ders kitabı uzunluğunda aktarır.",
        ],
        expl="Giriş bölümü 'Neden bu çalışma yapıldı?' sorusunu yanıtlar: genel bağlamdan daralarak bilgi boşluğunu tanımlar ve sonunda çalışmanın amacını/hipotezini net biçimde sunar. Sonuçlar ve kısıtlılıklar Giriş'te yer almaz.",
        src=S_DAY,
    ),
    # Konu 27: Gereç ve Yöntem Yazımı (1)
    dict(
        dept=A, topic="27. Gereç ve Yöntem Yazımı",
        stem="Bilimsel bir makalenin 'Gereç ve Yöntem (Materials and Methods)' bölümünün temel amacı ve olmazsa olmaz unsurları nelerdir?",
        correct="Başka bir araştırmacının çalışmayı birebir tekrarlayabilmesini sağlamak; çalışma tasarımı, dahil etme/dışlama kriterleri, etik kurul onayı ve istatistiksel yöntemleri içermelidir.",
        dis=[
            "Elde edilen bulguları diğer yazarların sonuçlarıyla kıyaslamak",
            "Çalışmanın ana sonuçlarını grafiklerle özetlemek",
            "Yalnızca istatistiksel olarak anlamlı çıkan testleri listelemek",
            "Gelecekteki araştırmalar için politika önerileri sunmak",
        ],
        expl="Gereç ve Yöntem 'Nasıl yapıldı?' sorusunu yanıtlar ve tekrarlanabilirlik (reproducibility) ilkesini güvenceye alır. Etik kurul onay numarası, bilgilendirilmiş onam, örneklem seçimi ve istatistiksel testler burada açıkça yazılır.",
        src=S_DAY,
    ),
    # Konu 28: Bulguların Yazımı (1)
    dict(
        dept=A, topic="28. Bulguların Yazımı",
        stem="Bilimsel bir makalenin 'Bulgular (Results)' bölümü yazılırken uyulması gereken temel kural aşağıdakilerden hangisidir?",
        correct="Veriler yorum katılmadan nesnel biçimde sunulmalı; tablo ve şekillerdeki tüm sayılar metin içinde birebir tekrarlanmamalı, yalnızca öne çıkan bulgular vurgulanmalıdır.",
        dis=[
            "Her bulgunun hemen ardından literatürdeki diğer çalışmalarla uzun tartışması yapılmalıdır.",
            "Sadece istatistiksel olarak anlamlı (p < 0,05) çıkan veriler yazılmalı, anlamsız sonuçlar gizlenmelidir.",
            "Tablodaki her bir hücre metin içinde cümlelerle tek tek tekrar edilmelidir.",
            "Kullanılan anketin ve etik kurulun adı yalnızca Bulgular bölümünde geçmelidir.",
        ],
        expl="Bulgular bölümü 'Ne bulundu?' sorusunu nesnel ve yorumsız biçimde yanıtlar; geçmiş zamanla yazılır, tablo/şekiller metni tekrar etmez, tamamlar ve olumsuz/anlamsız sonuçlar da şeffafça raporlanır.",
        src=S_DAY,
    ),
    # Konu 29: Tartışma ve Kaynakların Yazımı (2)
    dict(
        dept=A, topic="29. Tartışma ve Kaynakların Yazımı",
        stem="Bilimsel bir makalenin 'Tartışma (Discussion)' bölümü için aşağıdakilerden hangisi YANLIŞTIR?",
        correct="Bulgular bölümünde hiç yer almayan yeni veriler ve yeni tablolar ilk kez Tartışma bölümünde sunulmalıdır.",
        dis=[
            "İlk paragrafta çalışmanın temel bulgusu özetlenir.",
            "Sonuçlar literatürdeki benzer ve çelişen çalışmalarla karşılaştırılır.",
            "Çalışmanın güçlü yönleri ve kısıtlılıkları (limitations) dürüstçe belirtilir.",
            "Verilerin desteklediği sınırlar içinde klinik/bilimsel çıkarımlar ve öneriler yapılır.",
        ],
        expl="Tartışma 'Bulgular ne anlama geliyor?' sorusunu yanıtlar; yeni ham veri veya yeni istatistiksel sonuçlar kesinlikle Tartışma bölümüne sonradan eklenmez.",
        src=S_DAY,
    ),
    dict(
        dept=A, topic="29. Tartışma ve Kaynakların Yazımı",
        stem="Tıp dergilerinde yaygın olarak kullanılan Vancouver kaynak yazım stilinin ayırt edici özelliği hangisidir?",
        correct="Kaynaklar metin içinde geçiş sırasına göre numaralandırılır ve kaynaklar listesi bu numara sırasıyla düzenlenir.",
        dis=[
            "Metin içinde yazar soyadı ve yıl yazılır, liste alfabetik sıralanır.",
            "Kaynaklar yalnızca yayın yılına göre en yeniden en eskiye sıralanır.",
            "Yazar adları tamamen büyük harfle ve unvanlarıyla (Prof. Dr.) yazılır.",
            "Kaynak numarası yalnızca makalenin en sonunda topluca verilir.",
        ],
        expl="Vancouver (ICMJE) stili geçiş sırasına göre numaralandırma (1, 2, 3...) kullanır. Yazar-yıl + alfabetik liste düzeni ise Harvard/APA stilinin özelliğidir.",
        src=S_ICMJE,
    ),
    # Konu 30: Yazar Seçimi, Başlık ve Özet (2)
    dict(
        dept=A, topic="30. Yazar Seçimi, Başlık ve Özet",
        stem="ICMJE (Uluslararası Tıp Dergisi Editörleri Komitesi) kriterlerine göre bir kişinin bilimsel bir makalede 'yazar' olarak yer alabilmesi için aşağıdakilerden hangisi gereklidir?",
        correct="Tasarım/veri/analizde önemli katkı, taslağın yazımı/eleştirel revizyonu, son hâlinin onayı ve çalışmanın tüm yönlerinden hesap verebilirlik kriterlerinin DÖRDÜNÜ birden karşılaması",
        dis=[
            "Yalnızca çalışma için mali destek (fon) sağlamış olması",
            "Yalnızca bölüm başkanı veya klinik şefi olması",
            "Dört kriterden herhangi birini karşılaması yeterlidir",
            "Yalnızca hastaların rutin takibini yapmış veya İngilizce dil düzeltmesi yapmış olması",
        ],
        expl="ICMJE'ye göre yazarlık için 4 kriterin TAMAMI zorunludur. Yalnızca fon sağlamak, idari yöneticilik yapmak veya rutin teknik destek sunmak yazarlık hakkı doğurmaz; bu kişiler 'Teşekkür (Acknowledgments)' bölümünde anılır.",
        src=S_ICMJE,
    ),
    dict(
        dept=A, topic="30. Yazar Seçimi, Başlık ve Özet",
        stem="Bilimsel bir makalenin 'Başlık' ve 'Özet (Abstract)' bölümleriyle ilgili aşağıdaki ifadelerden hangisi doğrudur?",
        correct="Özet kendi başına anlaşılır olmalı, genellikle kaynak/tablo/şekil içermemeli ve makalenin amaç, yöntem, temel bulgular ve sonucunu kısaca sunmalıdır.",
        dis=[
            "Başlıkta mümkün olduğunca çok kısaltma ve teknik jargon kullanılmalıdır.",
            "Özet bölümünde çalışmada yer almayan yeni yorumlara yer verilebilir.",
            "Özet makalenin en uzun bölümü olmalı ve en az 1000 kelime içermelidir.",
            "Başlık okuyucuda merak uyandırmak için belirsiz ve mecazi ifadelerle yazılmalıdır.",
        ],
        expl="İyi bir başlık kısa, açık, bilgilendirici ve kısaltmasız olmalıdır. Özet (genellikle 150–300 kelime) bağımsız okunabilir olmalı, kaynak/tablo atfı ve metinde olmayan bilgi içermemelidir.",
        src=S_DAY,
    ),

    # ==================== TIP ETİĞİ VE LABORATUVAR ETİĞİ (18) ====================
    # Konu 31: Tıp Etiğinin Temel İlkeleri (4)
    dict(
        dept=E, topic="31. Tıp Etiğinin Temel İlkeleri",
        stem="Beauchamp ve Childress tarafından tanımlanan biyomedikal etiğin dört temel ilkesi aşağıdakilerden hangisinde doğru verilmiştir?",
        correct="Özerkliğe saygı, Yarar sağlama, Zarar vermeme, Adalet",
        dis=[
            "Paternalizm, Gizlilik, Sadakat, Verimlilik",
            "Özerkliğe saygı, Paternalizm, Zarar vermeme, Kâr maksimizasyonu",
            "Yarar sağlama, Gizlilik, İtaat, Adalet",
            "Doğruluk, Paternalizm, Zarar vermeme, Eşitlik",
        ],
        expl="Beauchamp ve Childress'in dört temel biyomedikal etik ilkesi: Özerkliğe saygı (Autonomy), Yarar sağlama (Beneficence), Zarar vermeme (Non-maleficence — primum non nocere) ve Adalet (Justice).",
        src=S_BC,
    ),
    dict(
        dept=E, topic="31. Tıp Etiğinin Temel İlkeleri",
        stem="Karar verme yetisine sahip, bilinci açık yetişkin bir hasta, olası risk ve yararları ayrıntılı biçimde anlatılmasına rağmen önerilen kan transfüzyonunu reddediyor. Hekimin bu karara saygı duyması öncelikle hangi temel etik ilkenin gereğidir?",
        correct="Özerkliğe saygı (Autonomy)",
        dis=[
            "Paternalizm",
            "Adalet",
            "Yararcılık (Utilitarianism)",
            "Bilimsel özgürlük",
        ],
        expl="Aydınlatılmış ve karar verme ehliyetine sahip bireyin kendi bedeni ve tedavisi hakkında özgürce karar verebilmesi (tedaviyi kabul veya reddetme hakkı) özerkliğe saygı ilkesinin doğrudan yansımasıdır.",
        src=S_BC,
    ),
    dict(
        dept=E, topic="31. Tıp Etiğinin Temel İlkeleri",
        stem="Sınırlı sayıdaki yoğun bakım yatağı veya organ nakli sırasının hastalar arasında ayrımcılık yapılmaksızın, şeffaf ve tıbbi gereksinim ölçütlerine göre paylaştırılması hangi etik ilkeyle doğrudan ilişkilidir?",
        correct="Adalet (Justice)",
        dis=[
            "Zarar vermeme",
            "Özerkliğe saygı",
            "Sır saklama",
            "Aydınlatılmış onam",
        ],
        expl="Adalet (özellikle dağıtıcı adalet) sağlık kaynaklarının, yarar ve yüklerin toplumda hakkaniyetli, ayrımcılıksız ve tıbbi önceliklere göre paylaştırılmasını gerektirir.",
        src=S_BC,
    ),
    dict(
        dept=E, topic="31. Tıp Etiğinin Temel İlkeleri",
        stem="Hekimin tıbbi bir girişimde bulunmadan önce 'primum non nocere' (önce zarar verme) anlayışıyla gereksiz ve riskli uygulamalardan kaçınması hangi ilkeyi ifade eder?",
        correct="Zarar vermeme (Non-maleficence)",
        dis=[
            "Özerkliğe saygı",
            "Adalet",
            "Paternalizm",
            "Bilimsel meraka öncelik verme",
        ],
        expl="'Primum non nocere' (önce zarar verme) zarar vermeme (non-maleficence) ilkesinin klasik ifadesidir; hekimin kasıtlı veya ihmal sonucu hastaya zarar vermekten kaçınmasını zorunlu kılar.",
        src=S_BC,
    ),
    # Konu 32: Hasta Hak ve Sorumlulukları (5)
    dict(
        dept=E, topic="32. Hasta Hak ve Sorumlulukları",
        stem="Dünya Tabipler Birliği (WMA) tarafından 1981'de kabul edilen ve hasta haklarını uluslararası düzeyde ilk kez kapsamlı biçimde tanımlayan bildirge hangisidir?",
        correct="Lizbon Hasta Hakları Bildirgesi",
        dis=[
            "Helsinki Bildirgesi",
            "Nürnberg Kodu",
            "Belmont Raporu",
            "Cenevre Bildirgesi",
        ],
        expl="WMA Lizbon Bildirgesi (1981, Bali 1995 revizyonu) hasta haklarının uluslararası temel metnidir. Helsinki klinik araştırmalar, Cenevre ise hekimlik andı (modern Hipokrat yemini) ile ilgilidir.",
        src=S_LIZ,
    ),
    dict(
        dept=E, topic="32. Hasta Hak ve Sorumlulukları",
        stem="Aydınlatılmış onamın (informed consent) etik ve hukuki olarak geçerli olabilmesi için bulunması gereken temel unsurlar aşağıdakilerden hangisidir?",
        correct="Yeterli bilgilendirme, hastanın anlaması, karar verme yeterliliği (ehliyet) ve gönüllülük (baskısız rıza)",
        dis=[
            "Yalnızca matbu onam formuna hastanın imzasının alınması",
            "Hekimin tek taraflı kararı ve başhekimin onayı",
            "Bilgilendirme yapılmaksızın yalnızca hasta yakınının imzası",
            "Tıbbi terimlerle dolu standart metnin okunmadan imzalatılması",
        ],
        expl="Aydınlatılmış onam sadece bir imza işlemi değil; anlaşılır bilgilendirme (tanı, seçenekler, risk/yarar, reddetmenin sonuçları), anlama, yeterlilik ve tamamen gönüllü karar verme sürecidir.",
        src=S_LIZ,
    ),
    dict(
        dept=E, topic="32. Hasta Hak ve Sorumlulukları",
        stem="1982 T.C. Anayasası'nın 17. maddesine göre tıbbi zorunluluklar ve kanunda yazılı hâller dışında kişinin vücut bütünlüğüne dokunulamaz ve rızası olmadan hangi uygulamalara tabi tutulamaz?",
        correct="Bilimsel ve tıbbi deneylere",
        dis=[
            "Zorunlu kimlik kontrolüne",
            "Vergi bildirimine",
            "Rutin trafik denetimine",
            "Eğitim sınavlarına",
        ],
        expl="1982 Anayasası Madde 17: 'Tıbbi zorunluluklar ve kanunda yazılı haller dışında, kişinin vücut bütünlüğüne dokunulamaz; rızası olmadan bilimsel ve tıbbi deneylere tabi tutulamaz.'",
        src=S_TTB,
    ),
    dict(
        dept=E, topic="32. Hasta Hak ve Sorumlulukları",
        stem="Hasta Hakları Yönetmeliği'ne göre hastanın 'mahremiyet ve sır saklama' hakkı ile ilgili aşağıdakilerden hangisi doğrudur?",
        correct="Hastanın sağlık bilgileri ölümünden sonra dahi gizli tutulur; ancak hastanın açık rızası veya kanuni zorunluluk (örneğin bildirimi zorunlu bulaşıcı hastalıklar, adli makam kararı) hâlinde paylaşılabilir.",
        dis=[
            "Hasta öldükten sonra sır saklama yükümlülüğü tamamen sona erer.",
            "Hekim, hastanın rızası olmasa da sağlık bilgilerini işverenine verebilir.",
            "Eğitim hastanelerinde hastanın izni olmadan kimliği açık şekilde fotoğrafı yayımlanabilir.",
            "Gizlilik hakkı yalnızca psikiyatri hastaları için geçerlidir.",
        ],
        expl="Sır saklama yükümlülüğü hastanın ölümünden sonra da sürer. İstisnalar hastanın rızası, bildirimi zorunlu bulaşıcı hastalıklar, adli bildirim yükümlülüğü ve üçüncü kişilere yönelik ciddi, önlenebilir zarar tehdididir.",
        src=S_LIZ,
    ),
    dict(
        dept=E, topic="32. Hasta Hak ve Sorumlulukları",
        stem="Aşağıdakilerden hangisi Hasta Hakları Yönetmeliği kapsamında 'hasta sorumlulukları' arasında yer alır?",
        correct="Sağlık durumuyla ilgili doğru ve eksiksiz bilgi vermek, tedavi planına uymak ve sağlık kurumunun kurallarına saygı göstermek",
        dis=[
            "Tedavi için kullanılacak tüm tıbbi cihazların bakımını üstlenmek",
            "Diğer hastaların tıbbi kayıtlarını kontrol etmek",
            "Hekimin önerdiği her müdahaleyi sorgulamadan kabul etmek zorunda olmak",
            "Sağlık çalışanlarının nöbet çizelgesini onaylamak",
        ],
        expl="Hastanın haklarının yanında; şikayetlerini ve kullandığı ilaçları doğru bildirme, randevu ve tedavi planına uyma (uymadığında sonuçlarını üstlenme), kurum kurallarına ve diğer hastaların haklarına saygı gösterme gibi sorumlulukları vardır.",
        src=S_LIZ,
    ),
    # Konu 33: Hasta Hekim İlişkisi (1)
    dict(
        dept=E, topic="33. Hasta-Hekim İlişkisi",
        stem="Hekimin hastanın görüş ve değerlerini dikkate almadan, 'hasta için en iyisini ben bilirim' yaklaşımıyla tek başına karar verdiği geleneksel hasta–hekim ilişkisi modeli hangisidir?",
        correct="Paternalist (babacı) model",
        dis=[
            "Katılımcı (müzakereci / paylaşılan karar) model",
            "Bilgilendirici model",
            "Yorumlayıcı model",
            "Eşitlikçi ortaklık modeli",
        ],
        expl="Paternalist modelde hekim otorite konumundadır ve hastanın özerkliğini geri planda tutarak karar verir. Çağdaş tıp etiği ise hekim bilgisi ile hasta değerlerini birleştiren katılımcı/paylaşılan karar modelini benimser.",
        src=S_BC,
    ),
    # Konu 34: Klinik Araştırma Etiği (3)
    dict(
        dept=E, topic="34. Klinik Araştırma Etiği",
        stem="İnsanlar üzerinde yapılan tıbbi araştırmalarda gönüllülerin haklarını, güvenliğini ve esenliğini bilim ve toplumun çıkarlarının üzerinde tutan uluslararası temel belge hangisidir?",
        correct="WMA Helsinki Bildirgesi",
        dis=[
            "Lizbon Bildirgesi",
            "Alma-Ata Bildirgesi",
            "Ottawa Sözleşmesi",
            "Rio Bildirgesi",
        ],
        expl="Dünya Tabipler Birliği (WMA) Helsinki Bildirgesi (ilk kabul 1964, güncel revizyonlar), insan gönüllüler üzerinde yapılan tıbbi araştırmaların temel etik ilkelerini belirler ve bireyin yararını bilimin çıkarının üstünde tutar.",
        src=S_HEL,
    ),
    dict(
        dept=E, topic="34. Klinik Araştırma Etiği",
        stem="Yeni bir ilacın ilk kez küçük sayıda (genellikle 20–80) sağlıklı gönüllüde (veya onkolojide hastalarda) güvenlilik, tolere edilebilirlik ve farmakokinetik özelliklerini değerlendiren klinik araştırma fazı hangisidir?",
        correct="Faz I",
        dis=[
            "Faz 0",
            "Faz II",
            "Faz III",
            "Faz IV",
        ],
        expl="Faz I: İlk insan çalışması — güvenlilik, doz aralığı, farmakokinetik. Faz II: Küçük hasta grubunda ön etkinlik ve doz belirleme. Faz III: Geniş çok merkezli RKÇ ile etkinlik/güvenlilik doğrulama. Faz IV: Ruhsat sonrası farmakovijilans.",
        src=S_HEL,
    ),
    dict(
        dept=E, topic="34. Klinik Araştırma Etiği",
        stem="1979 tarihli Belmont Raporu, insan araştırmalarında hangi üç temel etik ilkeyi tanımlamıştır?",
        correct="Kişilere saygı, Yarar sağlama, Adalet",
        dis=[
            "Azaltma, İyileştirme, Yerine koyma",
            "Paternalizm, Gizlilik, Sadakat",
            "Hız, Verimlilik, Maliyet etkinliği",
            "Özerklik, Doğruluk, Kâr paylaşımı",
        ],
        expl="Tuskegee sifiliz çalışması sonrası ABD'de yayımlanan Belmont Raporu (1979) üç temel ilke belirler: Kişilere saygı (aydınlatılmış onam + kırılgan grupların korunması), Yarar sağlama (risk–yarar değerlendirmesi) ve Adalet (gönüllü seçiminde hakkaniyet).",
        src=S_BEL,
    ),
    # Konu 35: Etik Kurullar ve Çalışma İlkeleri (2)
    dict(
        dept=E, topic="35. Etik Kurullar ve Çalışma İlkeleri",
        stem="Klinik araştırma etik kurullarının çalışma ilkeleriyle ilgili aşağıdakilerden hangisi YANLIŞTIR?",
        correct="Araştırma başlatılıp veriler toplandıktan sonra geriye dönük (retrospektif) etik kurul onayı alınması standart uygulamadır.",
        dis=[
            "Etik kurul, araştırmacıdan ve destekleyiciden (sponsordan) bağımsız karar alır.",
            "Kurulda hekimlerin yanı sıra hukukçu ve sağlık mesleği mensubu olmayan üye de bulunur.",
            "Çalışma protokolü, bilgilendirilmiş onam formu ve risk–yarar dengesi kurulca değerlendirilir.",
            "Araştırmayla çıkar çatışması olan kurul üyesi oylamaya katılamaz.",
        ],
        expl="Etik kurul onayı araştırmaya BAŞLAMADAN ÖNCE (prospektif olarak) alınmalıdır; geriye dönük (post-hoc) etik kurul onayı verilmez. Bağımsızlık, multidisipliner yapı ve çıkar çatışması bildirimi temel kurallardır.",
        src=S_HEL,
    ),
    dict(
        dept=E, topic="35. Etik Kurullar ve Çalışma İlkeleri",
        stem="Bir klinik araştırmada gönüllü, çalışma başladıktan sonra herhangi bir gerekçe göstermeden araştırmadan ayrılmak isterse nasıl davranılmalıdır?",
        correct="Gönüllünün ayrılma kararına derhâl saygı duyulur ve standart tıbbi bakım hakkı hiçbir şekilde kısıtlanmaz.",
        dis=[
            "Onam formunu imzaladığı için çalışma bitene kadar devam etmek zorundadır.",
            "Ayrılabilmesi için etik kuruldan yazılı izin alması gerekir.",
            "Çalışmadan ayrılırsa hastanedeki rutin tedavisinden de çıkarılır.",
            "Araştırma masraflarını tazmin etmesi şartıyla ayrılabilir.",
        ],
        expl="Nürnberg Kodu ve Helsinki Bildirgesi gereği gönüllü, araştırmanın herhangi bir aşamasında hiçbir yaptırım veya tıbbi bakım kaybı olmaksızın rızasını geri çekip çalışmadan ayrılma hakkına sahiptir.",
        src=S_HEL,
    ),
    # Konu 36: Hayvan Araştırmalarında Temel İlkeler (2)
    dict(
        dept=E, topic="36. Hayvan Araştırmalarında Temel İlkeler",
        stem="Russell ve Burch (1959) tarafından tanımlanan deney hayvanı etiğindeki 3R ilkeleri aşağıdakilerden hangisidir?",
        correct="Replacement (Yerine koyma) – Reduction (Azaltma) – Refinement (İyileştirme/Arıtma)",
        dis=[
            "Research – Review – Reporting",
            "Randomization – Replication – Regression",
            "Respect – Responsibility – Reliability",
            "Registration – Regulation – Reimbursement",
        ],
        expl="3R ilkeleri: Replacement (mümkünse canlı hayvan yerine hücre kültürü/bilgisayar modeli kullanma), Reduction (istatistiksel gücü koruyarak en az sayıda hayvan kullanma) ve Refinement (ağrı, stres ve acıyı en aza indirecek anestezi/analjezi/barınma iyileştirmeleri).",
        src=S_3R,
    ),
    dict(
        dept=E, topic="36. Hayvan Araştırmalarında Temel İlkeler",
        stem="Deney hayvanı kullanılan bir araştırmada hayvanlara işlem sırasında uygun anestezi ve işlem sonrasında analjezi sağlanarak ağrı ve stresin en aza indirilmesi 3R ilkelerinden hangisinin doğrudan uygulamasıdır?",
        correct="Refinement (İyileştirme / Arıtma)",
        dis=[
            "Replacement (Yerine koyma)",
            "Reduction (Azaltma)",
            "Randomizasyon",
            "Replikasyon",
        ],
        expl="Hayvanların maruz kaldığı ağrı, sıkıntı ve stresi azaltan barınma, anestezi, analjezi ve insancıl sonlandırma (ötanazi) uygulamaları Refinement (İyileştirme) ilkesinin kapsamındadır.",
        src=S_3R,
    ),
    # Konu 37: İn Vitro – İn Vivo Çalışmalar (1)
    dict(
        dept=E, topic="37. İn Vitro – İn Vivo Çalışmalar",
        stem="İn vitro (hücre kültürü/tüp ortamı) ve in vivo (canlı organizma) çalışmalarının karşılaştırılmasıyla ilgili aşağıdakilerden hangisi doğrudur?",
        correct="İn vitro çalışmalar ortam koşullarını yüksek hassasiyetle kontrol etmeye olanak tanır ancak canlı organizmadaki sistemik metabolizma ve immün etkileşimleri tam olarak yansıtamaz.",
        dis=[
            "İn vitro çalışmalar her zaman klinik Faz III çalışmalarının yerini alır.",
            "İn vivo çalışmalar canlı organizma kullanılmadan yalnızca bilgisayar simülasyonuyla yapılır.",
            "İn vitro çalışmalarda biyolojik değişkenlik in vivo çalışmalardan çok daha yüksektir.",
            "İlaç geliştirmede önce insan klinik çalışmaları, en son in vitro çalışmalar yapılır.",
        ],
        expl="İn vitro çalışmalar (hücre/doku kültürü) kontrollü, hızlı ve ucuzdur (3R'de Replacement'a katkı sağlar), fakat sistemik farmakokinetik ve organ etkileşimlerini tam modelleyemez; bu nedenle preklinik süreçte in vitro → in vivo (hayvan) → klinik (insan) sırası izlenir.",
        src=S_3R,
    ),
]
