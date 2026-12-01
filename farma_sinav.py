# -*- coding: utf-8 -*-
KATZ="Katzung, Basic & Clinical Pharmacology"
GG="Goodman & Gilman's The Pharmacological Basis of Therapeutics"
LIP="Lippincott Illustrated Reviews: Pharmacology"
Q=[]
def q(topic,stem,correct,dis,expl,src): Q.append(dict(dept=topic.split("|")[0],topic=topic.split("|")[1],stem=stem,correct=correct,dis=dis,expl=expl,src=src))

T1="İlaçların beyne geçişi|Kan-beyin bariyeri"
q(T1,"Loperamidin yüksek dozlarda bile santral opioid etkisi göstermemesinin temel nedeni aşağıdakilerden hangisidir?",
 "Beyin kapiller endotelindeki P-glikoprotein tarafından kana geri pompalanması",
 ["Molekül ağırlığının 500 Da'dan büyük olması","Plazma proteinlerine hiç bağlanmaması","Mu opioid reseptörlerine afinitesinin olmaması","Karaciğerde ilk geçiş etkisiyle tamamen yıkılması"],
 "Loperamid lipofilik bir opioiddir ve bariyeri geçebilir; ancak endotelin luminal yüzeyindeki P-glikoprotein (ABCB1) onu hızla kana geri pompalar. Bu nedenle etkisi barsakta kalır. P-gp inhibitörleri (kinidin) ile birlikte verildiğinde santral etkiler ortaya çıkabilir.",KATZ+" – İlaçların geçişi ve taşıyıcılar; "+GG)
q(T1,"Beyin tümörü tedavisinde kan-beyin bariyerinin geçici olarak açılması için kullanılan klasik yöntem aşağıdakilerden hangisidir?",
 "İntraarteriyel hiperozmolar mannitol infüzyonu",
 ["İntravenöz izotonik sodyum klorür infüzyonu","Sistemik asetazolamid uygulaması","Hiperventilasyon ile PCO₂'nin düşürülmesi","İntravenöz deksametazon uygulaması"],
 "Hiperozmolar mannitol endotel hücrelerini büzüştürerek sıkı bağlantıları geçici olarak açar ve ilaç geçişini artırır. Deksametazon tam tersine tümör çevresindeki bariyer kaçağını azaltır; hiperventilasyon serebral kan akımını düşürür.",KATZ+" – MSS farmakolojisine giriş; "+GG)
q(T1,"Aşağıdakilerden hangisi ilacın kan-beyin bariyerinden geçişini azaltır?",
 "Plazma proteinlerine bağlanma oranının yüksek olması",
 ["Molekül ağırlığının küçük olması","Lipofilisitenin yüksek olması","Fizyolojik pH'da iyonize olmaması","Beyin endotelindeki glukoz taşıyıcısı ile taşınabilmesi"],
 "Yalnızca serbest (bağlanmamış) ilaç bariyeri geçebilir; proteine yüksek oranda bağlanan ilaçların serbest fraksiyonu az olduğu için beyne geçişi kısıtlıdır. Küçük molekül ağırlığı, lipofilisite, iyonize olmama ve taşıyıcı kullanımı geçişi artırır.",KATZ+" – Farmakokinetik; "+LIP)
q(T1,"Beyin endotel hücrelerindeki transferrin reseptörüne bağlanan monoklonal antikora bağlanarak enzimin beyne taşınması aşağıdaki stratejilerden hangisine örnektir?",
 "Reseptör aracılı transitoz ('Truva atı' yaklaşımı)",
 ["Katyonizasyon","Lipidizasyon (lipofilik ön ilaç)","Ozmotik bariyer açılması","Efluks pompası inhibisyonu"],
 "Transferrin veya insülin reseptörüne yönelik antikorlara bağlanan büyük moleküller, endotelin fizyolojik reseptör aracılı transitoz mekanizmasıyla beyne taşınır. Katyonizasyonda pozitif yük ile negatif yüklü endotel yüzeyine adsorpsiyon, lipidizasyonda ise pasif difüzyon artırılır.",GG+" – MSS'ye ilaç taşınması; "+KATZ)
