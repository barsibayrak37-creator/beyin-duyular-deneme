# (bölüm, konu, soru kökü, doğru cevap, [4 çeldirici], açıklama, kaynak)
GRAY="Gray's Anatomy (Standring) – Nöroanatomi bölümü"
GRAYH="Gray's Anatomy (Standring) – Baş ve Boyun bölümü"
NET="Netter, Atlas of Human Anatomy – Baş-Boyun / Nöroanatomi levhaları"
SOB="Sobotta Anatomi Atlası – Baş, Boyun ve Nöroanatomi"
SNELL="Snell, Clinical Neuroanatomy"
GUY="Guyton & Hall, Textbook of Medical Physiology"
HARP="Harper's Illustrated Biochemistry / Lippincott Biochemistry"
JUNQ="Junqueira's Basic Histology"
LANG="Langman's Medical Embryology / Moore, The Developing Human"
KATZ="Katzung, Basic & Clinical Pharmacology / Goodman & Gilman"
ADAMS="Adams and Victor's Principles of Neurology"
CUMM="Cummings Otolaryngology / Bailey's Head & Neck Surgery"
R4=["Yalnız I ve II","Yalnız I ve III","Yalnız II ve IV","Yalnız I, II ve III","Yalnız I, II ve IV","Yalnız IV","I, II, III ve IV","Yalnız II ve III"]
def combo(correct, others):
    return correct, others

Q=[]
def q(dept,topic,stem,correct,dis,expl,src): Q.append(dict(dept=dept,topic=topic,stem=stem,correct=correct,dis=dis,expl=expl,src=src))

A="Anatomi"
q(A,"Koku yolları","Aşağıdakilerden hangisi primer olfaktör korteksin bir parçasıdır?",
 "Uncus ve gyrus parahippocampalis'in ön kısmı",["Gyrus angularis","Gyrus postcentralis","Cuneus","Gyrus temporalis transversus (Heschl)"],
 "Tractus olfactorius'un lateral olfaktör striası uncus, area periamygdaloidea ve gyrus parahippocampalis'in ön kısmındaki (area entorhinalis) primer koku korteksine ulaşır. Koku, talamusa uğramadan kortekse ulaşan tek duyudur.",SNELL+" – Koku sistemi; "+GRAY)
q(A,"Kraniyal sinirler","Aşağıdaki göz kaslarından hangisi n. abducens tarafından innerve edilir?",
 "M. rectus lateralis",["M. rectus medialis","M. obliquus superior","M. obliquus inferior","M. levator palpebrae superioris"],
 "N. abducens (VI) yalnızca m. rectus lateralis'i innerve eder (LR6). M. obliquus superior n. trochlearis (IV), diğerleri n. oculomotorius (III) tarafından innerve edilir.",NET+"; "+GRAYH+" – Orbita")
q(A,"Cerebellum anatomi","Ekstremite koordinasyonu korunmuş, ancak gövde dengesizliği, geniş tabanlı yürüyüş ve nistagmusu olan bir çocukta lezyon en olası hangi serebellar bölgededir?",
 "Lobus flocculonodularis (archicerebellum)",["Lobus posterior'un lateral hemisferleri (neocerebellum)","Nucleus dentatus","Pedunculus cerebellaris medius","Lobulus quadrangularis anterior"],
 "Archicerebellum (vestibulocerebellum) vestibüler çekirdeklerle bağlantılıdır; lezyonunda denge kaybı, gövde ataksisi ve nistagmus görülür. Ekstremite dismetrisi ve intansiyonel tremor ise neocerebellum (lateral hemisfer) lezyonlarına özgüdür.",SNELL+" – Cerebellum; "+GRAY)
q(A,"Cerebellum anatomi","Lobus flocculonodularis'i lobus cerebelli posterior'dan ayıran yapı aşağıdakilerden hangisidir?",
 "Fissura posterolateralis",["Fissura prima","Fissura horizontalis","Vallecula cerebelli","Incisura cerebelli anterior"],
 "Fissura prima lobus anterior ile lobus posterior'u, fissura posterolateralis ise lobus posterior ile lobus flocculonodularis'i ayırır. Fissura horizontalis lobus posterior içinde yer alan belirgin bir oluktur.",GRAY+" – Cerebellum; "+NET)
q(A,"Telencephalon – komissural lifler","Aşağıdakilerden hangisi/hangileri corpus callosum'un bölümlerindendir?<br>I. Genu<br>II. Truncus<br>III. Splenium<br>IV. Crus",
 "Yalnız I, II ve III",["Yalnız I ve III","Yalnız II ve IV","I, II, III ve IV","Yalnız IV"],
 "Corpus callosum önden arkaya rostrum, genu, truncus ve splenium'dan oluşur. Crus ise fornix'e (crus fornicis) ait bir bölümdür.",GRAY+"; "+SOB)
q(A,"Görme yolları","Büyüyen bir hipofiz adenomunun chiasma opticum'un orta kısmına bası yapması en olası hangi görme alanı defektine yol açar?",
 "Bitemporal hemianopsi",["Sağ homonim hemianopsi","Tek taraflı tam körlük","Binazal hemianopsi","Makula korunmalı homonim hemianopsi"],
 "Chiasma opticum'da her iki retinanın nazal yarısından gelen (temporal görme alanlarını taşıyan) lifler çaprazlaşır. Orta hat basısı bu lifleri etkileyerek bitemporal hemianopsiye neden olur.",SNELL+" – Görme yolu; "+GRAY)
q(A,"Kraniyal sinirler","Yutma güçlüğü, ses kısıklığı ve 'aaa' dedirtildiğinde uvulanın sağlam tarafa deviye olduğu bir hastada hangi sinir büyük olasılıkla etkilenmiştir?",
 "N. vagus",["N. glossopharyngeus","N. hypoglossus","N. accessorius (radix spinalis)","N. facialis"],
 "N. vagus, nucleus ambiguus'tan aldığı lifler ile damak, farinks ve larinks kaslarını innerve eder. Tek taraflı lezyonda yumuşak damak felçli tarafta düşük kalır ve uvula sağlam tarafa çekilir; disfaji ve disfoni eşlik eder.",SNELL+" – Kraniyal sinirler; "+GRAYH)
q(A,"Serebral loblar","Primer görme korteksi (Brodmann area 17) nerede yer alır?",
 "Sulcus calcarinus'un iki kenarında",["Gyrus angularis'te","Gyrus temporalis superior'da","Precuneus'ta","Gyrus frontalis medius'un arka kısmında"],
 "Primer görme korteksi (striat korteks), lobus occipitalis'in medial yüzünde sulcus calcarinus'un üst (cuneus) ve alt (gyrus lingualis) kenarlarında yer alır.",GRAY+"; "+NET)
q(A,"Serebral loblar","Aşağıdakilerden hangisi/hangileri lobus parietalis'te yer alır?<br>I. Gyrus supramarginalis<br>II. Gyrus angularis<br>III. Precuneus<br>IV. Cuneus",
 "Yalnız I, II ve III",["Yalnız I ve II","Yalnız III ve IV","I, II, III ve IV","Yalnız IV"],
 "Gyrus supramarginalis ve gyrus angularis lobulus parietalis inferior'u oluşturur; precuneus lobus parietalis'in medial yüzündedir. Cuneus ise sulcus parietooccipitalis ile sulcus calcarinus arasında, lobus occipitalis'te yer alır.",GRAY+"; "+SOB)
q(A,"Görme yolları","Corpus geniculatum laterale'den çıkan lifler hangi yapı aracılığıyla hangi kortekse ulaşır?",
 "Radiatio optica ile lobus occipitalis'teki primer görme korteksine",["Radiatio acustica ile gyrus temporalis superior'a","Brachium colliculi superioris ile gyrus precentralis'e","Tractus opticus ile colliculus superior'a","Fasciculus uncinatus ile lobus frontalis'e"],
 "Corpus geniculatum laterale talamusun görme çekirdeğidir; aksonları capsula interna'nın retrolentiform kısmından geçerek radiatio optica (genikülokalkarin yol) ile area 17'ye ulaşır.",SNELL+" – Görme yolu; "+GRAY)
q(A,"Ventrikül sistemi – BOS","BOS'un ventriculus lateralis'ten ventriculus tertius'a geçtiği açıklık aşağıdakilerden hangisidir?",
 "Foramen interventriculare (Monro)",["Aqueductus cerebri (Sylvius)","Apertura mediana (Magendie)","Apertura lateralis (Luschka)","Canalis centralis"],
 "Ventriculi laterales, foramen interventriculare aracılığıyla ventriculus tertius'a açılır. Ventriculus tertius aqueductus cerebri ile ventriculus quartus'a, o da apertura mediana ve aperturae laterales aracılığıyla subaraknoid aralığa bağlanır.",GRAY+"; "+NET)
