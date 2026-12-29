# -*- coding: utf-8 -*-
"""Etik ve Tıbbi Araştırma Teknikleri – Deneme Sınavı 2 (80 soru)"""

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
        stem="Aşağıdaki değişkenlerden hangisi 'kesikli nicel (sayısal)' bir değişkendir?",
        correct="Bir hastanın son 1 yılda acil servise başvuru sayısı",
        dis=[
            "Serum kreatinin düzeyi (mg/dL)",
            "Beden kütle indeksi (kg/m²)",
            "Hastanın ağrı şiddeti (Hafif / Orta / Şiddetli)",
            "Hastanın sigara içme durumu (İçiyor / İçmiyor)",
        ],
        expl="Acil servise başvuru sayısı sayım yoluyla elde edilen tam sayıdır (kesikli nicel). Kreatinin ve BKİ sürekli nicel, ağrı şiddeti ordinal nitel, sigara durumu ise nominal (ikili) nitel değişkendir.",
        src=S_BIYO,
    ),
    dict(
        dept=B, topic="1. Veri Tipleri ve Ölçme Düzeyleri",
        stem="Aralık (Interval) ölçme düzeyi ile Oran (Ratio) ölçme düzeyi arasındaki temel fark aşağıdakilerden hangisidir?",
        correct="Oran ölçeğinde gerçek (mutlak) sıfır noktası vardır; Aralık ölçeğinde sıfır keyfidir ve yokluğu ifade etmez.",
        dis=[
            "Aralık ölçeğinde kategoriler arasında sıralama yoktur.",
            "Oran ölçeği yalnızca nitel (kategorik) veriler için kullanılır.",
            "Aralık ölçeğinde toplama ve çıkarma işlemleri yapılamaz.",
            "Oran ölçeğinde ölçüm aralıkları eşit değildir.",
        ],
        expl="Hem Aralık hem Oran ölçeğinde birimler arası aralıklar eşittir; fark gerçek sıfırın varlığıdır. Örneğin 0 °C (Aralık) ısının yokluğu değildir, oysa 0 mg/dL glukoz veya 0 kg (Oran) gerçek yokluğu gösterir ve oranlama yapılabilir.",
        src=S_PAG,
    ),
    # Konu 2: Sıklık Dağılımları ve Grafikler (4)
    dict(
        dept=B, topic="2. Sıklık Dağılımları ve Grafikler",
        stem="Bir ilde 2015–2025 yılları arasındaki yıllık kızamık vaka sayılarının zamana bağlı değişimini (eğilimini) göstermek için en uygun grafik hangisidir?",
        correct="Çizgi (Line) grafiği",
        dis=[
            "Pasta (Pie) grafiği",
            "Serpilme (Scatter) diyagramı",
            "Kutu-bıyık (Box-plot) grafiği",
            "Histogram",
        ],
        expl="Zaman serilerinde (aylara veya yıllara göre vaka sayısı, mortalite hızı vb.) eğilimi göstermek için yatay eksende zamanın yer aldığı çizgi (line) grafiği en uygundur.",
        src=S_BIYO,
    ),
    dict(
        dept=B, topic="2. Sıklık Dağılımları ve Grafikler",
        stem="Bir sıklık tablosunda her sınıfın frekansının, kendisinden önceki sınıfların frekanslarıyla toplanarak gösterilmesine ne ad verilir?",
        correct="Birikimli (Kümülatif) sıklık",
        dis=[
            "Göreli (Bağıl) sıklık",
            "Sınıf orta noktası",
            "Sınıf genişliği",
            "Değişim katsayısı",
        ],
        expl="Birikimli (kümülatif) sıklık, belirli bir değere kadar olan gözlemlerin toplam sayısını (veya yüzdesini) verir; medyan ve çeyrekliklerin konumunu bulmada kullanılır.",
        src=S_PAG,
    ),
    dict(
        dept=B, topic="2. Sıklık Dağılımları ve Grafikler",
        stem="Histogramda sınıf aralıklarının orta noktalarının düz çizgilerle birleştirilmesiyle elde edilen grafik aşağıdakilerden hangisidir?",
        correct="Frekans poligonu (Sıklık çokgeni)",
        dis=[
            "Pasta grafiği",
            "Serpilme diyagramı",
            "Gövde-yaprak grafiği",
            "Pareto grafiği",
        ],
        expl="Frekans poligonu, histogramdaki her sütunun üst orta noktalarının çizgilerle birleştirilmesiyle oluşur ve birden fazla dağılımı aynı eksende üst üste karşılaştırmayı kolaylaştırır.",
        src=S_BIYO,
    ),
    dict(
        dept=B, topic="2. Sıklık Dağılımları ve Grafikler",
        stem="Bir kutu-bıyık (box-plot) grafiğinde medyan çizgisi kutunun alt kenarına (Q1'e) çok yakın ve üst bıyık alt bıyıktan belirgin biçimde daha uzunsa dağılımın şekli hakkında ne söylenir?",
        correct="Sağa (pozitif) çarpıktır.",
        dis=[
            "Sola (negatif) çarpıktır.",
            "Tam simetriktir.",
            "İki tepelidir (bimodal).",
            "Aykırı değer içermediği kesindir.",
        ],
        expl="Medyanın Q1'e yakın olması ve üst (sağ) kuyruğun/bıyığın uzun olması verilerin büyük değerlere doğru uzandığını, yani dağılımın sağa (pozitif) çarpık olduğunu gösterir.",
        src=S_PAG,
    ),
    # Konu 3: Merkezi Eğilim ve Konum Ölçüleri (5)
    dict(
        dept=B, topic="3. Merkezi Eğilim ve Konum Ölçüleri",
        stem="Altı hastanın serum ürik asit değerleri (mg/dL) küçükten büyüğe 4,0 – 5,0 – 5,4 – 6,6 – 7,0 – 8,0 olarak ölçülmüştür. Bu veri setinin ortancası (medyan) ve aritmetik ortalaması sırasıyla nedir?",
        correct="Medyan = 6,0; Ortalama = 6,0",
        dis=[
            "Medyan = 5,4; Ortalama = 6,0",
            "Medyan = 6,6; Ortalama = 6,0",
            "Medyan = 6,0; Ortalama = 6,2",
            "Medyan = 5,8; Ortalama = 5,8",
        ],
        expl="Çift sayıda (n=6) sıralı veride medyan ortadaki iki değerin (3. ve 4. değer) ortalamasıdır: (5,4 + 6,6) / 2 = 6,0. Toplam = 36,0; Ortalama = 36,0 / 6 = 6,0.",
        src=S_BIYO,
    ),
    dict(
        dept=B, topic="3. Merkezi Eğilim ve Konum Ölçüleri",
        stem="Nominal (adlandırma) düzeyde ölçülmüş bir değişken için (örneğin hastaların başvurduğu poliklinik türü) hesaplanabilecek tek merkezi eğilim ölçüsü hangisidir?",
        correct="Tepedeğer (Mod)",
        dis=[
            "Aritmetik ortalama",
            "Ortanca (Medyan)",
            "Geometrik ortalama",
            "Harmonik ortalama",
        ],
        expl="Nominal verilerde büyüklük sırası veya sayısal değer olmadığından ortalama ve medyan hesaplanamaz; yalnızca en sık gözlenen kategori olan Mod (tepedeğer) belirlenebilir.",
        src=S_BIYO,
    ),
    dict(
        dept=B, topic="3. Merkezi Eğilim ve Konum Ölçüleri",
        stem="Sola çarpık (negatif çarpık) bir dağılımda aritmetik ortalama, medyan ve mod arasındaki beklenen ilişki hangisidir?",
        correct="Ortalama < Medyan < Mod",
        dis=[
            "Ortalama > Medyan > Mod",
            "Ortalama = Medyan = Mod",
            "Mod < Ortalama < Medyan",
            "Medyan < Ortalama < Mod",
        ],
        expl="Sola çarpık dağılımlarda sol kuyruktaki küçük değerler aritmetik ortalamayı sola (aşağı) çeker; dolayısıyla Ortalama < Medyan < Mod ilişkisi ortaya çıkar.",
        src=S_PAG,
    ),
    dict(
        dept=B, topic="3. Merkezi Eğilim ve Konum Ölçüleri",
        stem="Bir veri setinde gözlemlerin %75'inin altında, %25'inin üstünde kaldığı değer hangi konum ölçüsüdür?",
        correct="3. çeyreklik (Q3 / P75)",
        dis=[
            "1. çeyreklik (Q1 / P25)",
            "Ortanca (Q2 / P50)",
            "Çeyrekler arası genişlik (IQR)",
            "90. yüzdelik (P90)",
        ],
        expl="3. çeyreklik (Q3 = P75), sıralanmış verilerin %75'ini solunda (altında), %25'ini sağında (üstünde) bırakan değerdir.",
        src=S_BIYO,
    ),
    dict(
        dept=B, topic="3. Merkezi Eğilim ve Konum Ölçüleri",
        stem="Bir bebek büyüme eğrisinde çocuğun boyunun 10. persentilde (P10) yer alması ne anlama gelir?",
        correct="Aynı yaş ve cinsiyetteki sağlıklı çocukların yaklaşık %10'u bu çocuktan daha kısa veya eşit, %90'ı ise daha uzundur.",
        dis=[
            "Çocuğun boyu ortalamanın 10 standart sapma altındadır.",
            "Çocuk aynı yaştaki çocukların %90'ından daha uzundur.",
            "Çocuğun boyu kesin olarak patolojik cücelik sınırındadır.",
            "Çocuğun büyüme hızı yılda %10 artmaktadır.",
        ],
        expl="Persentil (yüzdelik), referans popülasyonda o değerin altında kalan bireylerin yüzdesini ifade eder; P10, çocukların %10'unun bu değer ve altında, %90'ının üstünde olduğunu gösterir.",
        src=S_PAG,
    ),
    # Konu 4: Yaygınlık Ölçüleri (3)
    dict(
        dept=B, topic="4. Yaygınlık Ölçüleri",
        stem="Bir örneklemde Q1 = 18, Medyan = 24 ve Q3 = 32 olarak hesaplanmıştır. Bu dağılımın çeyrekler arası genişliği (IQR) kaçtır?",
        correct="14",
        dis=[
            "6",
            "8",
            "25",
            "50",
        ],
        expl="Çeyrekler arası genişlik (Interquartile Range) IQR = Q3 − Q1 = 32 − 18 = 14 olarak hesaplanır ve verilerin ortadaki %50'sinin yayılımını gösterir.",
        src=S_BIYO,
    ),
    dict(
        dept=B, topic="4. Yaygınlık Ölçüleri",
        stem="Standart sapma (SS) ve ortalamanın standart hatası (SH) arasındaki farkla ilgili aşağıdakilerden hangisi doğrudur?",
        correct="Standart sapma bireysel gözlemlerin ortalama etrafındaki yayılımını; standart hata ise örneklem ortalamasının evren ortalamasını tahmin etmedeki kesinliğini gösterir.",
        dis=[
            "Örneklem büyüklüğü (n) arttıkça standart sapma sıfıra yaklaşır.",
            "Standart hata her zaman standart sapmadan büyüktür (n > 1 iken).",
            "Standart sapma örneklem büyüklüğünün kareköküne bölünerek varyans elde edilir.",
            "İki kavram eş anlamlıdır ve birbirinin yerine kullanılabilir.",
        ],
        expl="SS (s) verideki bireysel biyolojik değişkenliği ölçer ve n arttıkça evren σ'sına yaklaşır. SH (s / √n) ise örneklem ortalamasının örnekleme değişkenliğini gösterir ve n arttıkça küçülür (n > 1 iken SH < SS).",
        src=S_BIYO,
    ),
    dict(
        dept=B, topic="4. Yaygınlık Ölçüleri",
        stem="Bir veri setinin varyansı s² = 36 (mg/dL)² olarak hesaplanmıştır. Bu veri setinin standart sapması kaç mg/dL'dir?",
        correct="6",
        dis=[
            "18",
            "36",
            "1296",
            "3",
        ],
        expl="Standart sapma, varyansın pozitif kareköküdür: s = √s² = √36 = 6 mg/dL. Bu sayede standart sapma orijinal veriyle aynı birime sahip olur.",
        src=S_PAG,
    ),
    # Konu 5: Popülasyon ve Örneklem Çeşitleri (2)
    dict(
        dept=B, topic="5. Popülasyon ve Örneklem Çeşitleri",
        stem="Bir hastanede 1'den 2.000'e kadar numaralandırılmış hasta dosyalarından ilk dosya 1–20 arasından rastgele (örneğin 7) seçiliyor ve ardından her 20. dosya (7, 27, 47, ...) örnekleme alınıyor. Bu örnekleme yöntemi hangisidir?",
        correct="Sistematik rastgele örnekleme",
        dis=[
            "Tabakalı örnekleme",
            "Küme örnekleme",
            "Kota örnekleme",
            "Kartopu örnekleme",
        ],
        expl="K = N / n aralığı (burada 20) belirlenip ilk birim 1..K arasından rastgele seçildikten sonra her K. birimin alınması sistematik örneklemedir.",
        src=S_GOR,
    ),
    dict(
        dept=B, topic="5. Popülasyon ve Örneklem Çeşitleri",
        stem="Geniş bir coğrafi bölgedeki tüm ilkokul öğrencilerinin listesine ulaşmak zor olduğu için önce rastgele 15 okul seçilip bu okullardaki tüm öğrenciler araştırmaya dahil ediliyor. Bu yöntem hangisidir?",
        correct="Küme (Cluster) örnekleme",
        dis=[
            "Tabakalı örnekleme",
            "Basit rastgele örnekleme",
            "Sistematik örnekleme",
            "Amaçlı örnekleme",
        ],
        expl="Bireyler yerine doğal grupların/kümelerin (okullar, mahalleler, aile hekimliği birimleri) rastgele seçilip seçilen kümelerdeki bireylerin incelenmesi küme (cluster) örneklemedir.",
        src=S_BIYO,
    ),
    # Konu 6: Kuramsal Dağılımlar (Normallik) ve Oran Testleri (1)
    dict(
        dept=B, topic="6. Kuramsal Dağılımlar ve Normallik",
        stem="Bir sürekli değişkenin normal dağılıma uyup uymadığını istatistiksel olarak sınamak için (özellikle n < 50 olduğunda) en sık tercih edilen normallik testi hangisidir?",
        correct="Shapiro-Wilk testi",
        dis=[
            "Levene testi",
            "Pearson ki-kare testi",
            "Mann-Whitney U testi",
            "Tukey HSD testi",
        ],
        expl="Shapiro-Wilk (küçük/orta örneklemlerde yüksek güçlü) ve Kolmogorov-Smirnov (büyük örneklemlerde) normallik testleridir; p > 0,05 ise normal dağılım varsayımı sağlanır. Levene testi varyans homojenliğini sınar.",
        src=S_BIYO,
    ),
    # Konu 7: Hipotezler, Hata Tipleri, Alfa, p Değeri, Güven Sınırları (5)
    dict(
        dept=B, topic="7. Hipotezler, Hata Tipleri ve p Değeri",
        stem="Gerçekte yeni ilaç standart tedaviden daha etkili olduğu (H0 yanlış olduğu) hâlde, örneklem sayısının yetersizliği nedeniyle istatistiksel fark bulunamaması ve H0'ın reddedilememesi hangi hatadır?",
        correct="Tip II hata (β hatası)",
        dis=[
            "Tip I hata (α hatası)",
            "Testin gücü (1 − β)",
            "Güven aralığı hatası",
            "Seçim yanlılığı",
        ],
        expl="Yanlış olan H0'ı reddedememek (gerçek bir farkı kaçırmak / yalancı negatiflik) Tip II (β) hatasıdır; en sık nedeni yetersiz örneklem büyüklüğüdür.",
        src=S_BIYO,
    ),
    dict(
        dept=B, topic="7. Hipotezler, Hata Tipleri ve p Değeri",
        stem="Bir klinik çalışmada iki tedavi karşılaştırılıyor ve testin gücü (power) %80 olarak planlanıyor. Bu çalışmada kabul edilen Tip II hata (β) olasılığı kaçtır?",
        correct="0,20 (%20)",
        dis=[
            "0,05 (%5)",
            "0,80 (%80)",
            "0,95 (%95)",
            "0,10 (%10)",
        ],
        expl="Güç = 1 − β = 0,80 olduğundan β = 1 − 0,80 = 0,20 (%20) olarak bulunur.",
        src=S_PAG,
    ),
    dict(
        dept=B, topic="7. Hipotezler, Hata Tipleri ve p Değeri",
        stem="Bir vaka-kontrol çalışmasında sigara ile mesane kanseri arasındaki Odds Ratio (OR) = 2,40 (%95 GA: 1,55–3,72) bulunmuştur. Bu sonuca göre aşağıdakilerden hangisi doğrudur?",
        correct="%95 güven aralığı 1 değerini içermediğinden ilişki α = 0,05 düzeyinde istatistiksel olarak anlamlıdır.",
        dis=[
            "%95 güven aralığı 0 değerini içermediğinden ilişki anlamsızdır.",
            "OR > 1 olduğu için her zaman p > 0,05'tir.",
            "Sigaranın koruyucu etkisi olduğu kanıtlanmıştır.",
            "Güven aralığı 2 değerini içerdiğinden H0 kabul edilir.",
        ],
        expl="OR ve RR gibi oran ölçütlerinde etkisizlik değeri 1'dir. %95 GA (1,55–3,72) 1'i kapsamadığı ve tamamen 1'in üzerinde kaldığı için istatistiksel olarak anlamlı pozitif bir risk artışı vardır (p < 0,05).",
        src=S_GOR,
    ),
    dict(
        dept=B, topic="7. Hipotezler, Hata Tipleri ve p Değeri",
        stem="Çok büyük bir örneklemde (n = 50.000) yeni bir antihipertansif ilaç sistolik kan basıncını ortalama 0,8 mmHg düşürüyor ve p = 0,0001 bulunuyor. Bu durum en iyi nasıl yorumlanır?",
        correct="İstatistiksel olarak anlamlıdır ancak klinik olarak anlamlı (pratikte önemli) değildir.",
        dis=[
            "Hem istatistiksel hem de klinik olarak çok güçlü bir etki vardır.",
            "İstatistiksel olarak anlamsızdır çünkü fark 1 mmHg'dan küçüktür.",
            "Örneklem büyük olduğu için Tip I hata kesinlikle oluşmuştur.",
            "p = 0,0001 olduğu için ilacın tüm hastalara hemen verilmesi zorunludur.",
        ],
        expl="İstatistiksel anlamlılık (p değeri) örneklem büyüklüğüne çok duyarlıdır; çok büyük n değerlerinde klinik açıdan önemsiz (0,8 mmHg) farklar bile p < 0,001 çıkabilir. Klinik anlamlılık etki büyüklüğü ve güven aralığıyla değerlendirilir.",
        src=S_BIYO,
    ),
    dict(
        dept=B, topic="7. Hipotezler, Hata Tipleri ve p Değeri",
        stem="Örneklem büyüklüğü (n) 4 katına çıkarıldığında, diğer tüm koşullar sabit kalmak şartıyla ortalama için hesaplanan %95 güven aralığının genişliği nasıl değişir?",
        correct="Yarıya iner (daralır).",
        dis=[
            "İki katına çıkar (genişler).",
            "Dörtte birine iner.",
            "Değişmez.",
            "Dört katına çıkar.",
        ],
        expl="Güven aralığı genişliği standart hata (s / √n) ile doğru orantılıdır. n 4 katına çıktığında √n = 2 katına çıkar, böylece standart hata ve güven aralığı genişliği yarıya iner (tahmin kesinliği artar).",
        src=S_PAG,
    ),
    # Konu 8: İki Bağımsız Grup Karşılaştırması (2)
    dict(
        dept=B, topic="8. İki Bağımsız Grup Karşılaştırması",
        stem="İki bağımsız grupta ölçülen serum kolesterol düzeyleri her iki grupta da normal dağılıma uyuyor, ancak Levene testi p = 0,012 ile varyansların eşit olmadığını gösteriyor. Hangi test tercih edilmelidir?",
        correct="Welch t testi (varyans eşitliği varsaymayan t testi)",
        dis=[
            "Eşleştirilmiş (Paired) t testi",
            "Wilcoxon işaretli sıralar testi",
            "Tek yönlü ANOVA",
            "McNemar testi",
        ],
        expl="İki bağımsız grupta veriler normal dağılıyor fakat varyans homojenliği bozulmuşsa (Levene p < 0,05) serbestlik derecesini düzelten Welch t testi kullanılır.",
        src=S_BIYO,
    ),
    dict(
        dept=B, topic="8. İki Bağımsız Grup Karşılaştırması",
        stem="Mann-Whitney U testi için aşağıdaki ifadelerden hangisi doğrudur?",
        correct="Sıra (rank) değerlerine dayalı parametrik olmayan bir testtir ve iki bağımsız grubu karşılaştırmak için kullanılır.",
        dis=[
            "Verilerin mutlaka normal dağılıma uymasını gerektirir.",
            "Aynı bireylerden alınan önce–sonra ölçümlerini karşılaştırır.",
            "Üç veya daha fazla bağımsız grubu aynı anda karşılaştırır.",
            "Yalnızca nominal (adlandırma) düzeyindeki verilerde kullanılır.",
        ],
        expl="Mann-Whitney U (Wilcoxon sıra toplamı) testi, iki bağımsız gruptaki ordinal veya normal dağılmayan sürekli verileri sıralamalar üzerinden karşılaştıran non-parametrik testtir.",
        src=S_PAG,
    ),
    # Konu 9: İki Bağımlı Grup Karşılaştırması (2)
    dict(
        dept=B, topic="9. İki Bağımlı Grup Karşılaştırması",
        stem="Aynı 40 hastaya aynı anda hem sağ koldan hem sol koldan kan basıncı ölçümü yapılıyor. Ölçüm farkları normal dağılıma uyduğuna göre iki kol arasında sistolik basınç farkı olup olmadığını sınamak için hangi test kullanılır?",
        correct="Eşleştirilmiş (Bağımlı) t testi",
        dis=[
            "Bağımsız örneklemlerde Student-t testi",
            "Mann-Whitney U testi",
            "Kruskal-Wallis testi",
            "Pearson ki-kare testi",
        ],
        expl="Aynı hastanın sağ ve sol kolundan alınan ölçümler birbirine bağımlı (eşleştirilmiş) verilerdir; farklar normal dağıldığı için eşleştirilmiş (paired) t testi uygulanır.",
        src=S_BIYO,
    ),
    dict(
        dept=B, topic="9. İki Bağımlı Grup Karşılaştırması",
        stem="Aynı 60 hastada yeni bir tarama testinin tedavi öncesi ve tedavi sonrası 'Pozitif / Negatif' (ikili kategorik) sonuçlarının değişimini karşılaştırmak için hangi test kullanılır?",
        correct="McNemar testi",
        dis=[
            "Pearson ki-kare testi",
            "Eşleştirilmiş t testi",
            "Mann-Whitney U testi",
            "Tek yönlü ANOVA",
        ],
        expl="İki bağımlı (eşleştirilmiş / önce–sonra) grupta ikili kategorik (var/yok, pozitif/negatif) oranların karşılaştırılması için McNemar testi kullanılır.",
        src=S_PAG,
    ),
    # Konu 10: Üç ve Daha Fazla Grup Karşılaştırması (4)
    dict(
        dept=B, topic="10. Üç ve Daha Fazla Grup Karşılaştırması",
        stem="Üç veya daha fazla grubu karşılaştırırken tek yönlü ANOVA yerine çok sayıda ikili Student-t testi yapılmasının temel sakıncası nedir?",
        correct="Aile boyu Tip I hata (α) olasılığının şişmesi (yalancı pozitiflik artışı)",
        dis=[
            "Hesaplamanın mümkün olmaması",
            "Tip II hata olasılığının %100'e çıkması",
            "Standart sapmanın sıfıra düşmesi",
            "Örneklem büyüklüğünün azalması",
        ],
        expl="Her ikili karşılaştırmada α = 0,05 hata riski alındığında, k grup için yapılan çoklu t testleri toplam Tip I hata olasılığını 1 − (1 − α)^m düzeyine şişirir; ANOVA bunu kontrol altında tutar.",
        src=S_BIYO,
    ),
    dict(
        dept=B, topic="10. Üç ve Daha Fazla Grup Karşılaştırması",
        stem="Tek yönlü ANOVA'da hesaplanan F istatistiği aşağıdakilerden hangisinin oranıdır?",
        correct="Gruplar arası varyans (kareler ortalaması) / Grup içi varyans (hata kareler ortalaması)",
        dis=[
            "Grup içi varyans / Gruplar arası varyans",
            "Ortalama / Standart sapma",
            "Standart hata / Örneklem büyüklüğü",
            "Gözlenen frekans / Beklenen frekans",
        ],
        expl="ANOVA F oranı = MS_gruplar_arası / MS_grup_içi. Gruplar arası fark grup içi rastgele değişkenlikten belirgin biçimde büyükse F büyür ve p küçülür.",
        src=S_PAG,
    ),
    dict(
        dept=B, topic="10. Üç ve Daha Fazla Grup Karşılaştırması",
        stem="Aynı 25 hastada ilaç başlanmadan önce, 1. ayda ve 3. ayda ölçülen karaciğer enzim (ALT) düzeyleri normal dağılıma uymamaktadır. Bu üç tekrarlı ölçümü karşılaştırmak için en uygun test hangisidir?",
        correct="Friedman testi",
        dis=[
            "Kruskal-Wallis testi",
            "Tek yönlü ANOVA",
            "Wilcoxon işaretli sıralar testi",
            "Mann-Whitney U testi",
        ],
        expl="Üç veya daha fazla BAĞIMLI (tekrarlı) ölçümde normal dağılım yoksa Friedman testi kullanılır (parametrik karşılığı Tekrarlı Ölçümlerde ANOVA'dır). Kruskal-Wallis ise 3+ BAĞIMSIZ grup içindir.",
        src=S_BIYO,
    ),
    dict(
        dept=B, topic="10. Üç ve Daha Fazla Grup Karşılaştırması",
        stem="Kruskal-Wallis testi sonucunda p = 0,002 bulunarak 4 bağımsız grup arasında anlamlı fark saptanmıştır. Hangi grupların birbirinden farklı olduğunu bulmak için ne yapılmalıdır?",
        correct="Dunn-Bonferroni (veya Bonferroni düzeltmeli ikili Mann-Whitney U) post-hoc testi uygulanır.",
        dis=[
            "Tukey HSD testi uygulanır.",
            "Tek yönlü ANOVA ile yeniden analiz yapılır.",
            "Levene testi ile ikili gruplar seçilir.",
            "Ek bir teste gerek yoktur, tüm gruplar birbirinden farklıdır.",
        ],
        expl="Kruskal-Wallis anlamlı çıktığında non-parametrik post-hoc olarak Dunn-Bonferroni (veya Bonferroni düzeltmeli ikili Mann-Whitney U) testi ile farklılık yaratan ikililer belirlenir.",
        src=S_PAG,
    ),
    # Konu 11: Kategorik Veri Analizleri (2)
    dict(
        dept=B, topic="11. Kategorik Veri Analizleri",
        stem="3×4 boyutundaki bir çapraz tabloda (3 eğitim düzeyi × 4 sigara içme kategorisi) Pearson ki-kare testinin serbestlik derecesi (sd) kaçtır?",
        correct="6",
        dis=[
            "12",
            "7",
            "11",
            "4",
        ],
        expl="Ki-kare bağımsızlık testinde serbestlik derecesi sd = (satır sayısı − 1) × (sütun sayısı − 1) = (3 − 1) × (4 − 1) = 2 × 3 = 6'dır.",
        src=S_BIYO,
    ),
    dict(
        dept=B, topic="11. Kategorik Veri Analizleri",
        stem="Bir tanı testinin duyarlılığı (sensitivite) ve özgüllüğü (spesifite) sabit kalmak koşuluyla, testin uygulandığı toplumda hastalığın PREVALANSI artarsa pozitif öngörü değeri (PPV) ve negatif öngörü değeri (NPV) nasıl değişir?",
        correct="PPV artar, NPV azalır.",
        dis=[
            "PPV azalır, NPV artar.",
            "Hem PPV hem NPV artar.",
            "İkisi de değişmez.",
            "Duyarlılık artar, özgüllük azalır.",
        ],
        expl="Duyarlılık ve özgüllük testin içsel özellikleridir ve prevalanstan etkilenmez; ancak öngörü değerleri prevalansa bağlıdır: prevalans arttıkça PPV yükselir, NPV düşer.",
        src=S_GOR,
    ),
    # Konu 12: Korelasyon (1)
    dict(
        dept=B, topic="12. Korelasyon",
        stem="İki değişkenden en az biri ordinal (sıralı) düzeyde veya normal dağılıma uymayan sürekli bir değişkense, aralarındaki monotonik ilişkiyi değerlendirmek için hangi korelasyon katsayısı kullanılır?",
        correct="Spearman sıra (rho) korelasyon katsayısı",
        dis=[
            "Pearson momentler çarpımı korelasyon katsayısı",
            "Ki-kare katsayısı",
            "Determinasyon katsayısı (R²)",
            "ANOVA F katsayısı",
        ],
        expl="Normal dağılıma uyan iki sürekli değişkenin doğrusal ilişkisi için Pearson r; normal dağılmayan sürekli veya ordinal veriler için non-parametrik Spearman rho (veya Kendall tau) kullanılır.",
        src=S_BIYO,
    ),
    # Konu 13: Regresyon (2)
    dict(
        dept=B, topic="13. Regresyon",
        stem="Korelasyon analizi ile basit doğrusal regresyon analizi arasındaki temel fark aşağıdakilerden hangisidir?",
        correct="Korelasyon iki değişken arasındaki ilişkinin yönünü ve gücünü simetrik olarak ölçer; regresyon ise bağımsız değişkenden (X) bağımlı değişkeni (Y) tahmin eden bir denklem kurar.",
        dis=[
            "Korelasyon yalnızca kategorik verilerde, regresyon yalnızca nominal verilerde kullanılır.",
            "Korelasyonda bağımlı ve bağımsız değişkenin yer değiştirmesi r değerini tamamen değiştirir.",
            "Regresyon analizinde R² negatif değerler alabilir.",
            "Korelasyon katsayısı −∞ ile +∞ arasında değişir.",
        ],
        expl="Korelasyon simetriktir (r_XY = r_YX) ve −1 ile +1 arasındadır. Regresyon asimetriktir; X'in Y üzerindeki etkisini Y = a + bX modeliyle nicel olarak tahmin eder.",
        src=S_PAG,
    ),
    dict(
        dept=B, topic="13. Regresyon",
        stem="Bir regresyon analizinde yaş (X) ile sistolik kan basıncı (Y) arasındaki ilişki Y = 95 + 0,6X olarak modellenmiştir. Bu modele göre 50 yaşındaki bir bireyin beklenen sistolik kan basıncı kaç mmHg'dır?",
        correct="125",
        dis=[
            "95",
            "110",
            "145",
            "155",
        ],
        expl="X = 50 yerine konulduğunda Y = 95 + 0,6 × 50 = 95 + 30 = 125 mmHg bulunur.",
        src=S_BIYO,
    ),

    # ==================== HALK SAĞLIĞI VE EPİDEMİYOLOJİ (13) ====================
    # Konu 14: Epidemiyolojinin Tanımı ve Kullanım Alanları (2)
    dict(
        dept=H, topic="14. Epidemiyolojinin Tanımı ve Kullanım Alanları",
        stem="Bir bölgede belirli bir hastalığın her zaman beklenen olağan düzeyde sürekli görülmesine ne ad verilir?",
        correct="Endemi",
        dis=[
            "Epidemi (Salgın)",
            "Pandemi",
            "Sporadik",
            "Eradi̇kasyon",
        ],
        expl="Endemi bir hastalığın belirli bir bölgede sürekli beklenen düzeyde bulunmasıdır. Beklenenin üzerinde ani artış epidemi (salgın), kıtalararası yaygın salgın pandemi, tek tük seyrek vakalar ise sporadik olarak tanımlanır.",
        src=S_GOR,
    ),
    dict(
        dept=H, topic="14. Epidemiyolojinin Tanımı ve Kullanım Alanları",
        stem="1854 Londra kolera salgınında vakaları haritalayarak Broad Street su pompasının salgın kaynağı olduğunu gösteren ve modern epidemiyolojinin kurucusu kabul edilen hekim kimdir?",
        correct="John Snow",
        dis=[
            "Edward Jenner",
            "Louis Pasteur",
            "Robert Koch",
            "Ignaz Semmelweis",
        ],
        expl="John Snow, 1854 Londra kolera salgınında vaka haritalaması ve su şirketleri karşılaştırmasıyla (doğal deney) etkenin su kaynaklı olduğunu kanıtlayarak modern epidemiyolojinin öncüsü olmuştur.",
        src=S_GOR,
    ),
    # Konu 15: Sağlık Düzeyi Ölçütleri (2)
    dict(
        dept=H, topic="15. Sağlık Düzeyi Ölçütleri",
        stem="Bir ülkede yıl içinde 1.000 canlı doğum gerçekleşmiş, aynı yıl içinde 1 yaşını doldurmadan 8 bebek ölmüştür. Bu ülkenin bebek ölüm hızı (BÖH) binde kaçtır?",
        correct="8 (binde 8)",
        dis=[
            "0,8",
            "80",
            "4",
            "16",
        ],
        expl="Bebek ölüm hızı = (Bir yılda 0–364 günlük bebek ölümü / Aynı yıldaki canlı doğum sayısı) × 1.000 = (8 / 1.000) × 1.000 = binde 8. BÖH toplumun sağlık ve sosyoekonomik gelişmişliğinin en hassas göstergelerinden biridir.",
        src=S_GOR,
    ),
    dict(
        dept=H, topic="15. Sağlık Düzeyi Ölçütleri",
        stem="Bir salgın sırasında 200 kişide menenjit gelişmiş ve bu hastalardan 20'si menenjit nedeniyle hayatını kaybetmiştir. Bu ölçüt (20 / 200 = %10) hangi sağlık ölçütüdür?",
        correct="Fatalite hızı (Case Fatality Rate)",
        dis=[
            "Kaba ölüm hızı",
            "İnsidans hızı",
            "Nokta prevalansı",
            "Anne ölüm oranı",
        ],
        expl="Fatalite hızı = (Belirli bir hastalıktan ölenler / Aynı hastalığa yakalananlar) × 100 olup hastalığın öldürücülük şiddetini ölçer.",
        src=S_GOR,
    ),
    # Konu 16: Veri Kaynakları (1)
    dict(
        dept=H, topic="16. Veri Kaynakları",
        stem="Bir toplumda sağlık kurumlarına başvurmayan asemptomatik vakalar nedeniyle yalnızca hastane kayıtlarına bakılarak gerçek hastalık yükünün eksik tahmin edilmesi hangi kavramla açıklanır?",
        correct="Buzdağı (Iceberg) fenomeni",
        dis=[
            "Ekolojik yanılgı",
            "Hawthorne etkisi",
            "Plasebo etkisi",
            "Sağlıklı işçi etkisi",
        ],
        expl="Buzdağı (Iceberg) fenomeni, sağlık kuruluşlarına yansıyan tanı almış vakaların buzdağının yalnızca görünen kısmı olduğunu, toplumda tanı konmamış/subklinik çok daha büyük bir hasta grubunun bulunduğunu ifade eder.",
        src=S_GOR,
    ),
    # Konu 17: Tanımlayıcı Araştırmalar (1)
    dict(
        dept=H, topic="17. Tanımlayıcı Araştırmalar",
        stem="Yeni ortaya çıkan veya çok nadir görülen bir sendromun klinik özelliklerini ilk kez bilim dünyasına duyurup analitik çalışmalar için hipotez üreten tanımlayıcı yayın türü hangisidir?",
        correct="Olgu sunumu / Olgu serisi",
        dis=[
            "Randomize kontrollü çalışma",
            "Meta-analiz",
            "Prospektif kohort çalışması",
            "Çift kör çapraz (crossover) çalışma",
        ],
        expl="Olgu sunumları ve olgu serileri kontrol grubu içermez; yeni hastalıkları, nadir yan etkileri veya beklenmedik klinik tabloları tanımlayarak sonraki analitik araştırmalara hipotez sağlar.",
        src=S_GOR,
    ),
    # Konu 18: Kesitsel Araştırmalar (1)
    dict(
        dept=H, topic="18. Kesitsel Araştırmalar",
        stem="Aşağıdaki araştırma sorularından hangisi bir 'kesitsel araştırma' ile doğrudan yanıtlanabilir?",
        correct="Samsun il merkezinde 18 yaş üstü yetişkinlerde hipertansiyon prevalansı nedir?",
        dis=[
            "Yeni geliştirilen antikoagülan ilaç felç insidansını azaltır mı?",
            "Asbest maruziyeti 20 yıl sonra mezotelyoma insidansını kaç kat artırır?",
            "A aşısı plaseboya göre enfeksiyon riskini % kaç azaltır?",
            "Sigara mı depresyona yol açar, depresyon mu sigaraya başlatır?",
        ],
        expl="Kesitsel araştırmalar belirli bir zaman noktasında toplumda bir hastalığın veya risk faktörünün yaygınlığını (prevalansını) ölçer; sağlık hizmeti planlamasında çok yararlıdır.",
        src=S_GOR,
    ),
    # Konu 19: Vaka-Kontrol Araştırmaları (2)
    dict(
        dept=H, topic="19. Vaka-Kontrol Araştırmaları",
        stem="Konjenital kalp anomalili bebeklerin anneleri, sağlıklı bebeklerin annelerine kıyasla gebelikte kullandıkları ilaçları çok daha ayrıntılı ve farklı şekilde hatırlıyor. Bu durum vaka-kontrol çalışmalarında hangi yanlılığa örnektir?",
        correct="Hatırlama (Recall) yanlılığı",
        dis=[
            "İzlem kaybı (Attrition) yanlılığı",
            "Yayın (Publication) yanlılığı",
            "Lead-time (erken tanı) yanlılığı",
            "Sağlıklı işçi yanlılığı",
        ],
        expl="Vaka-kontrol çalışmalarında maruziyet geriye dönük sorgulandığından, hasta (vaka) grubunun geçmiş maruziyetleri kontrol grubundan farklı hatırlaması hatırlama (recall) yanlılığına (bir bilgi yanlılığı türü) yol açar.",
        src=S_GOR,
    ),
    dict(
        dept=H, topic="19. Vaka-Kontrol Araştırmaları",
        stem="Bir vaka-kontrol çalışmasında hesaplanan Odds Ratio (OR) = 0,40 (%95 GA: 0,25–0,65) olarak bulunmuştur. Bu değer nasıl yorumlanır?",
        correct="İncelenen faktör hastalık riskini azaltan (koruyucu) bir etkenle ilişkilidir.",
        dis=[
            "İncelenen faktör hastalık riskini %40 artırmaktadır.",
            "Faktör ile hastalık arasında ilişki yoktur.",
            "OR 1'den küçük olamayacağından hesaplama hatalıdır.",
            "Güven aralığı 0'ı içermediğinden koruyucu etki anlamsızdır.",
        ],
        expl="OR < 1 (ve %95 GA tamamen 1'in altında) olması incelenen etkenin koruyucu (riski azaltıcı) bir faktör olduğunu gösterir (burada riskte yaklaşık %60 azalma).",
        src=S_GOR,
    ),
    # Konu 20: Kohort Araştırmaları (2)
    dict(
        dept=H, topic="20. Kohort Araştırmaları",
        stem="Uzun süreli prospektif kohort çalışmalarının en önemli pratik dezavantajları aşağıdakilerden hangileridir?<br>I. İzlem kaybı (loss to follow-up) riski<br>II. Yüksek maliyet ve uzun süre gerektirmesi<br>III. Nadir görülen hastalıklar için verimsiz olması<br>IV. İnsidans hızının hesaplanamaması",
        correct="I, II ve III",
        dis=[
            "Yalnız I ve II",
            "I, III ve IV",
            "II, III ve IV",
            "I, II, III ve IV",
        ],
        expl="Prospektif kohortlar pahalıdır, uzun sürer, izlem kaybı riski taşır ve nadir hastalıklarda çok büyük örneklem gerektirir; ancak insidansı doğrudan hesaplayabilmesi en büyük avantajıdır (IV yanlıştır).",
        src=S_GOR,
    ),
    dict(
        dept=H, topic="20. Kohort Araştırmaları",
        stem="Maruziyet ve sonuç kayıtlarının geçmişte zaten tutulmuş olduğu (örneğin 1990–2020 arası fabrika işçi kayıtları kullanılarak maruz kalan ve kalmayan işçilerin kanser insidanslarının karşılaştırılması) tasarım hangisidir?",
        correct="Retrospektif (Tarihsel) kohort araştırması",
        dis=[
            "Vaka-kontrol araştırması",
            "Kesitsel araştırma",
            "Randomize kontrollü çalışma",
            "Ekolojik çalışma",
        ],
        expl="Retrospektif kohortta da araştırmacı maruziyetten sonuca doğru gider ve insidans/RR hesaplar; farkı maruziyet ve sonuçların geçmiş kayıtlar üzerinden izlenmesidir.",
        src=S_ROT,
    ),
    # Konu 21: Müdahale Araştırmaları (1)
    dict(
        dept=H, topic="21. Müdahale Araştırmaları",
        stem="Bir randomize kontrollü çalışmada kontrol grubunda olay hızı %20, yeni tedavi grubunda olay hızı %10 bulunmuştur. Bir olayı önlemek için tedavi edilmesi gereken hasta sayısı (NNT = 1 / ARR) kaçtır?",
        correct="10",
        dis=[
            "2",
            "5",
            "20",
            "50",
        ],
        expl="Mutlak Risk Azalması (ARR) = %20 − %10 = %10 = 0,10. Tedavi Edilmesi Gereken Sayı NNT = 1 / ARR = 1 / 0,10 = 10 hasta.",
        src=S_GOR,
    ),
    # Konu 22: Epidemiyolojide Neden Kavramı (1)
    dict(
        dept=H, topic="22. Epidemiyolojide Neden Kavramı",
        stem="Kahve tüketimi ile akciğer kanseri arasında gözlenen pozitif ilişkinin, kahve içenlerin aynı zamanda daha fazla sigara içmesinden kaynaklandığı saptanıyor. Bu ilişkide sigara ne tür bir değişkendir?",
        correct="Karıştırıcı (Confounder) değişken",
        dis=[
            "Bağımlı (Sonuç) değişken",
            "Rastgele hata",
            "Seçim yanlılığı",
            "Ölçüm aleti hatası",
        ],
        expl="Hem incelenen maruziyetle (kahve) ilişkili, hem de sonucun (akciğer kanseri) bağımsız risk faktörü olan ve nedensel yol üzerinde bulunmayan değişken karıştırıcı (confounder) değişkendir.",
        src=S_ROT,
    ),

    # ==================== BİLİMSEL ARAŞTIRMA VE YAZIM (14) ====================
    # Konu 23: Bilim Nedir / Bilimsel Araştırma Aşamaları (3)
    dict(
        dept=A, topic="23. Bilim ve Bilimsel Araştırma Aşamaları",
        stem="Yalnızca bilimsel bilgiyi genişletmek ve temel mekanizmaları anlamak amacıyla, doğrudan pratik bir uygulama hedeflemeden yürütülen araştırma türü hangisidir?",
        correct="Temel (Kuramsal) araştırma",
        dis=[
            "Uygulamalı klinik araştırma",
            "Saha müdahale çalışması",
            "Sağlık hizmetleri değerlendirme çalışması",
            "Faz IV farmakovijilans çalışması",
        ],
        expl="Temel araştırmalar doğa ve biyoloji yasalarını/mekanizmalarını anlamaya yöneliktir; uygulamalı araştırmalar ise bu bilgileri somut klinik veya toplumsal sorunları çözmek için kullanır.",
        src=S_DAY,
    ),
    dict(
        dept=A, topic="23. Bilim ve Bilimsel Araştırma Aşamaları",
        stem="İyi bir araştırma sorusunun özelliklerini tanımlayan FINER kriterleri aşağıdakilerden hangisini ifade eder?",
        correct="Feasible (Uygulanabilir) – Interesting (İlgi çekici) – Novel (Özgün) – Ethical (Etik) – Relevant (İlgili/Önemli)",
        dis=[
            "Fast – Inexpensive – National – Easy – Random",
            "Formal – Indexed – Numeric – Exact – Repeated",
            "Final – Internal – Neutral – External – Reliable",
            "Focused – Isolated – Narrow – Empirical – Rigid",
        ],
        expl="Hulley ve ark. tarafından tanımlanan FINER kriterleri iyi bir araştırma sorusunun Uygulanabilir, İlgi çekici, Özgün, Etik ve Klinik/Bilimsel olarak Önemli olmasını öngörür.",
        src=S_DAY,
    ),
    dict(
        dept=A, topic="23. Bilim ve Bilimsel Araştırma Aşamaları",
        stem="Aşağıdakilerden hangisi bilimsel yayın etiğine aykırı davranışlardan 'uydurma (fabrication)' kavramını tanımlar?",
        correct="Gerçekte hiç yapılmamış deney veya gözlemlere ait verileri masa başında yaratıp raporlamak",
        dis=[
            "Başka bir yazarın metnini kaynak göstermeden kopyalamak",
            "Tek bir araştırmanın verilerini yapay olarak parçalayıp birden çok makale yapmak",
            "Aynı makaleyi aynı anda iki farklı dergiye göndermek",
            "Yazar sırasını alfabetik olarak düzenlemek",
        ],
        expl="Uydurma (fabrication) olmayan veriyi yaratmaktır. Çarpıtma (falsification) mevcut veriyi değiştirmek, intihal (plagiarism) başkasının emeğini kaynak göstermeden almak, dilimleme (salami slicing) ise tek çalışmayı yapay olarak bölmektir.",
        src=S_ICMJE,
    ),
    # Konu 24: Anket Hazırlama (2)
    dict(
        dept=A, topic="24. Anket Hazırlama",
        stem="Anketlerde tutum ve görüşleri ölçmek için sıkça kullanılan 'Kesinlikle katılmıyorum (1) ... Kesinlikle katılıyorum (5)' biçimindeki 5'li derecelendirme ölçeğine ne ad verilir?",
        correct="Likert ölçeği",
        dis=[
            "Nominal ölçek",
            "Apgar ölçeği",
            "Glasgow ölçeği",
            "Oran ölçeği",
        ],
        expl="Likert ölçeği (genellikle 5'li veya 7'li), katılımcıların bir ifadeye katılma derecesini sıralı (ordinal) olarak ölçen en yaygın anket ölçeğidir.",
        src=S_GOR,
    ),
    dict(
        dept=A, topic="24. Anket Hazırlama",
        stem="Bir anketin aynı kişilere kısa aralıklarla tekrar uygulandığında benzer sonuçlar vermesi hangi psikometrik özelliğini gösterir?",
        correct="Güvenirlik (Reliability / Tekrarlanabilirlik)",
        dis=[
            "Geçerlilik (Validity)",
            "Duyarlılık (Sensitivity)",
            "Özgüllük (Specificity)",
            "Genellenebilirlik",
        ],
        expl="Güvenirlik (reliability) ölçümün tutarlılığını ve tekrarlanabilirliğini (test-retest, Cronbach alfa); geçerlilik (validity) ise aracın gerçekten ölçmek istediği kavramı doğru ölçüp ölçmediğini ifade eder.",
        src=S_BIYO,
    ),
    # Konu 25: Kanıta Ulaşmada Bilgi Kaynakları (2)
    dict(
        dept=A, topic="25. Kanıta Ulaşmada Bilgi Kaynakları",
        stem="PubMed'de literatür taraması yapılırken 'diabetes AND hypertension' yerine 'diabetes OR hypertension' yazıldığında arama sonucu nasıl değişir?",
        correct="OR operatörü iki terimden en az birini içeren tüm makaleleri getirdiği için sonuç sayısı artar (arama genişler).",
        dis=[
            "OR operatörü yalnızca iki terimi birlikte içeren makaleleri getirir ve sonuç sayısı azalır.",
            "AND operatörü aramayı her zaman OR'dan daha fazla genişletir.",
            "NOT operatörü sonuç sayısını artırır.",
            "Boolean operatörleri arama sonucunu değiştirmez.",
        ],
        expl="Boolean mantığında AND kesişim (aramayı daraltır), OR birleşim (aramayı genişletir), NOT ise dışlama amacıyla kullanılır.",
        src=S_DAY,
    ),
    dict(
        dept=A, topic="25. Kanıta Ulaşmada Bilgi Kaynakları",
        stem="Benzer araştırma sorusunu inceleyen birden fazla bağımsız çalışmanın sayısal sonuçlarını istatistiksel yöntemlerle birleştirerek ortak bir etki büyüklüğü hesaplayan çalışma türü hangisidir?",
        correct="Meta-analiz",
        dis=[
            "Olgu serisi",
            "Geleneksel (anlatısal) derleme",
            "Editöre mektup",
            "Kesitsel çalışma",
        ],
        expl="Sistematik derleme belirli protokolle tüm uygun çalışmaları tarar; meta-analiz ise bu çalışmaların nicel sonuçlarını istatistiksel olarak birleştirir (örneğin orman grafiği / forest plot ile).",
        src=S_OCEBM,
    ),
    # Konu 26: Makalede Giriş Bölümü (1)
    dict(
        dept=A, topic="26. Makalede Giriş Bölümü",
        stem="Bilimsel bir makalede 'Giriş' bölümünde kullanılması gereken dil ve zaman kipine ilişkin aşağıdakilerden hangisi uygundur?",
        correct="Genel kabul görmüş yerleşik bilimsel gerçekler geniş zamanla, çalışmanın amacı ise geçmiş zamanla açık ve öz biçimde ifade edilir.",
        dis=[
            "Tamamı gelecek zamanla yazılır.",
            "En az 5 sayfa uzunluğunda ve çok sayıda tablo içermelidir.",
            "Çalışmanın istatistiksel p değerleri ilk cümlede verilmelidir.",
            "Hiç kaynak gösterilmeden yalnızca yazarın kişisel görüşleri yazılır.",
        ],
        expl="Giriş bölümü öz (genellikle 3–4 paragraf) olmalı, yerleşik bilgileri geniş zamanla ve güncel kaynaklarla sunmalı, sonunda çalışmanın amacını net biçimde vermelidir.",
        src=S_DAY,
    ),
    # Konu 27: Gereç ve Yöntem Yazımı (1)
    dict(
        dept=A, topic="27. Gereç ve Yöntem Yazımı",
        stem="Randomize kontrollü bir klinik çalışmanın makalesi yazılırken raporlama kalitesini ve şeffaflığını artırmak için kullanılan uluslararası kontrol listesi (rehber) hangisidir?",
        correct="CONSORT",
        dis=[
            "STROBE",
            "PRISMA",
            "CARE",
            "ARRIVE",
        ],
        expl="Başlıca EQUATOR raporlama rehberleri: CONSORT (RKÇ), STROBE (gözlemsel: kohort/vaka-kontrol/kesitsel), PRISMA (sistematik derleme ve meta-analiz), CARE (olgu sunumu), ARRIVE (hayvan deneyleri).",
        src=S_ICMJE,
    ),
    # Konu 28: Bulguların Yazımı (1)
    dict(
        dept=A, topic="28. Bulguların Yazımı",
        stem="Makalede tablo ve şekillerin hazırlanmasıyla ilgili aşağıdakilerden hangisi doğrudur?",
        correct="Her tablo ve şekil kendi başlığı ve dipnotlarıyla metne bakmadan anlaşılabilir olmalı; tablo başlığı üste, şekil başlığı genellikle alta yazılmalıdır.",
        dis=[
            "Aynı veriler hem bir tabloda hem de bir grafikte eksiksiz biçimde iki kez sunulmalıdır.",
            "Tablo ve şekillere metin içinde atıf yapılmasına gerek yoktur.",
            "Tablolardaki kısaltmaların açıklamaları yalnızca kaynaklar listesinde verilir.",
            "İstatistiksel olarak anlamlı olmayan gruplar tablodan silinmelidir.",
        ],
        expl="Tablo ve şekiller bağımsız anlaşılır (self-explanatory) olmalı, metinde sırayla atıf yapılmalı ve aynı veri hem tabloda hem grafikte yinelenmemelidir.",
        src=S_DAY,
    ),
    # Konu 29: Tartışma ve Kaynakların Yazımı (2)
    dict(
        dept=A, topic="29. Tartışma ve Kaynakların Yazımı",
        stem="Bir makalede literatürdeki başka bir çalışmadan alınan bir bilgiyi kendi cümleleriyle özetleyip kaynak göstermeden sunmak hangi yayın etiği ihlalidir?",
        correct="İntihal (Plagiarism)",
        dis=[
            "Uydurma (Fabrication)",
            "Çarpıtma (Falsification)",
            "Dilimleme (Salami slicing)",
            "Hayalet yazarlık",
        ],
        expl="Başkalarının fikirlerini, verilerini veya metinlerini (doğrudan ya da kendi cümleleriyle) uygun atıf yapmadan kendi ürünü gibi sunmak intihaldir.",
        src=S_ICMJE,
    ),
    dict(
        dept=A, topic="29. Tartışma ve Kaynakların Yazımı",
        stem="Makalenin Tartışma bölümünde çalışmanın kısıtlılıklarının (limitations) yazılmasıyla ilgili aşağıdakilerden hangisi doğrudur?",
        correct="Örneklem büyüklüğü, tek merkezli tasarım veya olası yanlılıklar dürüstçe belirtilir ve bunların sonuçları nasıl etkileyebileceği tartışılır.",
        dis=[
            "Kısıtlılıklar hakemler tarafından reddedilmemek için mutlaka gizlenmelidir.",
            "Kısıtlılıklar yalnızca Giriş bölümünün ilk cümlesinde yazılır.",
            "İyi yapılmış bir çalışmanın hiçbir kısıtlılığı olamaz.",
            "Kısıtlılıklar yerine başka yazarların hataları listelenir.",
        ],
        expl="Kısıtlılıkların şeffaf biçimde tartışılması bilimsel dürüstlüğün ve çalışma kalitesinin göstergesidir; okuyucunun bulguların genellenebilirliğini doğru değerlendirmesini sağlar.",
        src=S_DAY,
    ),
    # Konu 30: Yazar Seçimi, Başlık ve Özet (2)
    dict(
        dept=A, topic="30. Yazar Seçimi, Başlık ve Özet",
        stem="Çalışmaya bilimsel olarak önemli hiçbir katkısı olmadığı hâlde yalnızca akademik unvanı veya idari pozisyonu nedeniyle makaleye yazar olarak eklenen kişiye ne ad verilir?",
        correct="Armağan / Onursal (Gift / Honorary) yazar",
        dis=[
            "Sorumlu (Corresponding) yazar",
            "İlk (First) yazar",
            "Kıdemli (Senior) yazar",
            "Bağımsız hakem",
        ],
        expl="Katkısı olmadan listeye eklenen kişiye armağan/onursal (gift/guest) yazar, çalışmaya ciddi katkı yaptığı hâlde listeden çıkarılan kişiye ise hayalet (ghost) yazar denir; ikisi de etik dışıdır.",
        src=S_ICMJE,
    ),
    dict(
        dept=A, topic="30. Yazar Seçimi, Başlık ve Özet",
        stem="Yapılandırılmış bir makale özetinde (Structured Abstract) standart olarak yer alan dört ana alt başlık hangisidir?",
        correct="Amaç (Background/Objective) – Yöntem (Methods) – Bulgular (Results) – Sonuç (Conclusion)",
        dis=[
            "Giriş – Kaynaklar – Teşekkür – Ekler",
            "Başlık – Yazarlar – Anahtar kelimeler – Çıkar çatışması",
            "Hipotez – Tablolar – Şekiller – Tartışma",
            "Önsöz – Literatür – Etik kurul – Bütçe",
        ],
        expl="Tıp dergilerinin büyük çoğunluğu özetin Amaç, Yöntem, Bulgular ve Sonuç (IMRAD paralelinde) alt başlıklarıyla yapılandırılmış biçimde yazılmasını ister.",
        src=S_ICMJE,
    ),

    # ==================== TIP ETİĞİ VE LABORATUVAR ETİĞİ (18) ====================
    # Konu 31: Tıp Etiğinin Temel İlkeleri (4)
    dict(
        dept=E, topic="31. Tıp Etiğinin Temel İlkeleri",
        stem="Hekimin yalnızca zarar vermekten kaçınmakla kalmayıp, hastanın iyiliğini ve sağlığını aktif biçimde artırmaya yönelik girişimlerde bulunması (örneğin aşılama, erken tanı, etkin tedavi) hangi temel ilkeyi ifade eder?",
        correct="Yarar sağlama (Beneficence)",
        dis=[
            "Zarar vermeme (Non-maleficence)",
            "Adalet (Justice)",
            "Gizlilik",
            "Özerkliğe saygı",
        ],
        expl="Zarar vermeme pasif bir kaçınma ('zarar verme'), yarar sağlama (beneficence) ise hastanın iyiliği için aktif pozitif eylemde bulunma yükümlülüğüdür.",
        src=S_BC,
    ),
    dict(
        dept=E, topic="31. Tıp Etiğinin Temel İlkeleri",
        stem="Bulaşıcı ve tedavi edilmediğinde ölümcül olabilen bir enfeksiyon tanısı alan hasta, eşine tanıdan bahsedilmesini istememektedir. Hekimin hastanın mahremiyetini koruma yükümlülüğü ile eşini ciddi zarardan koruma yükümlülüğü arasında kalması neye örnektir?",
        correct="Etik ikilem (Özerklik/mahremiyet ile zarar vermeme ilkelerinin çatışması)",
        dis=[
            "İstatistiksel Tip I hata",
            "Yayın etiği ihlali",
            "İdari prosedür eksikliği",
            "Paternalist uzlaşma",
        ],
        expl="İki geçerli etik ilkenin (hastanın sır saklama/özerklik hakkı vs. üçüncü kişiyi ciddi ve önlenebilir zarardan koruma yükümlülüğü) birbiriyle çatıştığı durumlar etik ikilem oluşturur.",
        src=S_BC,
    ),
    dict(
        dept=E, topic="31. Tıp Etiğinin Temel İlkeleri",
        stem="Tıp etiğinde 'yararcılık (utilitarianism)' ve 'ödev etiği (deontoloji)' yaklaşımları arasındaki temel fark hangisidir?",
        correct="Yararcılık eylemin sonuçlarına (en çok sayıda kişi için en yüksek yarar), deontoloji ise sonuçtan bağımsız evrensel ahlaki ödev ve kurallara odaklanır.",
        dis=[
            "Deontoloji yalnızca maliyeti, yararcılık yalnızca yasaları dikkate alır.",
            "Yararcılık bireyin özerkliğini her zaman toplumun yararının üstünde tutar.",
            "Deontoloji insanın bir araç olarak kullanılabileceğini savunur.",
            "İki kuram tamamen aynı ilkelere dayanır.",
        ],
        expl="Sonuççu (teleolojik) yararcılık toplam faydayı maksimize etmeyi hedeflerken, Kantçı deontoloji eylemin kendi içindeki ahlaki ödev/kurala uygunluğunu ve insanın asla yalnızca araç değil amaç olarak görülmesini esas alır.",
        src=S_BC,
    ),
    dict(
        dept=E, topic="31. Tıp Etiğinin Temel İlkeleri",
        stem="Klinik uygulamada hastaya gerçeğin söylenmesi (veracity / doğruyu söyleme) yükümlülüğü temel olarak hangi biyomedikal etik ilkesinin uzantısıdır?",
        correct="Özerkliğe saygı",
        dis=[
            "Paternalizm",
            "Kaynakların verimli kullanımı",
            "Hayvan refahı",
            "Bilimsel gizlilik",
        ],
        expl="Hasta ancak kendi sağlık durumu hakkında doğru ve yeterli bilgiye sahip olduğunda özerk ve bilinçli karar verebilir; bu nedenle doğruyu söyleme özerkliğe saygının temel gereğidir.",
        src=S_BC,
    ),
    # Konu 32: Hasta Hak ve Sorumlulukları (5)
    dict(
        dept=E, topic="32. Hasta Hak ve Sorumlulukları",
        stem="Bilinci kapalı ve hayati tehlikesi olan bir trafik kazası yaralısı acil servise getiriliyor ve yanında yasal temsilcisi bulunmuyor. Acil yaşam kurtarıcı ameliyat için etik ve hukuki yaklaşım nasıl olmalıdır?",
        correct="Yaşamı tehdit eden acil durumda varsayılan onam (tıbbi zorunluluk) çerçevesinde gecikmeden müdahale edilir.",
        dis=[
            "Ailesi bulunup imza alınana kadar hiçbir müdahale yapılmaz.",
            "Etik kurulun toplanıp karar vermesi beklenir.",
            "Hastanın bilinci açılana kadar ameliyat ertelenir.",
            "Müdahale ancak mahkeme kararıyla yapılabilir.",
        ],
        expl="Hasta Hakları Yönetmeliği ve Lizbon Bildirgesi uyarınca, hastanın rızasının alınamadığı ve yaşamı/organı tehdit eden acil durumlarda tıbbi zorunluluk ve varsayılan onam gereği derhâl müdahale edilir.",
        src=S_LIZ,
    ),
    dict(
        dept=E, topic="32. Hasta Hak ve Sorumlulukları",
        stem="Hasta Hakları Yönetmeliği'ne göre hastanın 'bilgi isteme ve tıbbi kayıtlarını inceleme' hakkı aşağıdakilerden hangisini kapsar?",
        correct="Hasta kendi sağlık durumu, tanı, tedavi seçenekleri hakkında bilgi alma ve tıbbi kayıtlarının bir örneğini isteme hakkına sahiptir.",
        dis=[
            "Tıbbi kayıtlar yalnızca hastanenin mülkiyetindedir, hastaya asla gösterilemez.",
            "Hasta yalnızca taburcu olduktan 5 yıl sonra kayıtlarını görebilir.",
            "Hasta kendi tanısını öğrenemez, bilgi sadece yakınlarına verilir.",
            "Kayıtlardaki hatalı bilgilerin düzeltilmesini talep edemez.",
        ],
        expl="Hasta Hakları Yönetmeliği uyarınca hasta sağlık durumuyla ilgili sözlü/yazılı bilgi alma, dosyasına erişme, kopyasını alma ve eksik/hatalı kayıtların düzeltilmesini isteme hakkına sahiptir.",
        src=S_LIZ,
    ),
    dict(
        dept=E, topic="32. Hasta Hak ve Sorumlulukları",
        stem="Tıbbi ötanazi konusunda Türkiye'deki mevcut hukuki ve etik düzenleme (Hasta Hakları Yönetmeliği Madde 13) nedir?",
        correct="Ötanazi yasaktır; tıbbi gereklerden bahisle veya her ne suretle olursa olsun hayat hakkından vazgeçilemez.",
        dis=[
            "Hastanın yazılı talebiyle aktif ötanazi yasal olarak uygulanabilir.",
            "Yalnızca yoğun bakım hastalarında hekim kararıyla ötanazi serbesttir.",
            "Hasta yakınının imzasıyla ötanazi yapılabilir.",
            "Yönetmelikte ötanazi hakkında herhangi bir hüküm yoktur.",
        ],
        expl="Hasta Hakları Yönetmeliği Madde 13 açıkça 'Ötanazi yasaktır. Tıbbi gereklerden bahisle veya her ne suretle olursa olsun, hayat hakkından vazgeçilemez.' hükmünü koyar.",
        src=S_LIZ,
    ),
    dict(
        dept=E, topic="32. Hasta Hak ve Sorumlulukları",
        stem="Karar verme ehliyeti olmayan küçük (çocuk) bir hastada yapılacak tıbbi müdahale için onam kimden alınmalıdır?",
        correct="Yasal temsilcisinden (veli veya vasisinden) alınır; ayrıca çocuğun yaşı ve olgunluğu ölçüsünde bilgilendirilip görüşü (assent) de dikkate alınır.",
        dis=[
            "Yalnızca çocuğun kendi imzası yeterlidir.",
            "Hiç kimseden onam alınmasına gerek yoktur.",
            "Yalnızca okul öğretmeninin onayı yeterlidir.",
            "Hastane müdürünün sözlü izni yeterlidir.",
        ],
        expl="Küçüklerde ve kısıtlılarda hukuki onam veli/vasiden alınır; bununla birlikte etik olarak çocuğun anlayabileceği dilde bilgilendirilmesi ve olgunluğu ölçüsünde rızasının (assent) gözetilmesi esastır.",
        src=S_LIZ,
    ),
    dict(
        dept=E, topic="32. Hasta Hak ve Sorumlulukları",
        stem="Aşağıdakilerden hangisi WMA Lizbon Bildirgesi'nde tanımlanan temel hasta haklarından biri DEĞİLDİR?",
        correct="Tıbbi endikasyonu olmayan bir ilacın mutlaka reçete edilmesini zorunlu kılma hakkı",
        dis=[
            "Nitelikli tıbbi bakım alma hakkı",
            "Hekimini ve sağlık kuruluşunu özgürce seçme hakkı",
            "Kendi kaderini tayin (tedaviyi kabul veya reddetme) hakkı",
            "Mahremiyet, onur ve dini destek alma hakkı",
        ],
        expl="Hastanın özerkliği tedaviyi reddetme hakkını içerir, ancak hekimi tıbben endike olmayan veya zararlı bir uygulamaya zorlama hakkı vermez.",
        src=S_LIZ,
    ),
    # Konu 33: Hasta Hekim İlişkisi (1)
    dict(
        dept=E, topic="33. Hasta-Hekim İlişkisi",
        stem="TTB Hekimlik Meslek Etiği Kuralları'na göre bir hekim, acil yardım ve resmi görev halleri dışında mesleki/kişisel gerekçelerle bir hastanın tedavisini üstlenmeyi reddederse veya bırakırsa hangi yükümlülüğü yerine getirmek zorundadır?",
        correct="Hastanın bakımının aksamamasını sağlamak, durumu hastaya uygun biçimde bildirmek ve başka bir hekime devrini güvenceye almak",
        dis=[
            "Hiçbir bildirimde bulunmadan hastayı derhâl taburcu etmek",
            "Hastanın tıbbi dosyasını imha etmek",
            "Hastanın başka bir hastaneye başvurmasını engellemek",
            "Acil durumlarda bile hastaya bakmamak",
        ],
        expl="Hekim acil durumlarda hastaya bakmak zorundadır; acil olmayan durumlarda tedaviden çekilirken hastayı yüzüstü bırakamaz, tıbbi bakımın sürekliliğini ve devrini sağlamakla yükümlüdür.",
        src=S_TTB,
    ),
    # Konu 34: Klinik Araştırma Etiği (3)
    dict(
        dept=E, topic="34. Klinik Araştırma Etiği",
        stem="II. Dünya Savaşı sonrası 1947'de yayımlanan ve insan deneylerinde 'gönüllünün açık ve özgür rızasının mutlak zorunlu olduğu' ilkesini ilk madde olarak koyan tarihsel belge hangisidir?",
        correct="Nürnberg Kodu",
        dis=[
            "Lizbon Bildirgesi",
            "Belmont Raporu",
            "Cenevre Bildirgesi",
            "Tokyo Bildirgesi",
        ],
        expl="Nürnberg Kodu (1947), Nazi doktor yargılamaları sonrası kabul edilmiş olup 1. maddesi insan deneylerinde gönüllü aydınlatılmış rızanın kesinlikle vazgeçilmez olduğunu ilan eder.",
        src=S_BEL,
    ),
    dict(
        dept=E, topic="34. Klinik Araştırma Etiği",
        stem="Bir ilacın ruhsat alıp piyasaya sürülmesinden sonra geniş hasta popülasyonlarında uzun dönem güvenlilik, nadir yan etkiler ve gerçek yaşam etkinliğinin izlendiği klinik araştırma aşaması hangisidir?",
        correct="Faz IV (Pazarlama sonrası / Farmakovijilans)",
        dis=[
            "Faz I",
            "Faz II",
            "Faz III",
            "Preklinik faz",
        ],
        expl="Faz IV çalışmaları ilaç ruhsatlandıktan sonra binlerce/milyonlarca hastada nadir veya geç ortaya çıkan advers etkileri (farmakovijilans) ve uzun dönem etkinliği izler.",
        src=S_HEL,
    ),
    dict(
        dept=E, topic="34. Klinik Araştırma Etiği",
        stem="WMA Helsinki Bildirgesi'ne göre klinik araştırmalarda plasebo (etkisiz madde) kullanımına ilişkin etik kural aşağıdakilerden hangisidir?",
        correct="Kanıtlanmış etkin bir tedavi varken plasebo yalnızca zorlayıcı bilimsel gerekçe mevcutsa ve hastanın ciddi veya geri dönüşsüz bir zarara uğrama riski yoksa kullanılabilir.",
        dis=[
            "Her klinik araştırmada mutlaka plasebo grubu bulunması zorunludur.",
            "Ölümcül hastalıklarda bile etkin tedavi yerine plasebo verilmesi serbesttir.",
            "Plasebo kullanımı tüm klinik araştırmalarda tamamen yasaktır.",
            "Gönüllülere plasebo grubuna düşebilecekleri asla söylenmemelidir.",
        ],
        expl="Helsinki Bildirgesi'ne göre yeni müdahale kural olarak kanıtlanmış en iyi mevcut tedaviyle karşılaştırılmalıdır; plasebo yalnızca etkin tedavi yoksa veya ciddi/geri dönüşsüz zarar riski taşımayan zorlayıcı metodolojik durumlarda kabul edilir.",
        src=S_HEL,
    ),
    # Konu 35: Etik Kurullar ve Çalışma İlkeleri (2)
    dict(
        dept=E, topic="35. Etik Kurullar ve Çalışma İlkeleri",
        stem="Klinik araştırmalarda 'incinebilir (kırılgan / vulnerable) gruplar' (örneğin çocuklar, mahkumlar, zihinsel engelliler, acil hastalar, hiyerarşik astlar) için etik kurulun gözettiği temel ilke nedir?",
        correct="Araştırma ancak bu grubun sağlık gereksinimine yanıt veriyorsa, kırılgan olmayan gruplarda yürütülemiyorsa ve ek koruyucu önlemler sağlanıyorsa onaylanabilir.",
        dis=[
            "Kırılgan gruplar üzerinde hiçbir koşulda tıbbi araştırma yapılamaz.",
            "Kırılgan gruplardan onam alınmasına gerek yoktur.",
            "Araştırmayı hızlandırmak için öncelikle mahkumlar ve öğrenciler seçilmelidir.",
            "Sadece sponsor firmanın onayı yeterlidir.",
        ],
        expl="Helsinki Bildirgesi ve Belmont Raporu gereği kırılgan gruplar sömürüye karşı özel olarak korunur; araştırma bu gruba özgü yarar sağlamalı ve daha az kırılgan grupta yapılamıyor olmalıdır.",
        src=S_HEL,
    ),
    dict(
        dept=E, topic="35. Etik Kurullar ve Çalışma İlkeleri",
        stem="İlaç dışı gözlemsel çalışmalar (anket, dosya taraması, kan/doku örneği incelemesi) ile ilaç/tıbbi cihaz klinik araştırmalarının etik değerlendirme süreçleriyle ilgili hangisi doğrudur?",
        correct="Her iki çalışma türü için de veri toplamaya başlamadan önce yetkili ilgili etik kuruldan onay alınması zorunludur.",
        dis=[
            "Anket ve retrospektif dosya taramaları için etik kurul onayı gerekmez.",
            "Yalnızca hayvan deneyleri etik kurul iznine tabidir.",
            "Etik kurul onayı makale dergiye kabul edildikten sonra alınır.",
            "Öğrenci tezleri etik kurul değerlendirmesinden muaftır.",
        ],
        expl="İnsan verisi, biyolojik materyal veya anket içeren tüm araştırmalarda (gözlemsel veya girişimsel) çalışmaya başlamadan önce ilgili etik kuruldan (Girişimsel Olmayan / Klinik Araştırmalar Etik Kurulu) onay alınması zorunludur.",
        src=S_HEL,
    ),
    # Konu 36: Hayvan Araştırmalarında Temel İlkeler (2)
    dict(
        dept=E, topic="36. Hayvan Araştırmalarında Temel İlkeler",
        stem="Bir araştırmacı güç analizi (power analysis) yaparak bilimsel olarak geçerli sonuç elde etmek için gerekli olan en az sayıda sıçanı kullanmayı planlıyor. Bu yaklaşım 3R ilkelerinden hangisine karşılık gelir?",
        correct="Reduction (Azaltma)",
        dis=[
            "Replacement (Yerine koyma)",
            "Refinement (İyileştirme)",
            "Replikasyon",
            "Randomizasyon",
        ],
        expl="İstatistiksel güç ve deney tasarımı optimizasyonu yoluyla kullanılan deney hayvanı sayısını bilimsel geçerliliği bozmadan en aza indirmek Reduction (Azaltma) ilkesidir.",
        src=S_3R,
    ),
    dict(
        dept=E, topic="36. Hayvan Araştırmalarında Temel İlkeler",
        stem="Türkiye'de deney hayvanları üzerinde yürütülecek araştırmaları etik yönden inceleyip onay veren yetkili kurul aşağıdakilerden hangisidir?",
        correct="Hayvan Deneyleri Yerel Etik Kurulu (HADYEK)",
        dis=[
            "Hasta Hakları Kurulu",
            "Tıpta Uzmanlık Kurulu",
            "Klinik Araştırmalar İlaç Ruhsat Kurulu",
            "Türk Tabipleri Birliği Yüksek Onur Kurulu",
        ],
        expl="Türkiye'de deney hayvanı kullanılan çalışmalar, ilgili yönetmelik gereği kurumların Hayvan Deneyleri Yerel Etik Kurulu (HADYEK) onayına ve araştırmacıların Deney Hayvanları Kullanım Sertifikası'na sahip olmasına tabidir.",
        src=S_3R,
    ),
    # Konu 37: İn Vitro – İn Vivo Çalışmalar (1)
    dict(
        dept=E, topic="37. İn Vitro – İn Vivo Çalışmalar",
        stem="Canlı bir deney hayvanı yerine insan kökenli hücre kültürü veya organoid modeli kullanılarak bir ilacın sitotoksisitesinin test edilmesi hangi kavramlarla doğrudan örtüşür?",
        correct="İn vitro çalışma ve 3R ilkelerinden Replacement (Yerine koyma)",
        dis=[
            "İn vivo çalışma ve Faz III klinik deneme",
            "İn vitro çalışma ve Refinement (İyileştirme)",
            "Saha müdahale çalışması ve Reduction (Azaltma)",
            "Kohort çalışması ve Belmont ilkesi",
        ],
        expl="Hücre kültürü, organoid ve bilgisayar (in silico) modelleri canlı hayvan yerine geçtiği için in vitro/alternatif yöntemler 3R'nin Replacement (Yerine koyma) ilkesine doğrudan hizmet eder.",
        src=S_3R,
    ),
]