q(T1,"Bakteriyel menenjitte penisilin G'nin BOS'ta terapötik düzeye ulaşabilmesinin başlıca nedeni aşağıdakilerden hangisidir?",
 "İnflamasyonun sıkı bağlantıları gevşeterek bariyer geçirgenliğini artırması",
 ["Penisilinin yüksek lipofilisitesi","Penisilinin GLUT1 ile taşınması","Koroid pleksustaki organik asit taşıyıcısının aktivasyonu","Penisilinin plazmada iyonize olmaması"],
 "Penisilin hidrofilik ve iyonize bir ilaçtır; sağlam bariyeri çok az geçer, üstelik koroid pleksustaki organik anyon taşıyıcıları ile BOS'tan uzaklaştırılır. Menenjitte bariyer bütünlüğünün bozulması geçişi artırır, bu yüzden tedavi dozları yüksek tutulur.",KATZ+" – Beta-laktam antibiyotikler; "+GG)

T2="Lokal anestezikler|Lokal anestezikler"
q(T2,"Enfekte ve apseli bir dokuda lokal anestezik etkinliğinin azalmasının temel nedeni aşağıdakilerden hangisidir?",
 "Asidik ortamda ilacın iyonize formunun artması ve membranı geçen noniyonize formun azalması",
 ["Asidik ortamda Na⁺ kanallarının yapısının bozulması","İnflamasyonun lokal anesteziği enzimatik olarak yıkması","Ödem nedeniyle ilacın sinirden uzaklaşması","Asidik ortamın adrenalin etkisini ortadan kaldırması"],
 "Lokal anestezikler zayıf bazdır. Enfekte dokunun düşük pH'ında denge iyonize (katyonik) form lehine kayar; membranı geçebilen noniyonize form azalır, bu nedenle sinir içine girip kanalı bloke eden ilaç miktarı düşer.",KATZ+" – Lokal anestezikler; "+LIP)
q(T2,"Vazokonstriktör etkisi olan ve bu etkisini noradrenalin geri alımını (NET) bloke ederek gösteren lokal anestezik aşağıdakilerden hangisidir?",
 "Kokain",["Lidokain","Bupivakain","Prilokain","Ropivakain"],
 "Kokain tek başına vazokonstriksiyon yapan tek lokal anesteziktir; adrenerjik sinir ucunda noradrenalin geri alımını engeller. Diğer lokal anestezikler (ropivakain hariç belirgin biçimde) vazodilatasyon yapma eğilimindedir.",KATZ+" – Lokal anestezikler; "+GG)
q(T2,"Bupivakainin yanlışlıkla damar içine verilmesi sonucu gelişen dirençli kardiyak toksisitede aşağıdakilerden hangisi uygulanır?",
 "%20 lipid emülsiyonu (lipid rescue)",
 ["Metilen mavisi","Pralidoksim","Dantrolen","Flumazenil"],
 "Bupivakain kardiyak Na⁺ kanallarına güçlü ve uzun süre bağlanır; ağır aritmi ve kardiyak arrest yapabilir. İntravenöz lipid emülsiyonu, ilacı plazmadaki lipid fazına çekerek ('lipid sink') toksisiteyi geri döndürür.",KATZ+" – Lokal anestezikler; "+GG)
q(T2,"Lokal anestezik uygulanan bir sinirde duyuların kaybolma sırası genellikle aşağıdakilerden hangisidir?",
 "Ağrı → ısı → dokunma → derin basınç → motor fonksiyon",
 ["Motor fonksiyon → derin basınç → dokunma → ısı → ağrı","Dokunma → ağrı → motor fonksiyon → ısı → derin basınç","Isı → motor fonksiyon → ağrı → dokunma → derin basınç","Derin basınç → dokunma → motor fonksiyon → ısı → ağrı"],
 "İnce ve miyelinsiz/az miyelinli lifler (C, Aδ) önce bloke olur; kalın miyelinli motor lifler (Aα) en son etkilenir. Bu nedenle hasta ağrı duymazken dokunma ve basıncı hissedebilir, motor gücü bir süre korunur.",KATZ+" – Lokal anestezikler; "+LIP)
q(T2,"Aşağıdaki lokal anesteziklerden hangisi ester yapılıdır?",
 "Tetrakain",["Mepivakain","Artikain","Etidokain","Ropivakain"],
 "Ester grubunda kokain, prokain, klorprokain, tetrakain ve benzokain bulunur; bunlar plazma psödokolinesterazı ile yıkılır ve PABA oluşumu nedeniyle alerji riski taşır. Adında iki 'i' bulunan ilaçlar (lidokain, mepivakain, bupivakain, ropivakain, prilokain, etidokain, artikain) amid yapılıdır.",KATZ+" – Lokal anestezikler; "+LIP)