q(A,"Kraniyal sinirler – motor paralizi","Sağ yüzün yalnızca alt yarısındaki mimik kaslarda felç bulunan, alnını kırıştırabilen bir hastada lezyon en olası nerededir?",
 "Sol tractus corticonuclearis (üst motor nöron)",["Sağ n. facialis'in foramen stylomastoideum çıkışı","Sol nucleus nervi facialis","Sağ ganglion geniculi","Sağ canalis facialis içinde chorda tympani'nin ayrıldığı yerin distali"],
 "Nucleus nervi facialis'in yüzün üst yarısını innerve eden kısmı iki taraflı, alt yarısını innerve eden kısmı yalnızca karşı taraf korteksinden kortikonükleer lif alır. Bu yüzden üst motor nöron lezyonunda yalnızca karşı tarafın alt yüz kasları felç olur.",SNELL+" – Kraniyal sinir çekirdekleri; "+GRAY)
q(A,"Beyin sapı","Aşağıdakilerden hangisi/hangileri medulla oblongata'da sulcus retroolivaris'ten (posterolateralis) çıkar?<br>I. N. glossopharyngeus<br>II. N. vagus<br>III. N. accessorius'un radix cranialis'i<br>IV. N. hypoglossus",
 "Yalnız I, II ve III",["Yalnız IV","Yalnız I ve II","Yalnız II ve IV","I, II, III ve IV"],
 "IX, X ve XI. kraniyal sinirlerin kranial kökleri oliva'nın arkasındaki sulcus retroolivaris'ten çıkar. N. hypoglossus ise pyramis ile oliva arasındaki sulcus preolivaris'ten (anterolateralis) çıkar.",GRAY+"; "+NET)
q(A,"Kulak anatomi","Aşağıdakilerden hangisi cavitas tympani'nin medial (labirentik) duvarında yer alır?",
 "Promontorium",["Aditus ad antrum mastoideum","Ostium tympanicum tubae auditivae","Eminentia pyramidalis","Tegmen tympani"],
 "Medial duvarda cochlea'nın bazal kıvrımının oluşturduğu promontorium, fenestra vestibuli, fenestra cochleae ve prominentia canalis facialis bulunur. Aditus ad antrum ve eminentia pyramidalis arka duvarda, ostium tympanicum tubae auditivae ön duvarda, tegmen tympani ise tavandadır.",GRAYH+" – Kulak; "+NET)
q(A,"Serebral loblar","Cuneus'u gyrus lingualis'ten ayıran oluk aşağıdakilerden hangisidir?",
 "Sulcus calcarinus",["Sulcus parietooccipitalis","Sulcus cinguli","Sulcus collateralis","Sulcus centralis"],
 "Lobus occipitalis'in medial yüzünde sulcus calcarinus, üstteki cuneus'u alttaki gyrus lingualis'ten ayırır. Sulcus parietooccipitalis ise cuneus'u precuneus'tan ayırır.",GRAY+"; "+SOB)
q(A,"Serebral loblar","Lobus frontalis'i lobus parietalis'ten ayıran yapı aşağıdakilerden hangisidir?",
 "Sulcus centralis",["Sulcus lateralis","Sulcus parietooccipitalis","Sulcus precentralis","Fissura longitudinalis cerebri"],
 "Sulcus centralis (Rolando), önünde gyrus precentralis (lobus frontalis) ve arkasında gyrus postcentralis (lobus parietalis) olmak üzere bu iki lobu ayırır.",GRAY+"; "+NET)
q(A,"Kafa kemikleri","Os temporale aşağıdaki kemiklerden hangisiyle eklem yapmaz?",
 "Os frontale",["Os zygomaticum","Mandibula","Os occipitale","Os parietale"],
 "Os temporale; os parietale, os occipitale, os sphenoidale, os zygomaticum (processus zygomaticus aracılığıyla) ve mandibula (articulatio temporomandibularis) ile eklem yapar. Os frontale ile doğrudan eklem yapmaz.",GRAYH+" – Kafatası; "+SOB)
q(A,"Cerebellum anatomi","Vermis'ten (medial zon) efferent lifler alan ve vestibüler çekirdeklere ve formatio reticularis'e projekte olan serebellar çekirdek hangisidir?",
 "Nucleus fastigii",["Nucleus dentatus","Nucleus emboliformis","Nucleus globosus","Nucleus olivaris inferior"],
 "Vermis korteksi nucleus fastigii'ye projekte olur; bu çekirdek pedunculus cerebellaris inferior aracılığıyla vestibüler çekirdeklere ve formatio reticularis'e lif göndererek aksiyel kas tonusu ve dengeyi düzenler.",SNELL+" – Cerebellum; "+GUY+" – Cerebellum")
q(A,"Kraniyal sinirler – tat","Dilin ön 2/3'ünden alınan tat lifleri, n. lingualis'e hangi sinir aracılığıyla katılır?",
 "Chorda tympani",["N. petrosus major","N. petrosus minor","N. auriculotemporalis","N. alveolaris inferior"],
 "Dilin ön 2/3'ünün tat lifleri n. lingualis ile seyrettikten sonra chorda tympani ile n. facialis'e katılır; hücre gövdeleri ganglion geniculi'dedir. N. lingualis (V3) ise genel duyuyu taşır.",GRAYH+"; "+NET)
q(A,"Göz anatomi","Aşağıdakilerden hangisi/hangileri göz küresinin tunica vasculosa (uvea) tabakasına aittir?<br>I. Choroidea<br>II. Corpus ciliare<br>III. Iris<br>IV. Sclera",
 "Yalnız I, II ve III",["Yalnız I ve IV","Yalnız IV","Yalnız II ve III","I, II, III ve IV"],
 "Tunica vasculosa bulbi (uvea) choroidea, corpus ciliare ve iris'ten oluşur. Sclera ve cornea tunica fibrosa'ya aittir.",GRAYH+" – Göz; "+SOB)
q(A,"Göz anatomi","Humor aquosus aşağıdaki yapılardan hangisi tarafından üretilir?",
 "Processus ciliares epiteli",["Sinus venosus sclerae (Schlemm kanalı)","Corpus vitreum","Iris'in m. dilatator pupillae'si","Choroidea'nın lamina choroidocapillaris'i"],
 "Humor aquosus, processus ciliares'i örten epitel tarafından camera posterior'a salgılanır; pupilladan camera anterior'a geçer, iridokorneal açıdaki trabeküler ağ (Fontana aralıkları) aracılığıyla sinus venosus sclerae'ye drene olur.",GRAYH+" – Göz; "+GUY+" – Göz: optik")
q(A,"MSS venöz kanlanması","V. anastomotica inferior (Labbé veni), v. cerebri media superficialis'i aşağıdakilerden hangisine bağlar?",
 "Sinus transversus",["Sinus sagittalis superior","Sinus rectus","V. cerebri magna (Galen)","Sinus petrosus inferior"],
 "V. cerebri media superficialis'i v. anastomotica superior (Trolard) sinus sagittalis superior'a, v. anastomotica inferior (Labbé) ise sinus transversus'a bağlar.",GRAY+" – Serebral venler; "+NET)
q(A,"İnen-çıkan yollar","Tractus spinocerebellaris posterior cerebellum'a hangi yapı aracılığıyla girer?",
 "Pedunculus cerebellaris inferior",["Pedunculus cerebellaris superior","Pedunculus cerebellaris medius","Velum medullare superius","Crus cerebri"],
 "Tractus spinocerebellaris posterior (nucleus dorsalis/Clarke kökenli) aynı taraf pedunculus cerebellaris inferior ile, tractus spinocerebellaris anterior ise pedunculus cerebellaris superior ile cerebellum'a girer.",SNELL+" – Omurilik yolları; "+GRAY)
q(A,"Serebral loblar – dil alanları","Duyusal (Wernicke) dil alanı aşağıdakilerden hangisinde yer alır?",
 "Gyrus temporalis superior'un arka kısmı",["Gyrus frontalis inferior'un pars triangularis ve pars opercularis'i","Gyrus precentralis","Gyrus parahippocampalis","Cuneus"],
 "Wernicke alanı dominant hemisferde gyrus temporalis superior'un arka bölümünde yer alır. Gyrus frontalis inferior'un pars opercularis ve pars triangularis'i Broca (motor konuşma) alanıdır.",GRAY+"; "+GUY+" – Serebral korteks")
q(A,"Kraniyal sinirler – otonom","Glandula lacrimalis'e giden parasempatik preganglionik lifler hangi ganglionda sinaps yapar?",
 "Ganglion pterygopalatinum",["Ganglion oticum","Ganglion ciliare","Ganglion submandibulare","Ganglion geniculi"],
 "Nucleus salivatorius superior → n. intermedius → n. petrosus major → n. canalis pterygoidei → ganglion pterygopalatinum (sinaps) → n. zygomaticus → n. lacrimalis yolu ile bez innerve edilir. Ganglion geniculi duyusal bir gangliondur ve sinaps içermez.",GRAYH+"; "+NET)
q(A,"Meninksler","Tentorium cerebelli ve falx cerebri'nin duyusal innervasyonunu sağlayan sinir dalı (n. tentorii) hangi sinire aittir?",
 "N. ophthalmicus (V1)",["N. maxillaris (V2)","N. mandibularis (V3)","N. vagus","C2–C3 spinal sinirleri"],
 "Tentorium cerebelli ve falx cerebri'nin arka kısmı n. ophthalmicus'un n. tentorii (meningeal) dalı ile innerve edilir. Fossa cranii posterior'daki duranın tentorium'un altında kalan kısmı ise üst servikal sinirler ve n. vagus ile innerve edilir.",GRAYH+"; "+SNELL)
q(A,"Beyin sapı","Fossa rhomboidea'da colliculus facialis'in altında aşağıdaki çekirdeklerden hangisi bulunur?",
 "Nucleus nervi abducentis",["Nucleus nervi hypoglossi","Nucleus nervi trochlearis","Nucleus dorsalis nervi vagi","Nucleus cochlearis posterior"],
 "Colliculus facialis, pons'un tegmentumunda n. facialis'in motor liflerinin nucleus nervi abducentis'in etrafından dolanmasıyla (genu internum nervi facialis) oluşan kabarıklıktır.",GRAY+"; "+SNELL)
q(A,"Kulak anatomi","Aşağıdakilerden hangisi/hangileri membrana tympani'nin dış (lateral) yüzünün duyusal innervasyonuna katılır?<br>I. N. auriculotemporalis<br>II. R. auricularis n. vagi<br>III. N. tympanicus (IX)<br>IV. N. trochlearis",
 "Yalnız I ve II",["Yalnız III","Yalnız II ve IV","Yalnız I, II ve III","I, II, III ve IV"],
 "Kulak zarının dış yüzü n. auriculotemporalis (V3) ve n. vagus'un ramus auricularis'i ile innerve edilir. İç (mukozal) yüzü ise n. glossopharyngeus'un n. tympanicus dalı ile innerve edilir.",GRAYH+" – Kulak; "+NET)
q(A,"Kafa topografik – foramenler","Aşağıdaki yapılardan hangisi foramen ovale'den geçer?",
 "N. mandibularis",["A. meningea media","N. maxillaris","N. abducens","A. carotis interna"],
 "Foramen ovale'den n. mandibularis, n. petrosus minor ve a. meningea accessoria geçer. A. meningea media foramen spinosum'dan, n. maxillaris foramen rotundum'dan, n. abducens fissura orbitalis superior'dan geçer; a. carotis interna canalis caroticus ile kafatasına girer.",GRAYH+" – Kafa tabanı; "+NET)
q(A,"Dermatomlar","Elin orta parmağı (3. parmak) hangi dermatoma karşılık gelir?",
 "C7",["C5","C6","C8","T1"],
 "Klasik dermatom haritasında başparmak C6, orta parmak C7, küçük parmak C8 dermatomuna aittir.",GRAY+" – Spinal sinirler; "+NET)
q(A,"Talamus","Nucleus dentatus'tan çıkan efferent lifleri alıp primer motor kortekse ileten talamus çekirdeği hangisidir?",
 "Nucleus ventralis lateralis",["Nucleus ventralis posterolateralis","Nucleus anterior thalami","Pulvinar","Corpus geniculatum mediale"],
 "Nucleus dentatus efferentleri pedunculus cerebellaris superior ile çaprazlaşarak karşı taraf nucleus ventralis lateralis'e (ve nucleus ruber'e) ulaşır; buradan area 4 ve 6'ya projeksiyon olur.",SNELL+" – Talamus; "+GUY+" – Cerebellum")
q(A,"MSS arteriyel kanlanması","Aşağıdakilerden hangisi/hangileri sinus cavernosus'un içinden (lümeninden) geçer?<br>I. A. carotis interna<br>II. N. abducens<br>III. N. oculomotorius<br>IV. N. maxillaris",
 "Yalnız I ve II",["Yalnız III ve IV","Yalnız I, II ve III","Yalnız IV","I, II, III ve IV"],
 "A. carotis interna ve n. abducens sinus cavernosus'un içinden geçer. N. oculomotorius, n. trochlearis, n. ophthalmicus ve n. maxillaris ise sinüsün lateral duvarında yer alır.",GRAYH+"; "+NET)
q(A,"MSS arteriyel kanlanması","Aşağıdaki arterlerden hangisi circulus arteriosus cerebri (Willis poligonu) oluşumuna katılmaz?",
 "A. cerebri media",["A. communicans anterior","A. cerebri anterior","A. communicans posterior","A. cerebri posterior"],
 "Willis poligonu; aa. cerebri anteriores, a. communicans anterior, aa. carotides internae, aa. communicantes posteriores ve aa. cerebri posteriores ile oluşur. A. cerebri media halkanın dışında kalan, ICA'nın terminal dalıdır.",GRAY+" – Beynin arterleri; "+NET)
q(A,"Beyin sapı","Aşağıdakilerden hangisi mesencephalon'un ön (ventral) yüzünde yer alır?",
 "Fossa interpeduncularis",["Colliculus superior","Sulcus basilaris","Oliva","Tuberculum gracile"],
 "Mesencephalon'un ventral yüzünde iki crus cerebri ve aralarında n. oculomotorius'un çıktığı fossa interpeduncularis bulunur. Colliculi dorsal yüzde, sulcus basilaris pons'ta, oliva ve tuberculum gracile medulla oblongata'dadır.",GRAY+"; "+SOB)
q(A,"Serebral korteks","Talamustan gelen spesifik duyusal afferentlerin başlıca sonlandığı ve primer duyusal kortekslerde (area 3,1,2 ve 17) özellikle gelişmiş olan kortikal tabaka hangisidir?",
 "Lamina granularis interna (Lamina IV)",["Lamina molecularis (Lamina I)","Lamina pyramidalis externa (Lamina III)","Lamina pyramidalis interna (Lamina V)","Lamina multiformis (Lamina VI)"],
 "Spesifik talamokortikal lifler esas olarak lamina IV'te sonlanır; bu nedenle duyusal (granüler) kortekste lamina IV kalındır. Betz hücrelerinin bulunduğu lamina V ise motor kortekste belirgindir.",GRAY+" – Serebral korteks; "+JUNQ+" – Sinir dokusu")
q(A,"Göz anatomi","Discus nervi optici'nin görme alanında 'kör nokta' oluşturmasının nedeni aşağıdakilerden hangisidir?",
 "Fotoreseptör hücre içermemesi",["Yalnızca koni hücreleri içermesi","Ganglion hücrelerinin kenara itilmesi","Retinanın en kalın bölgesi olması","A. centralis retinae'den kanlanmaması"],
 "Discus nervi optici, ganglion hücre aksonlarının göz küresini terk ettiği yerdir ve fotoreseptör içermez. Yalnızca koni içeren ve ganglion hücrelerinin kenara itildiği bölge fovea centralis'tir.",GRAYH+" – Göz; "+GUY+" – Retina")
q(A,"Kulak anatomi","Cochlea'nın tepesinde scala vestibuli ile scala tympani'nin birleştiği yer aşağıdakilerden hangisidir?",
 "Helicotrema",["Modiolus","Lamina spiralis ossea","Ductus reuniens","Fenestra cochleae"],
 "Scala vestibuli ve scala tympani perilenf içerir ve cochlea'nın apeksinde helicotrema aracılığıyla birbiriyle devam eder. Ductus reuniens, ductus cochlearis'i sacculus'a bağlar.",GRAYH+" – İç kulak; "+NET)

F="Fizyoloji"
q(F,"Ağrı","Hızlı-keskin ağrıyı ileten lif tipi ve bu liflerin omurilikte salgıladığı temel nörotransmitter hangi seçenekte doğru eşleştirilmiştir?",
 "Aδ lifleri – glutamat",["C lifleri – yalnızca substans P","Aβ lifleri – glutamat","Aα lifleri – asetilkolin","B lifleri – noradrenalin"],
 "Hızlı ağrı miyelinli Aδ lifleriyle (6–30 m/s) iletilir ve neospinotalamik yol üzerinden taşınır; uçlarında glutamat salgılanır. Yavaş-kronik ağrı C lifleriyle iletilir; bunlar hem glutamat hem substans P salgılar.",GUY+" – Ağrı duyusu bölümü")
q(F,"Somatik duyu","Yüksek frekanslı titreşimi algılayan, çok hızlı adapte olan reseptör aşağıdakilerden hangisidir?",
 "Pacini cisimciği",["Merkel diski","Ruffini sonlanması","Serbest sinir uçları","Kas iğciği"],
 "Pacini cisimcikleri 30–800 Hz arası titreşimi algılar ve saniyenin küçük bir kesrinde adapte olur. Merkel diskleri ve Ruffini sonlanmaları yavaş adapte olan reseptörlerdir.",GUY+" – Somatik duyular")