q(T2,"Süksinilkolin verildikten sonra uzamış apne gelişen bir hastada atipik plazma psödokolinesterazı olup olmadığını araştırmak için kullanılan madde aşağıdakilerden hangisidir?",
 "Dibukain",["Pralidoksim","Vezamikol","Hemikolinyum","Edrofonyum"],
 "Dibukain normal enzimi yaklaşık %80, atipik enzimi ise yalnızca %20 oranında inhibe eder. Düşük dibukain sayısı atipik enzimi ve süksinilkolin apnesine yatkınlığı gösterir.",KATZ+" – Nöromusküler bloke edici ilaçlar; "+GG)
q(T2,"Bir çocukta benzokain içeren boğaz spreyi kullanımından sonra siyanoz gelişiyor; oksijen tedavisine yanıt alınamıyor ve kan örneği koyu kahverengi görünüyor. İlk tercih tedavi aşağıdakilerden hangisidir?",
 "İntravenöz metilen mavisi",
 ["İntravenöz lipid emülsiyonu","Hiperbarik oksijen","N-asetilsistein","Atropin ve pralidoksim"],
 "Benzokain ve prilokain methemoglobinemi yapabilir; methemoglobin oksijen taşıyamaz ve oksijen tedavisine yanıt alınmaz. Metilen mavisi NADPH-metHb redüktaz yolu üzerinden Fe³⁺'ü Fe²⁺'ye indirger (G6PD eksikliğinde kontrendikedir).",KATZ+" – Lokal anestezikler; "+GG)

T3="İnhalasyon anestezikleri|İnhalasyon anestezikleri"
q(T3,"Bir inhalasyon anesteziğinin kan/gaz partisyon katsayısının yüksek olması aşağıdakilerden hangisini gösterir?",
 "İndüksiyonun ve derlenmenin yavaş olduğunu",
 ["Potensinin yüksek olduğunu","MAK değerinin düşük olduğunu","Aritmojen etkisinin az olduğunu","Metabolize edilmeden atıldığını"],
 "Kanda çok çözünen ajanlarda (halotan, metoksifluran) alveol ve beyin parsiyel basıncı yavaş yükselir, bu nedenle indüksiyon ve derlenme yavaştır. Potens ise MAK ve yağ/gaz katsayısı ile ilişkilidir, kan çözünürlüğü ile değil.",KATZ+" – Genel anestezikler; "+LIP)
q(T3,"Aşağıdaki inhalasyon anesteziklerinden hangisinin potensi en düşüktür?",
 "Azot protoksit (N₂O)",["Halotan","İzofluran","Sevofluran","Desfluran"],
 "N₂O'nun MAK değeri %100'ün üzerindedir (~%105); tek başına cerrahi anestezi sağlayamaz, bu nedenle diğer ajanlarla birlikte kullanılır. Halotanın MAK'ı ~%0,75 ile en düşük, yani potensi en yüksektir.",KATZ+" – Genel anestezikler; "+GG)
q(T3,"Aşağıdaki inhalasyon anesteziklerinden hangisi havayolunu en az irrite ettiği için çocuklarda maske ile indüksiyonda tercih edilir?",
 "Sevofluran",["Desfluran","İzofluran","Enfluran","Azot protoksit tek başına"],
 "Sevofluran keskin kokulu değildir ve havayolunu irrite etmez; düşük kan çözünürlüğü ile hızlı indüksiyon sağlar. Desfluran ve izofluran öksürük, tükürük artışı ve laringospazm yapabilir.",KATZ+" – Genel anestezikler; "+GG)
q(T3,"Laparoskopik veya orta kulak cerrahisinde azot protoksitten kaçınılmasının başlıca nedeni aşağıdakilerden hangisidir?",
 "Kapalı hava boşluklarına difüze olarak hacim ve basınç artışına yol açması",
 ["Miyokardı katekolaminlere duyarlılaştırması","Nefrotoksik florür metaboliti oluşturması","Malign hipertermiyi tetiklemesi","Karaciğerde yoğun metabolize olması"],
 "N₂O azottan çok daha fazla çözünür ve kapalı boşluklara nitrojenden hızlı girer; pnömotoraks, barsak gazı, orta kulak ve hava embolisi hacmini artırır. Uzun süreli kullanımda metiyonin sentazı inhibe ederek megaloblastik anemi ve nöropati yapabilir.",KATZ+" – Genel anestezikler; "+GG)
q(T3,"Halotan anestezisi sırasında aritmi görülme olasılığının yüksek olmasının nedeni aşağıdakilerden hangisidir?",
 "Miyokardı dolaşımdaki katekolaminlere duyarlılaştırması",
 ["Potasyum kanallarını bloke etmesi","Plazma kolinesterazını inhibe etmesi","Ryanodin reseptörünü doğrudan açması","Beta-1 reseptörlerini doğrudan uyarması"],
 "Halotan miyokardın katekolaminlere duyarlılığını artırır; bu nedenle adrenalin içeren infiltrasyon anestezisi veya endojen katekolamin artışı ventriküler aritmi yapabilir. Halotan ayrıca miyokard depresyonu, hipotansiyon ve nadiren halotan hepatiti yapar.",KATZ+" – Genel anestezikler; "+GG)

T4="İntravenöz anestezikler|İntravenöz anestezikler"
q(T4,"Hipovolemik ve hemodinamik olarak stabil olmayan bir hastada anestezi indüksiyonu için kardiyovasküler açıdan en güvenli kabul edilen ajan aşağıdakilerden hangisidir?",
 "Etomidat",["Propofol","Tiyopental","Midazolam yüksek dozda","Sevofluran"],
 "Etomidat miyokard kontraktilitesini ve periferik direnci çok az etkiler; bu nedenle hemodinamik olarak kırılgan hastalarda tercih edilir. Buna karşılık 11β-hidroksilazı inhibe ederek adrenal supresyon yapar, miyoklonus ve bulantıya yol açar.",KATZ+" – Genel anestezikler; "+GG)
q(T4,"Astımlı ve hipotansif bir travma hastasında indüksiyon için en uygun intravenöz anestezik ve mekanizması hangi seçenekte doğru verilmiştir?",
 "Ketamin – NMDA reseptör antagonizmi",
 ["Propofol – GABA-A potansiyalizasyonu","Tiyopental – GABA-A kanalının doğrudan açılması","Midazolam – GABA-A kanal açılma sıklığının artması","Deksmedetomidin – alfa-2 agonizmi"],
 "Ketamin sempatik uyarı ile kan basıncı ve kalp hızını korur veya artırır, bronkodilatasyon yapar ve güçlü analjezik etkilidir. Propofol ve tiyopental hipotansiyonu derinleştirir.",KATZ+" – Genel anestezikler; "+LIP)
q(T4,"Propofol ile ilgili aşağıdaki ifadelerden hangisi doğrudur?",
 "Antiemetik etkisi vardır ve kafa içi basıncını düşürür",
 ["Güçlü analjezik etkisi vardır","Kan basıncını yükseltir","Kafa içi basıncını artırır","Etkisi flumazenil ile geri döndürülür"],
 "Propofol GABA-A potansiyalizasyonu ile etki eder; antiemetiktir, serebral metabolizmayı, kan akımını ve kafa içi basıncını düşürür. Analjezik etkisi yoktur, hipotansiyon ve solunum depresyonu yapar; antagonisti yoktur (flumazenil benzodiazepinlere özgüdür).",KATZ+" – Genel anestezikler; "+GG)
q(T4,"Yoğun bakımda sedasyon için deksmedetomidin kullanılan bir hastada aşağıdaki yan etkilerden hangisi beklenir?",
 "Bradikardi ve hipotansiyon",
 ["Belirgin solunum depresyonu","Taşikardi ve hipertansiyon","Adrenal supresyon","Malign hipertermi"],
 "Deksmedetomidin santral α2A agonistidir; sempatik çıkışı azaltarak bradikardi ve hipotansiyon yapar. En önemli avantajı solunum depresyonunun minimal olması ve hastanın uyandırılabilir kalmasıdır.",KATZ+" – Sedatif-hipnotikler; "+GG)
q(T4,"Midazolamın aşırı dozunda solunum depresyonunu geri döndürmek için kullanılan antagonist aşağıdakilerden hangisidir?",
 "Flumazenil",["Nalokson","Pralidoksim","Fizostigmin","Dantrolen"],
 "Flumazenil benzodiazepin bağlanma bölgesinin kompetitif antagonistidir. Yarı ömrü kısa olduğu için resedasyon görülebilir; uzun süreli benzodiazepin kullananlarda nöbet eşiğini düşürebilir. Nalokson opioid antagonistidir.",KATZ+" – Sedatif-hipnotikler; "+LIP)