q(F,"Tat fizyoloji","Tuzlu tadın algılanmasında başlıca rol oynayan mekanizma aşağıdakilerden hangisidir?",
 "Amiloride duyarlı epitelyal Na⁺ kanallarından (ENaC) Na⁺ girişi",["T1R2/T1R3 G proteinine kenetli reseptörler","T2R reseptörleri ve gustdusin aktivasyonu","Proton (H⁺) kanallarının uyarılması","Glutamat reseptörlerinin (T1R1/T1R3) uyarılması"],
 "Tuzlu tat, Na⁺ iyonlarının ENaC kanallarından girerek tat hücresini depolarize etmesiyle oluşur. Tatlı tat T1R2/T1R3, umami T1R1/T1R3, acı tat T2R reseptörleri, ekşi tat ise H⁺ kanalları ile algılanır.",GUY+" – Tat ve koku")
q(F,"Cerebellum fizyolojisi","Serebellar hemisferlerin lateral zonunun (cerebrocerebellum) temel işlevi aşağıdakilerden hangisidir?",
 "Ardışık hareketlerin planlanması ve zamanlaması",["Vestibüler girdilerle denge kontrolü","Aksiyel kasların tonusunun düzenlenmesi","Göz hareketlerinin vestibüler kontrolü","Gerilme refleksinin oluşturulması"],
 "Cerebrocerebellum serebral korteksle (pons çekirdekleri – nucleus dentatus – talamus – korteks) çalışarak ardışık hareketlerin planlanması ve zamanlamasından sorumludur. Denge ve göz hareketleri vestibulocerebellum'un, aksiyel tonus ise vermis'in işlevidir.",GUY+" – Cerebellum ve bazal gangliyonlar")
q(F,"Görme fizyolojisi","Karanlığa adaptasyonda aşağıdakilerden hangisi meydana gelir?",
 "Çubuk hücrelerinde rodopsin konsantrasyonunun artması",["Pupillanın daralması","Rodopsinin all-trans retinal ve opsine parçalanmasının artması","Retinal ganglion hücrelerinde lateral inhibisyonun kaybolması","Koni hücrelerinin çubuk hücrelerinden daha duyarlı hale gelmesi"],
 "Karanlıkta retinal ve opsinler yeniden ışığa duyarlı pigmentlere (rodopsin) dönüştürülür ve retinanın ışığa duyarlılığı çok büyük ölçüde artar. Pupilla dilatasyonu ve nöral adaptasyon da katkıda bulunur.",GUY+" – Retinanın reseptör ve nöral fonksiyonu")
q(F,"BOS","BOS'un kana geri emiliminin büyük kısmı nerede gerçekleşir?",
 "Araknoid villuslar (granulationes arachnoideae)",["Koroid pleksus","Ependim hücreleri","Aqueductus cerebri","Perivasküler aralıklar"],
 "BOS'un büyük kısmı, venöz sinüslere (özellikle sinus sagittalis superior) uzanan araknoid villuslar aracılığıyla tek yönlü bir valf mekanizmasıyla kana geçer.",GUY+" – Beyin kan akımı, BOS ve beyin metabolizması")
q(F,"Bazal gangliyonlar","Parkinson hastalığında başlıca hangi yapıdaki nöronların dejenerasyonu görülür?",
 "Substantia nigra pars compacta'daki dopaminerjik nöronlar",["Nucleus caudatus'taki GABAerjik nöronlar","Nucleus subthalamicus'taki glutamaterjik nöronlar","Nucleus basalis Meynert'teki kolinerjik nöronlar","Locus coeruleus'taki serotonerjik nöronlar"],
 "Parkinson hastalığında substantia nigra pars compacta'dan striatuma uzanan dopaminerjik nigrostriatal yolun dejenerasyonu vardır. Locus coeruleus noradrenerjik, raphe çekirdekleri serotonerjiktir.",GUY+" – Bazal gangliyonlar")
q(F,"Koku fizyoloji","Koku reseptör hücresinde reseptör potansiyelini güçlendiren olay aşağıdakilerden hangisidir?",
 "Ca²⁺ ile aktive olan Cl⁻ kanallarından Cl⁻ çıkışı",["cAMP düzeyinin azalması","K⁺ kanallarının açılarak K⁺ girişi","Gi proteini aktivasyonu","Na⁺-K⁺ ATPaz inhibisyonu"],
 "Koku molekülü G(olf) proteinine kenetli reseptöre bağlanır, adenilat siklaz aktive olur ve cAMP artar. cAMP kapılı kanallardan Na⁺ ve Ca²⁺ girer; Ca²⁺ ile aktive olan Cl⁻ kanallarından (ANO2) Cl⁻ çıkışı depolarizasyonu güçlendirir.",GUY+" – Tat ve koku")
q(F,"Vestibüler sistem","Asansörde dikey (yukarı-aşağı) lineer ivmelenme en iyi hangi yapı tarafından algılanır?",
 "Sakkulus makulası",["Horizontal yarım daire kanalı","Anterior yarım daire kanalı","Posterior yarım daire kanalı","Koklear tüy hücreleri"],
 "Dik duruşta utrikulus makulası horizontal düzlemde, sakkulus makulası ise vertikal düzlemde yer alır; bu nedenle dikey lineer ivme en iyi sakkulus tarafından algılanır. Yarım daire kanalları açısal (rotasyonel) ivmeyi algılar.",GUY+" – Vestibüler duyular ve denge")
q(F,"Ağrı","Doku hasarının olduğu bölgeyi çevreleyen sağlam dokuda ağrı eşiğinin düşmesine ne ad verilir?",
 "Sekonder hiperaljezi",["Primer hiperaljezi","Allodini","Yansıyan ağrı","Kapı kontrolü"],
 "Primer hiperaljezi hasarlı dokunun kendisinde, sekonder hiperaljezi ise çevredeki hasarsız dokuda ağrıya karşı artmış duyarlılıktır (çoğunlukla santral sensitizasyona bağlı). Allodini normalde ağrısız bir uyaranın ağrı olarak algılanmasıdır.",GUY+" – Ağrı duyusu")
q(F,"Koku fizyoloji","Koku reseptör hücrelerinin aksonları bulbus olfactorius'ta hangi hücrelerle sinaps yapar?",
 "Mitral ve püsküllü (tufted) hücreler",["Granül ve Purkinje hücreleri","Bazal ve destek hücreler","Piramidal ve sepet hücreleri","Amakrin ve horizontal hücreler"],
 "Koku reseptör hücre aksonları bulbus olfactorius'taki glomerüllerde mitral ve püsküllü hücrelerin dendritleriyle sinaps yapar; bu hücrelerin aksonları tractus olfactorius'u oluşturur.",GUY+" – Tat ve koku")
q(F,"İşitme fizyolojisi","Yüksek frekanslı bir ses, baziler membranın en çok hangi bölgesini titreştirir?",
 "Koklea tabanını (oval pencereye yakın bölge)",["Helikotremaya yakın apeks bölgesini","Baziler membranın tüm uzunluğunu eşit olarak","Yalnızca Reissner membranını","Modiolusu"],
 "Yer prensibine göre baziler membranın tabanı kısa ve sert lifler içerir ve yüksek frekanslarda, helikotremaya yakın apeks ise uzun ve esnek lifler içerir ve düşük frekanslarda titreşir.",GUY+" – İşitme duyusu")
q(F,"Kan-beyin bariyeri","Kan-beyin bariyeri bulunmayan ve kandaki toksik maddelere yanıt olarak kusmayı tetikleyen yapı aşağıdakilerden hangisidir?",
 "Area postrema",["Subfornikal organ","Nucleus supraopticus","Corpus pineale","Nucleus tractus solitarius"],
 "Area postrema, ventriculus quartus tabanında yer alan sirkümventriküler bir organdır; kemoreseptör tetik bölge olarak kandaki emetik maddeleri algılar. Subfornikal organ susama ve sıvı dengesinde rol oynar.",GUY+" – Beyin kan akımı, BOS; GİS fizyolojisi – kusma")
q(F,"İşitme yolları","Horizontal düzlemde sesin yönünü, iki kulağa ulaşma zaman farkını değerlendirerek belirleyen çekirdek hangisidir?",
 "Nucleus olivaris superior medialis",["Nucleus olivaris superior lateralis","Colliculus inferior","Nucleus cochlearis dorsalis","Corpus geniculatum mediale"],
 "Medial superior oliva iki kulağa gelen seslerin zaman farkını, lateral superior oliva ise şiddet farkını değerlendirir. Zaman farkı mekanizması özellikle 3000 Hz altındaki seslerde etkilidir.",GUY+" – İşitme duyusu")
q(F,"Cerebellum fizyolojisi","Serebellar kortekse gelen tırmanıcı liflerin (climbing fibers) kaynağı aşağıdakilerden hangisidir?",
 "Nucleus olivaris inferior",["Nuclei pontis","Nucleus vestibularis lateralis","Nucleus dorsalis (Clarke)","Nucleus ruber"],
 "Tırmanıcı lifler yalnızca nucleus olivaris inferior'dan köken alır ve Purkinje hücresiyle güçlü sinaps yaparak kompleks spike oluşturur. Pons, omurilik ve vestibüler kaynaklı lifler yosunsu (mossy) liflerdir.",GUY+" – Cerebellum; "+SNELL)
q(F,"Tat fizyoloji","Primer tat korteksi en olası nerede yer alır?",
 "Insula ön kısmı ve operculum frontale (gyrus postcentralis'in alt ucu)",["Gyrus angularis","Gyrus temporalis transversus","Gyrus precentralis'in üst ucu","Lobus occipitalis'in medial yüzü"],
 "Tat lifleri nucleus tractus solitarius'tan talamusun VPM çekirdeğine, oradan gyrus postcentralis'in alt ucuna, insula ve operkulum bölgesindeki primer tat korteksine ulaşır.",GUY+" – Tat ve koku")
q(F,"İşitme fizyolojisi","Kulak zarı ve kemikçik zinciri, ses dalgalarının basıncını oval pencerede yaklaşık kaç kat artırarak empedans eşleşmesi sağlar?",
 "22",["2","5","100","1000"],
 "Kemikçik zincirinin kaldıraç etkisi (~1,3) ile kulak zarı yüzeyinin oval pencereye oranı (~17) birlikte ses basıncını yaklaşık 22 kat artırır.",GUY+" – İşitme duyusu")
q(F,"Somatik duyu","Aşağıdaki duyulardan hangisi esas olarak anterolateral sistem ile iletilir?",
 "Sıcak ve soğuk (termal) duyusu",["Vibrasyon duyusu","İki nokta ayrımı","Eklem pozisyon duyusu","Hassas dokunmanın lokalizasyonu"],
 "Anterolateral sistem ağrı, ısı, kaba dokunma, kaşıntı ve seksüel duyuları iletir. Vibrasyon, iki nokta ayrımı, pozisyon ve hassas dokunma dorsal kolon-medial lemniskus sistemi ile iletilir.",GUY+" – Somatik duyular")
q(F,"Serebral kan akımı","Aşağıdakilerden hangisi beyin kan akımını en güçlü şekilde artırır?",
 "Arteriyel PCO₂ artışı",["Arteriyel PO₂'nin 100 mmHg'ye yükselmesi","Ortalama arteriyel basıncın 60'tan 120 mmHg'ye çıkması","Sempatik uyarı","Hiperventilasyon"],
 "CO₂, H⁺ oluşumu aracılığıyla serebral damarlarda güçlü vazodilatasyon yapar; PCO₂'nin %70 artışı beyin kan akımını yaklaşık iki katına çıkarır. Ortalama arter basıncı 60–140 mmHg arasında otoregülasyon nedeniyle akım büyük ölçüde sabittir; hiperventilasyon PCO₂'yi düşürerek akımı azaltır.",GUY+" – Beyin kan akımı, BOS ve beyin metabolizması")
q(F,"BOS","Erişkinde günlük BOS üretimi yaklaşık ne kadardır?",
 "500 mL",["50 mL","150 mL","1500 mL","3000 mL"],
 "BOS günde yaklaşık 500 mL üretilir; bu, toplam BOS hacminin (~150 mL) günde 3–4 kez yenilenmesi anlamına gelir. Üretimin büyük kısmı koroid pleksuslardan olur.",GUY+" – Beyin kan akımı, BOS ve beyin metabolizması")
q(F,"Görme fizyolojisi","Işık çubuk hücresine ulaştığında hücrede aşağıdakilerden hangisi meydana gelir?",
 "cGMP azalır, Na⁺ kanalları kapanır ve hücre hiperpolarize olur",["cGMP artar, Na⁺ kanalları açılır ve hücre depolarize olur","cAMP artar ve glutamat salınımı artar","Ca²⁺ girişi artar ve hücre depolarize olur","K⁺ kanalları kapanır ve hücre depolarize olur"],
 "Işık rodopsini aktive eder → transdusin → fosfodiesteraz aktivasyonu → cGMP yıkımı. cGMP kapılı Na⁺ kanalları kapanır, 'karanlık akımı' azalır ve hücre hiperpolarize olur; glutamat salınımı azalır.",GUY+" – Retinanın reseptör ve nöral fonksiyonu")
q(F,"Vestibüler/işitme – tüy hücresi","Tüy hücrelerinde stereosilyaların kinosilyuma (en uzun silyaya) doğru bükülmesi ile ilgili aşağıdakilerden hangisi doğrudur?",
 "Mekanik kapılı kanallardan K⁺ girişi ile depolarizasyon olur",["Na⁺ çıkışı ile hiperpolarizasyon olur","Cl⁻ girişi ile depolarizasyon olur","Nörotransmitter salınımı durur","Afferent sinir liflerinde ateşleme hızı azalır"],
 "Stereosilyaların uzun silyaya doğru bükülmesi uç bağlantılarını gerer ve mekanik kapılı kanallar açılır; K⁺ yüksek endolenften hücreye girer ve depolarizasyon oluşur, nörotransmitter salınımı ve afferent ateşleme artar.",GUY+" – İşitme ve vestibüler duyular")
q(F,"Ağrı – analjezi sistemi","Beynin analjezi sisteminde nucleus raphe magnus'tan omuriliğin arka boynuzuna inen lifler esas olarak hangi nörotransmitteri salgılar?",
 "Serotonin",["Dopamin","Glutamat","Substans P","Asetilkolin"],
 "Periakuaduktal gri madde → nucleus raphe magnus → omurilik arka boynuz yolunda raphe nöronları serotonin salgılar. Serotonin, arka boynuzda enkefalin salgılayan ara nöronları uyararak ağrı liflerinin presinaptik inhibisyonuna yol açar.",GUY+" – Ağrı duyusu")
q(F,"Göz hareketleri – vestibülookuler refleks","Baş sağa döndüğünde gözlerin eşit hızda sola hareket etmesini sağlayan refleksin, vestibüler çekirdekleri göz kası çekirdeklerine bağlayan yolu hangisidir?",
 "Fasciculus longitudinalis medialis",["Lemniscus lateralis","Tractus tectospinalis","Tractus vestibulospinalis lateralis","Fasciculus uncinatus"],
 "Vestibülookuler refleks yarım daire kanallarından gelen sinyallerin vestibüler çekirdekler üzerinden fasciculus longitudinalis medialis ile III, IV ve VI. kraniyal sinir çekirdeklerine iletilmesiyle gerçekleşir.",GUY+" – Vestibüler duyular; "+SNELL)

B="Tıbbi Biyokimya"
q(B,"Monoaminerjik sistem","Serotonin sentezinde hız kısıtlayıcı enzim aşağıdakilerden hangisidir?",
 "Triptofan hidroksilaz",["Aromatik L-aminoasit dekarboksilaz","Monoamin oksidaz A","Tirozin hidroksilaz","Dopamin β-hidroksilaz"],
 "Serotonin, triptofandan tetrahidrobiyopterine (BH₄) bağımlı triptofan hidroksilaz ile 5-hidroksitriptofan, ardından aromatik L-aminoasit dekarboksilaz (PLP bağımlı) ile serotonine dönüşerek sentezlenir. Hız kısıtlayıcı basamak ilk basamaktır.",HARP+" – Aminoasitlerden özel ürünler")
q(B,"Monoaminerjik sistem","Noradrenalinden adrenalin oluşumunu katalizleyen feniletanolamin N-metiltransferaz (PNMT) enziminin metil grubu vericisi aşağıdakilerden hangisidir?",
 "S-adenozilmetiyonin (SAM)",["Tetrahidrofolat","Metilkobalamin","Betain","Kolin"],
 "PNMT, SAM'den aldığı metil grubunu noradrenaline aktararak adrenalin oluşturur. Bu enzim esas olarak adrenal medullada bulunur ve kortizol ile indüklenir.",HARP+" – Katekolamin sentezi")
q(B,"Monoaminerjik sistem","Katekolamin sentezinin hız kısıtlayıcı basamağını katalizleyen enzimin kofaktörü aşağıdakilerden hangisidir?",
 "Tetrahidrobiyopterin (BH₄)",["Piridoksal fosfat","Askorbik asit","Bakır (Cu²⁺)","S-adenozilmetiyonin"],
 "Hız kısıtlayıcı basamak tirozinin DOPA'ya dönüşümüdür; tirozin hidroksilaz BH₄, Fe²⁺ ve O₂ gerektirir. DOPA dekarboksilaz PLP, dopamin β-hidroksilaz askorbat ve Cu²⁺, PNMT ise SAM kullanır.",HARP+" – Katekolamin sentezi")
q(B,"Nörotransmitter metabolizması","Ağır piridoksin (B₆) eksikliği olan bir bebekte konvülsiyon gelişmesinin en olası biyokimyasal nedeni aşağıdakilerden hangisidir?",
 "Glutamat dekarboksilaz aktivitesinin azalmasına bağlı GABA sentezinin azalması",["Tirozin hidroksilaz aktivitesinin artması","Asetilkolinesteraz aktivitesinin azalması","Glutamin sentetaz aktivitesinin artması","Monoamin oksidaz aktivitesinin artması"],
 "GABA, glutamattan PLP'ye bağımlı glutamat dekarboksilaz (GAD) ile sentezlenir. B₆ eksikliğinde inhibitör nörotransmitter GABA azalır ve konvülsiyon eşiği düşer.",HARP+" – Aminoasit metabolizması; Lippincott – Vitaminler")