T5="Kolinerjik farmakoloji|Kolinerjik sistem"
q(T5,"Asetilkolinin sinir ucuna kolin alımını (kolin taşıyıcısı, CHT) bloke eden madde aşağıdakilerden hangisidir?",
 "Hemikolinyum",["Vezamikol","Botulinum toksini","Rezerpin","Neostigmin"],
 "Hemikolinyum, kolinin Na⁺ bağımlı taşıyıcı ile sinir ucuna geri alımını (sentezin hız kısıtlayıcı basamağı) bloke eder. Vezamikol veziküle alınımı, botulinum toksini SNARE proteinleri aracılığıyla salınımı engeller.",KATZ+" – Otonom farmakolojiye giriş; "+GG)
q(T5,"Antimuskarinik ilaç zehirlenmesinde (sıcak, kuru ve kızarık deri, midriyazis, deliryum) santral etkileri de düzeltmek için kullanılabilecek ilaç aşağıdakilerden hangisidir?",
 "Fizostigmin",["Neostigmin","Piridostigmin","Edrofonyum","Pralidoksim"],
 "Fizostigmin tersiyer amin yapısında olduğu için kan-beyin bariyerini geçer ve santral antikolinerjik deliryumu düzeltir. Neostigmin, piridostigmin ve edrofonyum kuaterner yapıdadır ve bariyeri geçmez.",KATZ+" – Kolinesteraz inhibitörleri; "+GG)
q(T5,"Dar açılı glokom atağında pilokarpinin göz içi basıncını düşürme mekanizması aşağıdakilerden hangisidir?",
 "M3 reseptörleri üzerinden m. ciliaris'i kasarak trabeküler ağdan dışa akımı artırması",
 ["Siliyer epitelde humor aquosus yapımını azaltması","Uveoskleral dışa akımı artırması","Karbonik anhidrazı inhibe etmesi","M. dilatator pupillae'yi gevşetmesi"],
 "Pilokarpin muskarinik agonisttir; m. sphincter pupillae'yi kasarak miyozis, m. ciliaris'i kasarak trabeküler ağın açılmasını ve dışa akımın artmasını sağlar. Yapımı azaltanlar β-blokörler, α2 agonistleri ve karbonik anhidraz inhibitörleridir; latanoprost uveoskleral akımı artırır.",KATZ+" – Kolinoseptör aktive eden ilaçlar; "+GG)
q(T5,"Organofosfat zehirlenmesinde pralidoksimin erken verilmesi gerekmesinin nedeni aşağıdakilerden hangisidir?",
 "Enzim-fosfat bağının 'yaşlanması' (aging) sonrası reaktivasyonun mümkün olmaması",
 ["Pralidoksimin kan-beyin bariyerini hızla geçmesi","Atropinin pralidoksimi inaktive etmesi","Pralidoksimin yarı ömrünün çok uzun olması","Nikotinik etkilerin kendiliğinden düzelmesi"],
 "Fosforile asetilkolinesterazda zamanla bir alkil grubu kopar (aging) ve bağ geri dönüşümsüz hale gelir; bu aşamadan sonra oksimler enzimi reaktive edemez. Atropin muskarinik belirtileri düzeltir ama kas güçsüzlüğü ve fasikülasyonları düzeltmez.",KATZ+" – Kolinesteraz inhibitörleri; "+GG)

T6="Adrenerjik farmakoloji|Adrenerjik sistem ve reseptörler"
q(T6,"Feokromositomalı bir hastada katekolamin sentezini azaltmak için kullanılan ve tirozin hidroksilazı inhibe eden ilaç aşağıdakilerden hangisidir?",
 "Metirozin",["Rezerpin","Guanetidin","Metildopa","Karbidopa"],
 "Metirozin (α-metiltirozin) katekolamin sentezinin hız kısıtlayıcı enzimi olan tirozin hidroksilazı inhibe eder. Rezerpin VMAT'ı, guanetidin nörotransmitter salınımını bloke eder; metildopa sahte transmitter oluşturur.",KATZ+" – Adrenoseptör antagonistleri; "+GG)