q(B,"Serebral aminoasit metabolizması","Hiperamonyemide beyinde amonyağın detoksifikasyonu başlıca hangi reaksiyonla gerçekleşir?",
 "Astrositlerde glutamin sentetaz ile glutamatın glutamine dönüşümü",["Nöronlarda üre döngüsü ile üre oluşumu","Oligodendrositlerde karbamoil fosfat sentetaz I aktivitesi","Mikroglialarda arginaz aktivitesi","Nöronlarda glutaminaz ile glutamin yıkımı"],
 "Beyinde tam bir üre döngüsü yoktur; amonyak astrositlerde glutamin sentetaz ile glutamata eklenerek glutamin oluşturulur. Bu sırada α-ketoglutarat ve glutamat havuzunun tükenmesi ve astrosit şişmesi hepatik ensefalopatide rol oynar.",HARP+" – Aminoasit katabolizması ve amonyak")
q(B,"Serebral metabolizma","Uzun süreli açlıkta beynin keton cisimlerini enerji kaynağı olarak kullanmasını sağlayan ve karaciğerde bulunmayan enzim aşağıdakilerden hangisidir?",
 "Süksinil-KoA:asetoasetat KoA transferaz (tioforaz)",["HMG-KoA sentaz","HMG-KoA liyaz","Karnitin palmitoiltransferaz I","Asetil-KoA karboksilaz"],
 "Asetoasetatın asetoasetil-KoA'ya aktivasyonu tioforaz ile yapılır; bu enzim karaciğerde bulunmadığı için karaciğer keton cisimlerini sentezler ama kullanamaz. HMG-KoA sentaz ve liyaz ketogenez enzimleridir.",HARP+" – Yağ asitlerinin oksidasyonu: ketogenez")
q(B,"Görme biyokimyası","Rodopsin molekülünde ışığı absorbe eden ve fotonla izomerize olan kromofor aşağıdakilerden hangisidir?",
 "11-cis retinal",["All-trans retinol","Retinoik asit","β-karoten","11-cis retinol"],
 "Rodopsin, opsin proteini ve ona bağlı 11-cis retinalden oluşur. Foton absorbsiyonu 11-cis retinali all-trans retinale izomerize eder ve metarodopsin II oluşur; transdusin aktive olur.",HARP+" – Yağda çözünen vitaminler: A vitamini; "+GUY)
q(B,"Serebral lipit metabolizması","Tay-Sachs hastalığında nöronlarda biriken lipit ve eksik olan enzim hangi seçenekte doğru verilmiştir?",
 "GM2 gangliozid – heksozaminidaz A",["Glukoserebrozid – β-glukoserebrozidaz","Sfingomiyelin – sfingomiyelinaz","Galaktoserebrozid – galaktoserebrozidaz","Sülfatid – arilsülfataz A"],
 "Tay-Sachs hastalığı lizozomal heksozaminidaz A eksikliğine bağlı GM2 gangliozid birikimidir. Gaucher (glukoserebrozidaz), Niemann-Pick (sfingomiyelinaz), Krabbe (galaktoserebrozidaz) ve metakromatik lökodistrofi (arilsülfataz A) diğer sfingolipidozlardır.",HARP+" – Sfingolipitler ve sfingolipidozlar")
q(B,"Serebral lipit metabolizması – peroksizom","X'e bağlı adrenolökodistrofide temel biyokimyasal bozukluk aşağıdakilerden hangisidir?",
 "Çok uzun zincirli yağ asitlerinin (VLCFA) peroksizoma taşınmasının bozulması",["Mitokondriyal karnitin taşıyıcısının eksikliği","Kısa zincirli yağ asitlerinin β-oksidasyonunun artması","Kolesterol sentezinin artması","Lizozomal sfingomiyelinaz eksikliği"],
 "X-ALD'de peroksizomal membran taşıyıcısı ABCD1 (ALDP) bozuktur; VLCFA'lar (≥C22) peroksizoma alınıp kısaltılamaz, beyin ak maddesinde ve adrenal kortekste birikir.",HARP+" – Yağ asitlerinin oksidasyonu: peroksizomlar")
q(B,"Serebral glukoz metabolizması","Kan-beyin bariyeri endotel hücrelerinde glukozun taşınmasını sağlayan başlıca taşıyıcı aşağıdakilerden hangisidir?",
 "GLUT1",["GLUT2","GLUT4","GLUT5","SGLT1"],
 "Glukoz kan-beyin bariyerini endotel hücrelerindeki (ve astrositlerdeki) GLUT1 ile, nöronlara ise başlıca GLUT3 ile geçer. GLUT4 insüline duyarlıdır (kas, yağ), GLUT2 karaciğer ve pankreas β hücresinde, GLUT5 fruktoz taşıyıcısıdır.",HARP+" – Karbonhidrat metabolizması ve membran taşıyıcıları")
q(B,"Kan-beyin bariyeri – aminoasit taşınması","Tedavi edilmemiş fenilketonüride beyinde serotonin ve dopamin sentezinin azalmasının başlıca nedeni aşağıdakilerden hangisidir?",
 "Yüksek fenilalaninin büyük nötral aminoasit taşıyıcısında (LAT1) triptofan ve tirozinle yarışması",["Fenilalaninin kan-beyin bariyerinden hiç geçememesi","Glutamat dekarboksilazın inhibisyonu","Monoamin oksidaz aktivitesinin azalması","Aromatik L-aminoasit dekarboksilaz geninin mutasyonu"],
 "Fenilalanin, tirozin ve triptofan kan-beyin bariyerini aynı L-tipi büyük nötral aminoasit taşıyıcısı (LAT1) ile geçer. Fenilalaninin çok yüksek olması diğerlerinin beyne alınmasını azaltır ve monoamin sentezi düşer.",HARP+" – Aminoasit metabolizması bozuklukları")

H="Histoloji ve Embriyoloji"
q(H,"Periferik sinir histolojisi","Periferik sinirlerde kan-sinir bariyerinin oluşmasından esas olarak sorumlu yapı aşağıdakilerden hangisidir?",
 "Perinöryum hücreleri arasındaki sıkı bağlantılar",["Epinöryumdaki fibroblastlar","Endonöryumdaki retiküler lifler","Schwann hücrelerinin bazal laminası","Ranvier düğümleri"],
 "Perinöryum, birbirine sıkı bağlantılarla bağlanmış yassı epiteloid hücre katmanlarından oluşur ve fasikülleri sarar; bu yapı ile endonöryal kapillerlerin endoteli birlikte kan-sinir bariyerini oluşturur.",JUNQ+" – Sinir dokusu ve sinir sistemi")
q(H,"Deri histolojisi","Epidermiste yerleşik, Birbeck granülleri içeren ve antijen sunan hücre aşağıdakilerden hangisidir?",
 "Langerhans hücresi",["Merkel hücresi","Melanosit","Keratinosit","Mast hücresi"],
 "Langerhans hücreleri kemik iliği kökenli dendritik hücrelerdir; özellikle stratum spinosum'da bulunurlar, raket şeklindeki Birbeck granülleri ile tanınırlar ve antijenleri lenf düğümlerindeki T lenfositlere sunarlar.",JUNQ+" – Deri")
q(H,"Deri histolojisi","Aşağıdaki epidermis tabakalarından hangisi yalnızca kalın deride (avuç içi, ayak tabanı) belirgin olarak bulunur?",
 "Stratum lucidum",["Stratum basale","Stratum spinosum","Stratum granulosum","Stratum corneum"],
 "Stratum lucidum, stratum granulosum ile stratum corneum arasında yer alan, çekirdek ve organel içermeyen, eozinofilik ince bir tabakadır ve yalnızca kalın deride belirgindir.",JUNQ+" – Deri")
q(H,"Beyindeki hücreler","Aşağıdaki glia hücrelerinden hangisi nöroektoderm kökenli değildir?",
 "Mikroglia",["Astrosit","Oligodendrosit","Ependim hücresi","Tanisit"],
 "Mikroglialar, embriyonik dönemde vitellus kesesi kökenli mezodermal (mononükleer fagositik) öncüllerden gelir. Astrosit, oligodendrosit, ependim hücresi ve tanisit nöral tüp nöroepitelinden köken alır.",JUNQ+" – Sinir dokusu; "+LANG+" – Merkezi sinir sistemi")
q(H,"Cerebellum histoloji","Serebellar korteksin granüler tabakasında yosunsu (mossy) lif uçları, granül hücre dendritleri ve Golgi hücre aksonlarının oluşturduğu sinaptik kompleksin adı nedir?",
 "Serebellar glomerulus",["Pinceau (fırça) yapısı","Ranvier düğümü","Paralel lif sinapsı","Nissl cisimciği"],
 "Serebellar glomerulus, granüler tabakada yosunsu lif rozetinin granül hücre dendritleri ve Golgi hücresi akson uçlarıyla glial kılıf içinde yaptığı karmaşık sinapstır.",JUNQ+" – Sinir dokusu ve sinir sistemi")
q(H,"BOS – koroid pleksus histolojisi","Koroid pleksusta BOS'u salgılayan epitel ile ilgili aşağıdakilerden hangisi doğrudur?",
 "Ependim kökenli tek katlı kübik epiteldir ve hücreler arası sıkı bağlantılar kan-BOS bariyerini oluşturur",["Çok katlı yassı epiteldir ve keratin içerir","Araknoid kökenli mezotelyumdur","Fenestralı kapillerlerin endoteli BOS'u doğrudan salgılar","Oligodendrosit kökenli olup miyelin üretir"],
 "Koroid pleksus, pia materden köken alan fenestralı kapillerler içeren gevşek bağ dokusunun üzerini örten, ependim kökenli tek katlı kübik epitelden oluşur. Epitel hücreleri arasındaki sıkı bağlantılar kan-BOS bariyerini oluşturur.",JUNQ+" – Sinir dokusu ve sinir sistemi")
q(H,"Embriyoloji – nöral tüp","Kaudal (posterior) nöroporun kapanmaması aşağıdaki anomalilerden hangisine yol açar?",
 "Spina bifida (meningomiyelosel / miyeloşizis)",["Anensefali","Hidrosefali","Holoprosensefali","Dandy-Walker malformasyonu"],
 "Kranial nöropor yaklaşık 25. günde, kaudal nöropor yaklaşık 28. günde kapanır. Kaudal nöroporun kapanmaması spina bifida (en ağır formu miyeloşizis), kranial nöroporun kapanmaması ise anensefali ile sonuçlanır.",LANG+" – Merkezi sinir sistemi")
q(H,"Embriyoloji – omurilik","Gelişmekte olan omurilikte sulcus limitans'ın ventralinde kalan ve motor nöronları oluşturan yapı aşağıdakilerden hangisidir?",
 "Bazal plak",["Alar plak","Tavan plağı","Marjinal zon","Nöral krest"],
 "Manto tabakasının ventral kalınlaşması olan bazal plak ön ve yan boynuz motor nöronlarını, dorsal kalınlaşma olan alar plak ise arka boynuzun duyusal ara nöronlarını oluşturur; ikisini sulcus limitans ayırır.",LANG+" – Merkezi sinir sistemi")
q(H,"Embriyoloji – beyin vezikülleri","Aşağıdakilerden hangisi/hangileri diencephalon'dan gelişir?<br>I. Retina<br>II. Thalamus<br>III. Neurohypophysis<br>IV. Cerebellum",
 "Yalnız I, II ve III",["Yalnız II","Yalnız I ve IV","Yalnız III ve IV","I, II, III ve IV"],
 "Diencephalon'dan thalamus, hypothalamus, epithalamus (epifiz), neurohypophysis ve optik vezikül aracılığıyla retina ve n. opticus gelişir. Cerebellum metencephalon'un alar plaklarından (rombik dudaklar) gelişir.",LANG+" – Merkezi sinir sistemi")
q(H,"Embriyoloji – nöral krest","Aşağıdakilerden hangisi nöral krest kökenli değildir?",
 "Oligodendrosit",["Schwann hücresi","Melanosit","Spinal (arka kök) gangliyon nöronları","Adrenal medulla kromaffin hücreleri"],
 "Nöral krest; duyusal ve otonom gangliyon nöronları, Schwann ve satellit hücreleri, melanositler, adrenal medulla, leptomeninksler ve kraniyofasiyal mezenkimin bir kısmını oluşturur. Oligodendrositler nöral tüp nöroepitelinden köken alır.",LANG+" – Merkezi sinir sistemi ve nöral krest")

P="Tıbbi Farmakoloji"
q(P,"Otonom sinir sistemine etkili ilaçlar","Göz dibi muayenesinde akomodasyonu (yakın görmeyi) bozmadan midriyazis sağlamak için tercih edilebilecek ilaç aşağıdakilerden hangisidir?",
 "Fenilefrin",["Atropin","Tropikamid","Pilokarpin","Timolol"],
 "Fenilefrin α1 agonisttir; m. dilatator pupillae'yi kasarak midriyazis yapar, siliyer kası etkilemediği için sikloplejiye yol açmaz. Atropin ve tropikamid muskarinik antagonisttir ve midriyazis ile birlikte siklopleji yapar; pilokarpin miyozis yapar.",KATZ+" – Adrenoseptör agonistleri ve kolinoseptör blokerleri")
q(P,"Genel anestezikler","Kan/gaz partisyon katsayısı düşük olan bir inhalasyon anesteziği için aşağıdakilerden hangisi doğrudur?",
 "İndüksiyon ve derlenme hızlıdır",["Potensi yüksektir","MAK değeri düşüktür","Karaciğerde yoğun metabolize olur","Kanda çok çözünür ve beyin parsiyel basıncı geç yükselir"],
 "Kanda az çözünen (düşük kan/gaz katsayılı) ajanlarda (örn. desfluran, nitröz oksit) arteriyel ve beyin parsiyel basıncı hızla yükselir, bu nedenle indüksiyon ve derlenme hızlıdır. Potens MAK ile ters orantılıdır ve yağ çözünürlüğü ile ilişkilidir.",KATZ+" – Genel anestezikler")
q(P,"Otonom sinir sistemine etkili ilaçlar","Glokom tedavisinde kullanılan latanoprostun göz içi basıncını düşürme mekanizması aşağıdakilerden hangisidir?",
 "Uveoskleral dışa akımı artırması",["Siliyer epitelde humor aquosus yapımını β-blokajla azaltması","Karbonik anhidrazı inhibe etmesi","Siliyer kası kasarak trabeküler akımı artırması","Pupillayı dilate etmesi"],
 "Latanoprost bir PGF2α analoğudur ve uveoskleral dışa akımı artırır. Timolol (β-blokör) ve dorzolamid (karbonik anhidraz inhibitörü) humor aquosus yapımını azaltır; pilokarpin siliyer kası kasarak trabeküler dışa akımı artırır.",KATZ+" – Otonom ilaçlar: glokom tedavisi")
q(P,"Genel anestezikler","NMDA reseptör antagonisti olan, dissosiyatif anestezi oluşturan ve kan basıncı ile kalp hızını artırabilen intravenöz anestezik aşağıdakilerden hangisidir?",
 "Ketamin",["Propofol","Tiyopental","Midazolam","Etomidat"],
 "Ketamin NMDA reseptörlerini bloke eder; güçlü analjezi ve dissosiyatif anestezi yapar, sempatik uyarı ile kan basıncı ve kalp hızını artırır. Propofol, tiyopental, midazolam ve etomidat başlıca GABA-A reseptörü üzerinden etki eder.",KATZ+" – Genel anestezikler")
q(P,"Lokal anestezikler","Lokal anesteziklerin temel etki mekanizması aşağıdakilerden hangisidir?",
 "Voltaj kapılı Na⁺ kanallarını hücre içi taraftan bloke etmeleri",["K⁺ kanallarını açarak hiperpolarizasyon yapmaları","GABA-A reseptörlerini aktive etmeleri","Asetilkolin salınımını presinaptik olarak engellemeleri","Na⁺-K⁺ ATPaz pompasını inhibe etmeleri"],
 "Lokal anestezikler membranı noniyonize formda geçer, hücre içinde iyonize olan form voltaj kapılı Na⁺ kanalına içeriden bağlanır. Etki kullanıma bağımlıdır (sık ateşleyen lifler daha duyarlıdır). Asidik (enfekte) dokuda noniyonize form azaldığından etkinlik düşer.",KATZ+" – Lokal anestezikler")
q(P,"Genel anestezikler – yan etki","Süksinilkolin ve sevofluran ile anestezi uygulanan bir hastada masseter rijiditesi, hızla yükselen vücut ısısı, hiperkapni ve taşikardi gelişiyor. Bu durumda ilk tercih edilmesi gereken ilaç hangisidir?",
 "Dantrolen",["Neostigmin","Propranolol","Atropin","Fizostigmin"],
 "Tablo malign hipertermidir; genellikle iskelet kası ryanodin reseptörü (RyR1) mutasyonu ile ilişkilidir. Dantrolen, RyR1'i bloke ederek sarkoplazmik retikulumdan Ca²⁺ salınımını azaltır.",KATZ+" – İskelet kası gevşeticileri / Genel anestezikler")
q(P,"Otonom sinir sistemine etkili ilaçlar","Klonidinin antihipertansif etkisi esas olarak hangi mekanizma ile oluşur?",
 "Beyin sapında α2 adrenerjik reseptörleri uyararak sempatik çıkışı azaltması",["Periferik α1 reseptörlerini bloke etmesi","β1 reseptörlerini bloke etmesi","Vezikül monoamin taşıyıcısını inhibe etmesi","Anjiyotensin dönüştürücü enzimi inhibe etmesi"],
 "Klonidin santral α2 agonistidir; beyin sapındaki vazomotor merkezde sempatik çıkışı azaltır. Ani kesilmesinde rebound hipertansiyon görülebilir.",KATZ+" – Adrenoseptör agonistleri ve antihipertansif ilaçlar")