q(T6,"Alfa-2 adrenerjik reseptörün aktivasyonu hücre içinde aşağıdakilerden hangisine yol açar?",
 "Gi proteini üzerinden adenilat siklaz inhibisyonu ve cAMP azalması",
 ["Gs üzerinden cAMP artışı","Gq üzerinden IP₃ ve DAG oluşumu","Reseptöre bağlı tirozin kinaz aktivasyonu","Ligand kapılı Na⁺ kanalının açılması"],
 "α2 reseptörleri Gi'ye kenetlidir; cAMP azalır, presinaptik uçta noradrenalin salınımı ve beyin sapında sempatik çıkış baskılanır. α1 Gq (IP₃/DAG), β reseptörleri ise Gs (cAMP artışı) üzerinden etki eder.",KATZ+" – Otonom farmakolojiye giriş; "+LIP)
q(T6,"Anafilaksi tedavisinde adrenalinin ilk tercih olmasının nedeni aşağıdakilerden hangisidir?",
 "α1 ile vazokonstriksiyon ve ödemde azalma, β2 ile bronkodilatasyon ve mediyatör salınımında azalma sağlaması",
 ["Yalnızca β2 reseptörlerini seçici olarak uyarması","Histamin H1 reseptörlerini bloke etmesi","Mast hücrelerinde IgE bağlanmasını engellemesi","Kortizol salınımını artırması"],
 "Adrenalin hem α hem β agonistidir: α1 ile damar direncini ve kan basıncını artırır, mukozal ödemi azaltır; β1 ile kalp debisini, β2 ile bronkodilatasyonu artırır ve mast hücrelerinden mediyatör salınımını baskılar. Antihistaminikler ve steroidler yalnızca destek tedavisidir.",KATZ+" – Adrenoseptör agonistleri; "+GG)
q(T6,"Uzun süre propranolol kullanan bir hastada ilacın aniden kesilmesiyle taşikardi, hipertansiyon ve anjina alevlenmesi görülmesinin mekanizması aşağıdakilerden hangisidir?",
 "Beta reseptörlerinin sayıca artması (up-regülasyon) sonucu katekolaminlere aşırı duyarlılık",
 ["Reseptör desensitizasyonu","Karaciğer enzimlerinin indüklenmesi","İlacın aktif metabolitinin birikmesi","Alfa-1 reseptörlerinin geri dönüşümsüz blokajı"],
 "Kronik β blokajı reseptör up-regülasyonuna yol açar; ilaç aniden kesilince endojen katekolaminlere abartılı yanıt oluşur (kesilme/rebound sendromu). Bu nedenle β-blokörler birkaç haftada azaltılarak kesilir.",KATZ+" – Adrenoseptör antagonistleri; "+GG)
q(T6,"Benign prostat hiperplazisinde idrar yapmayı kolaylaştırmak için kullanılan tamsulosinin etki mekanizması aşağıdakilerden hangisidir?",
 "Prostat ve mesane boynundaki α1A reseptörlerinin blokajı",
 ["β3 reseptörlerinin uyarılması","Muskarinik M3 reseptörlerinin blokajı","5-alfa redüktaz inhibisyonu","α2 reseptörlerinin uyarılması"],
 "Tamsulosin α1A selektif antagonistidir; prostat ve mesane boynu düz kasını gevşeterek obstrüksiyonu azaltır. Kan basıncı üzerindeki etkisi (α1B) görece azdır, ancak ilk doz hipotansiyonu ve retrograd ejakülasyon görülebilir. Finasterid 5α-redüktaz inhibitörüdür.",KATZ+" – Adrenoseptör antagonistleri; "+LIP)
q(T6,"Nazal dekonjestan olarak uzun süre kullanılan oksimetazolinin kesilmesiyle burun tıkanıklığının daha da artması (rinitis medikamentoza) aşağıdakilerden hangisiyle açıklanır?",
 "Alfa reseptörlerinin aşağı regülasyonu ve rebound vazodilatasyon",
 ["Histamin salınımının artması","Muskarinik reseptörlerin up-regülasyonu","Beta-2 reseptörlerinin desensitizasyonu","Mukozada kalıcı iskemik nekroz"],
 "Oksimetazolin α1/α2 agonistidir; sürekli uyarı reseptör duyarlılığının azalmasına yol açar ve ilaç kesildiğinde rebound konjesyon gelişir. Bu nedenle topikal dekonjestanların kullanımı birkaç günle sınırlandırılır.",KATZ+" – Adrenoseptör agonistleri; "+GG)