q(P,"Otonom sinir sistemine etkili ilaçlar","Organofosfat insektisit ile zehirlenen bir hastada miyozis, bradikardi, bronkore ve kas fasikülasyonları vardır. Atropine ek olarak asetilkolinesterazı yeniden aktive etmek için verilen ilaç hangisidir?",
 "Pralidoksim",["Neostigmin","Fizostigmin","Pilokarpin","Edrofonyum"],
 "Organofosfatlar asetilkolinesterazı fosforilleyerek irreversibl inhibe eder. Pralidoksim, enzim 'yaşlanmadan' önce fosfat grubunu uzaklaştırarak enzimi reaktive eder; atropin muskarinik etkileri antagonize eder ancak nikotinik (kas) etkileri düzeltmez.",KATZ+" – Kolinoseptör aktive eden ve kolinesteraz inhibitörü ilaçlar")
q(P,"Otonom sinir sistemine etkili ilaçlar","Vezikül monoamin taşıyıcısını (VMAT) irreversibl olarak inhibe ederek adrenerjik sinir uçlarındaki noradrenalin depolarını boşaltan ilaç aşağıdakilerden hangisidir?",
 "Rezerpin",["Amfetamin","Kokain","Guanetidin","Metildopa"],
 "Rezerpin VMAT'ı bloke ederek monoaminlerin veziküllere alınmasını engeller; sitoplazmadaki monoaminler MAO ile yıkılır ve depolar boşalır. Kokain NET'i bloke eder, amfetamin ise noradrenalin salınımını artırır.",KATZ+" – Otonom farmakolojiye giriş; Antihipertansifler")
q(P,"İlaçların beyne geçişi","Parkinson tedavisinde levodopanın karbidopa ile birlikte verilmesinin temel nedeni aşağıdakilerden hangisidir?",
 "Karbidopanın kan-beyin bariyerini geçmeden periferde dopa dekarboksilazı inhibe ederek beyne ulaşan levodopa miktarını artırması",["Karbidopanın dopamin reseptörlerini doğrudan uyarması","Karbidopanın MAO-B'yi inhibe etmesi","Karbidopanın P-glikoproteini inhibe ederek dopaminin beyne geçişini sağlaması","Karbidopanın COMT'yi santral olarak inhibe etmesi"],
 "Dopamin kan-beyin bariyerini geçemez; levodopa ise LAT1 taşıyıcısıyla geçer. Karbidopa kan-beyin bariyerini geçmez ve periferik aromatik L-aminoasit dekarboksilazı inhibe eder; böylece levodopanın periferde dopamine dönüşümü ve buna bağlı bulantı-kusma gibi yan etkiler azalır, beyne ulaşan miktar artar.",KATZ+" – Parkinsonizm ve hareket bozuklukları tedavisi")

N="Nöroloji"
q(N,"Beyin sapı sendromları","Sağda pitozis, midriyazis ve gözün dışa-aşağı deviasyonu ile solda hemipleji saptanan bir hastada lezyon en olası nerededir?",
 "Sağ mesencephalon ventral kısmı (Weber sendromu)",["Sol pons tabanı","Sağ medulla oblongata lateral kısmı","Sol capsula interna","Sağ serebellar hemisfer"],
 "Weber sendromunda mesencephalon'un ventralinde aynı taraf n. oculomotorius lifleri ve crus cerebri'deki kortikospinal lifler etkilenir: ipsilateral III. sinir felci + kontralateral hemipleji. Çoğunlukla a. cerebri posterior'un paramedian dallarının tıkanmasıyla oluşur.",ADAMS+" – Beyin sapı vasküler sendromları")
q(N,"Motor sistem – üst/alt motor nöron","Aşağıdakilerden hangisi/hangileri üst motor nöron lezyonu bulgusudur?<br>I. Babinski işareti<br>II. Spastisite<br>III. Fasikülasyon<br>IV. Derin tendon reflekslerinde artış",
 "Yalnız I, II ve IV",["Yalnız III","Yalnız I ve III","Yalnız II ve III","I, II, III ve IV"],
 "Üst motor nöron lezyonunda spastisite, hiperrefleksi, klonus ve Babinski işareti görülür. Fasikülasyon, belirgin atrofi ve hipotoni alt motor nöron lezyonunun bulgularıdır.",ADAMS+" – Motor felç")
q(N,"Kognitif fonksiyonlar – afazi","Akıcı fakat anlamsız konuşan, söyleneni anlamayan ve kelime tekrarlayamayan bir hastada lezyon en olası nerededir?",
 "Dominant hemisferde gyrus temporalis superior'un arka kısmı",["Dominant hemisferde gyrus frontalis inferior","Fasciculus arcuatus (izole)","Nondominant hemisferde lobus parietalis","Sağ gyrus precentralis"],
 "Tablo Wernicke (duyusal) afazisidir: akıcı, parafazik konuşma, bozulmuş anlama ve tekrarlama. Broca afazisinde konuşma akıcı değildir ancak anlama görece korunur; iletim afazisinde ise anlama korunur, tekrarlama belirgin bozuktur.",ADAMS+" – Afaziler; "+GUY)
q(N,"Duyu muayenesi – omurilik lezyonları","Sağ tarafta T10 altında kas güçsüzlüğü ile vibrasyon ve pozisyon duyusu kaybı, sol tarafta ise aynı seviyenin altında ağrı ve ısı duyusu kaybı olan bir hastada en olası tanı nedir?",
 "Sağ omurilik hemiseksiyonu (Brown-Séquard sendromu)",["Santral kord sendromu","Anterior spinal arter sendromu","Distal simetrik polinöropati","Sol omurilik hemiseksiyonu"],
 "Brown-Séquard sendromunda lezyon tarafında kortikospinal yol ve dorsal kolonlar, karşı tarafta ise (omurilikte çaprazlaştığı için) spinotalamik yol etkilenir.",ADAMS+" – Omurilik hastalıkları; "+SNELL)
q(N,"Hareket bozuklukları","Ani başlayan, sol kol ve bacakta proksimal ağırlıklı, geniş amplitüdlü, savurucu istemsiz hareketleri olan bir hastada lezyon en olası nerededir?",
 "Sağ nucleus subthalamicus",["Sol nucleus subthalamicus","Sağ substantia nigra pars compacta","Sol nucleus dentatus","Sağ gyrus postcentralis"],
 "Hemiballismus genellikle karşı taraf nucleus subthalamicus'un (çoğunlukla lakuner enfarkt ile) lezyonunda ortaya çıkar; subtalamik çekirdeğin globus pallidus internus üzerindeki uyarıcı etkisinin kaybı talamokortikal yolun disinhibisyonuna yol açar.",ADAMS+" – Bazal gangliyon hastalıkları; "+GUY)

BF="Biyofizik"
q(BF,"Mercekler – gözün optiği","Odak uzaklığı 25 cm olan ince yakınsak bir merceğin kırma gücü kaç diyoptridir?",
 "+4 D",["+0,25 D","+2,5 D","−4 D","+25 D"],
 "Kırma gücü (D) = 1 / odak uzaklığı (metre). 1 / 0,25 m = +4 D. Yakınsak mercekler pozitif, ıraksak mercekler negatif diyoptri değerine sahiptir.",GUY+" – Göz: I. Görmenin optiği")
q(BF,"Ses biyofiziği","Bir sesin şiddeti (intensitesi) 100 kat artırılırsa ses şiddeti düzeyi kaç desibel artar?",
 "20 dB",["2 dB","10 dB","40 dB","100 dB"],
 "Ses şiddet düzeyi L = 10·log(I/I₀) dB'dir. Şiddetin 100 kat artması 10·log(100) = 20 dB artış demektir. Ses basıncı için 20·log formülü kullanılır.",GUY+" – İşitme duyusu (desibel birimi)")

K="Kulak Burun Boğaz Hastalıkları"
q(K,"İşitme kaybı – akort çatalı testleri","Sağ kulakta iletim tipi işitme kaybı olan bir hastada akort çatalı testlerinin beklenen sonucu aşağıdakilerden hangisidir?",
 "Rinne sağda negatif, Weber sağa lateralize",["Rinne sağda pozitif, Weber sola lateralize","Rinne iki tarafta negatif, Weber ortada","Rinne sağda negatif, Weber sola lateralize","Rinne sağda pozitif, Weber ortada"],
 "İletim tipi kayıpta etkilenen kulakta kemik yolu hava yolundan daha iyidir (Rinne negatif) ve Weber testinde ses hasta kulağa lateralize olur. Sensörinöral kayıpta ise Rinne pozitif kalır ve Weber sağlam kulağa lateralize olur.",CUMM+" – Klinik işitme değerlendirmesi")
