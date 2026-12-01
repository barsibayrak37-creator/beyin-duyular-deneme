from sorular import GRAY,GRAYH,NET,SOB,SNELL,GUY,HARP,JUNQ,LANG,KATZ,ADAMS,CUMM
Q=[]
def q(dept,topic,stem,correct,dis,expl,src): Q.append(dict(dept=dept,topic=topic,stem=stem,correct=correct,dis=dis,expl=expl,src=src))
A="Anatomi"
q(A,"Koku anatomi","Fila olfactoria kafa boşluğuna aşağıdaki yapılardan hangisi aracılığıyla girer?",
 "Lamina cribrosa ossis ethmoidalis",["Foramen caecum","Canalis opticus","Foramen rotundum","Fissura orbitalis superior"],
 "Koku epitelindeki reseptör hücrelerin aksonları (fila olfactoria) os ethmoidale'nin lamina cribrosa'sındaki deliklerden geçerek bulbus olfactorius'ta sonlanır. Lamina cribrosa kırıklarında anozmi ve BOS rinoresi görülebilir.",GRAYH+" – Kafa tabanı; "+NET)
q(A,"Kraniyal sinirler","Beyin sapının arka (dorsal) yüzünden çıkan tek kraniyal sinir aşağıdakilerden hangisidir?",
 "N. trochlearis",["N. oculomotorius","N. abducens","N. trigeminus","N. hypoglossus"],
 "N. trochlearis, mesencephalon'un dorsal yüzünden colliculus inferior'un hemen altından çıkar, çekirdeğinden çıkan lifler çaprazlaşır. Aynı zamanda en ince ve kafa içi seyri en uzun kraniyal sinirdir.",GRAY+"; "+NET)
q(A,"Cerebellum anatomi","Parmak-burun testinde sağ elinde dismetri ve intansiyonel tremor, sağda disdiadokokinezi saptanan bir hastada lezyon en olası nerededir?",
 "Sağ serebellar hemisfer (neocerebellum)",["Sol serebellar hemisfer","Lobus flocculonodularis","Sol nucleus ruber","Sol gyrus precentralis"],
 "Serebellar hemisfer lezyonları aynı taraf (ipsilateral) ekstremitede bulgu verir; çünkü serebellar efferentler çift çaprazlaşma yapar (pedunculus cerebellaris superior decussatio'su ve tractus corticospinalis'in çaprazlaşması). Dismetri, intansiyonel tremor ve disdiadokokinezi neocerebellum bulgularıdır.",SNELL+" – Cerebellum; "+GRAY)
q(A,"Cerebellum anatomi","Pedunculus cerebellaris medius'u oluşturan lifler aşağıdakilerden hangisidir?",
 "Nuclei pontis'ten gelen pontoserebellar lifler",["Tractus spinocerebellaris posterior lifleri","Nucleus dentatus'un efferent lifleri","Tractus olivocerebellaris lifleri","Tractus vestibulocerebellaris lifleri"],
 "Pedunculus cerebellaris medius en kalın serebellar pedinküldür ve yalnızca karşı taraf nuclei pontis'ten gelen pontoserebellar (kortikopontoserebellar yolun ikinci nöronu) lifleri içerir. Olivoserebellar ve posterior spinoserebellar lifler pedunculus inferior'dan girer, dentat efferentleri pedunculus superior'dan çıkar.",GRAY+"; "+SNELL)
q(A,"Limbik sistem","Aşağıdakilerden hangisi/hangileri limbik sisteme ait yapılardandır?<br>I. Hippocampus<br>II. Corpus amygdaloideum<br>III. Gyrus cinguli<br>IV. Gyrus precentralis",
 "Yalnız I, II ve III",["Yalnız IV","Yalnız I ve II","Yalnız II ve IV","I, II, III ve IV"],
 "Limbik sistem hippocampus, gyrus dentatus, gyrus parahippocampalis, gyrus cinguli, corpus amygdaloideum, corpus mamillare ve nucleus anterior thalami gibi yapıları içerir. Gyrus precentralis primer motor korteksidir.",SNELL+" – Limbik sistem; "+GRAY)
q(A,"Bazal çekirdekler","Nucleus lentiformis aşağıdaki yapılardan hangileri tarafından oluşturulur?",
 "Putamen ve globus pallidus",["Nucleus caudatus ve putamen","Nucleus caudatus ve globus pallidus","Claustrum ve putamen","Corpus amygdaloideum ve nucleus caudatus"],
 "Nucleus lentiformis lateralde putamen ve medialde globus pallidus'tan oluşur. Nucleus caudatus ve putamen birlikte striatum (neostriatum) adını alır.",GRAY+" – Bazal çekirdekler; "+NET)
q(A,"İnen-çıkan yollar","Tractus corticospinalis capsula interna'nın hangi bölümünden geçer?",
 "Crus posterius",["Crus anterius","Genu","Pars retrolentiformis","Pars sublentiformis"],
 "Kortikonükleer lifler capsula interna'nın genu'sundan, kortikospinal lifler ise crus posterius'tan geçer. Pars retrolentiformis'ten radiatio optica, pars sublentiformis'ten radiatio acustica geçer.",GRAY+"; "+SNELL)
q(A,"Serebral loblar","Primer somatosensoriyel korteks (Brodmann area 3, 1, 2) aşağıdakilerden hangisinde yer alır?",
 "Gyrus postcentralis",["Gyrus precentralis","Gyrus supramarginalis","Gyrus temporalis superior","Gyrus frontalis superior"],
 "Gyrus postcentralis, sulcus centralis'in arkasında lobus parietalis'te yer alır ve vücudun karşı yarısından gelen somatik duyuları alır (duyusal homunkulus).",GRAY+"; "+GUY+" – Somatik duyular")
q(A,"Serebral loblar","Aşağıdakilerden hangisi lobus temporalis'te yer almaz?",
 "Gyrus angularis",["Gyrus temporalis transversus","Uncus","Gyrus parahippocampalis","Gyrus occipitotemporalis lateralis"],
 "Gyrus angularis sulcus temporalis superior'un arka ucunu çevreler ve lobulus parietalis inferior'a, yani lobus parietalis'e aittir. Diğerleri lobus temporalis'in lateral, superior veya inferior-medial yüzlerinde yer alır.",GRAY+"; "+SOB)
q(A,"Talamus","Corpus mamillare'den tractus mamillothalamicus aracılığıyla lif alan ve gyrus cinguli'ye projekte olan talamus çekirdeği hangisidir?",
 "Nucleus anterior thalami",["Nucleus ventralis lateralis","Nucleus ventralis posteromedialis","Pulvinar","Nucleus medialis dorsalis"],
 "Nucleus anterior thalami, Papez devresinin bir parçasıdır: hippocampus → fornix → corpus mamillare → tractus mamillothalamicus → nucleus anterior thalami → gyrus cinguli.",SNELL+" – Talamus ve limbik sistem; "+GRAY)
q(A,"Ventrikül sistemi – BOS","Aqueductus cerebri (Sylvius) hangi ventrikülleri birbirine bağlar?",
 "Ventriculus tertius ve ventriculus quartus",["Ventriculi laterales ve ventriculus tertius","Ventriculus quartus ve canalis centralis","İki ventriculus lateralis","Ventriculus quartus ve cisterna magna"],
 "Aqueductus cerebri mesencephalon içinden geçerek ventriculus tertius'u ventriculus quartus'a bağlar. Darlığı (aquadukt stenozu) lateral ve üçüncü ventriküllerin genişlediği obstrüktif hidrosefaliye yol açar.",GRAY+"; "+NET)
q(A,"Kraniyal sinirler – motor paralizi","Dili dışarı çıkardığında dil sola deviye olan, dilin sol yarısında atrofi ve fasikülasyonlar bulunan hastada lezyon nerededir?",
 "Sol n. hypoglossus (alt motor nöron)",["Sağ n. hypoglossus","Sol tractus corticonuclearis","Sağ tractus corticonuclearis","Sol n. glossopharyngeus"],
 "Alt motor nöron lezyonunda aynı taraf dil kaslarında atrofi ve fasikülasyon olur ve sağlam taraftaki m. genioglossus dili felçli tarafa iter; bu yüzden dil lezyon tarafına deviye olur. Üst motor nöron lezyonunda ise atrofi olmaz ve dil karşı tarafa deviye olur.",SNELL+" – Kraniyal sinirler; "+GRAYH)
q(A,"Beyin sapı","Aşağıdaki kraniyal sinirlerden hangisi medulla oblongata'da pyramis ile oliva arasındaki sulcus preolivaris'ten (anterolateralis) çıkar?",
 "N. hypoglossus",["N. vagus","N. glossopharyngeus","N. accessorius","N. facialis"],
 "N. hypoglossus sulcus preolivaris'ten bir dizi kökçük şeklinde çıkar. N. glossopharyngeus, n. vagus ve n. accessorius'un kranial kökü sulcus retroolivaris'ten çıkar; n. facialis ponto-medüller oluktan çıkar.",GRAY+"; "+NET)
q(A,"Kulak anatomi","Cavitas tympani'yi fossa cranii media'dan ayıran ince kemik lamina aşağıdakilerden hangisidir?",
 "Tegmen tympani",["Promontorium","Paries jugularis","Eminentia pyramidalis","Prominentia canalis facialis"],
 "Tegmen tympani os temporale'nin pars petrosa'sına ait ince bir kemik tabakasıdır ve orta kulağın tavanını oluşturur. Orta kulak enfeksiyonları buradan orta kafa çukuruna yayılabilir (menenjit, temporal lob apsesi). Taban (paries jugularis) v. jugularis interna'nın bulbus'u ile komşudur.",GRAYH+" – Kulak; "+NET)
q(A,"Serebral loblar","Hemisferin medial yüzünde lobus parietalis'i lobus occipitalis'ten ayıran oluk aşağıdakilerden hangisidir?",
 "Sulcus parietooccipitalis",["Sulcus calcarinus","Sulcus cinguli","Sulcus centralis","Sulcus collateralis"],
 "Sulcus parietooccipitalis, medial yüzde precuneus (lobus parietalis) ile cuneus'u (lobus occipitalis) ayırır. Sulcus calcarinus ise lobus occipitalis içinde cuneus ile gyrus lingualis arasında yer alır.",GRAY+"; "+SOB)
q(A,"Serebral loblar","Sulcus lateralis'in derininde yer alan ve frontal, parietal ve temporal operkulumlarla örtülen lob aşağıdakilerden hangisidir?",
 "Lobus insularis",["Lobus limbicus","Lobus occipitalis","Lobulus paracentralis","Precuneus"],
 "Insula, sulcus lateralis'in tabanında gizli kalan kortikal alandır; üzeri frontal, frontoparietal ve temporal operkulumlarla örtülüdür ve sulcus circularis insulae ile çevrilidir. Tat, visseral duyu ve otonom fonksiyonlarla ilişkilidir.",GRAY+"; "+NET)
q(A,"Kafa kemikleri","Foramen rotundum aşağıdaki kemiklerden hangisinde bulunur?",
 "Os sphenoidale",["Os temporale","Os occipitale","Os ethmoidale","Os frontale"],
 "Foramen rotundum, foramen ovale ve foramen spinosum os sphenoidale'nin ala major'unda yer alır. Foramen rotundum'dan n. maxillaris geçerek fossa pterygopalatina'ya ulaşır.",GRAYH+" – Kafatası; "+SOB)
q(A,"Cerebellum anatomi","Nucleus emboliformis ve nucleus globosus birlikte hangi adla anılır?",
 "Nucleus interpositus",["Nucleus dentatus","Nucleus fastigii","Nucleus olivaris accessorius","Nucleus vestibularis"],
 "Nucleus emboliformis ve nucleus globosus birlikte nucleus interpositus olarak adlandırılır; serebellar korteksin intermediate (paravermal) zonundan lif alır ve pedunculus cerebellaris superior ile karşı taraf nucleus ruber'e projekte olur.",SNELL+" – Cerebellum; "+GUY+" – Cerebellum")
q(A,"Kraniyal sinirler – otonom","Glandula submandibularis ve glandula sublingualis'in parasempatik (salgılatıcı) innervasyonu hangi sinir tarafından sağlanır?",
 "N. facialis (chorda tympani – ganglion submandibulare)",["N. glossopharyngeus (n. petrosus minor – ganglion oticum)","N. vagus","N. trigeminus'un motor kökü","N. hypoglossus"],
 "Preganglionik lifler nucleus salivatorius superior'dan çıkar, n. intermedius ve chorda tympani ile n. lingualis'e katılır ve ganglion submandibulare'de sinaps yapar. Glandula parotidea ise n. glossopharyngeus (n. petrosus minor – ganglion oticum) ile innerve edilir.",GRAYH+"; "+NET)
q(A,"Göz anatomi","M. sphincter pupillae'yi innerve eden postganglionik parasempatik lifler hangi ganglionda sinaps yapar?",
 "Ganglion ciliare",["Ganglion pterygopalatinum","Ganglion cervicale superius","Ganglion trigeminale","Ganglion oticum"],
 "Preganglionik lifler nucleus accessorius n. oculomotorii'den (Edinger-Westphal) çıkar ve n. oculomotorius ile ganglion ciliare'ye ulaşır; postganglionik lifler nn. ciliares breves ile m. sphincter pupillae ve m. ciliaris'e gider. M. dilatator pupillae ise sempatik lifler alır (ganglion cervicale superius).",GRAYH+" – Orbita; "+NET)
q(A,"Göz anatomi","A. centralis retinae aşağıdaki arterlerden hangisinin dalıdır?",
 "A. ophthalmica",["A. maxillaris","A. cerebri media","A. facialis","A. temporalis superficialis"],
 "A. ophthalmica, a. carotis interna'nın sinus cavernosus'tan çıktıktan sonra verdiği ilk büyük daldır ve canalis opticus'tan orbita'ya girer. A. centralis retinae onun dalı olup n. opticus içine girerek retinanın iç tabakalarını besler; tıkanması ani tek taraflı görme kaybına yol açar.",GRAYH+" – Orbita; "+NET)
q(A,"MSS venöz kanlanması","Sinus rectus aşağıdaki yapılardan hangilerinin birleşmesiyle oluşur?",
 "V. cerebri magna (Galen) ve sinus sagittalis inferior",["Sinus sagittalis superior ve sinus transversus","Sinus cavernosus ve sinus petrosus superior","V. jugularis interna ve sinus sigmoideus","Sinus occipitalis ve sinus marginalis"],
 "Sinus rectus, falx cerebri ile tentorium cerebelli'nin birleşme yerinde, sinus sagittalis inferior ve v. cerebri magna'nın birleşmesiyle oluşur ve confluens sinuum'a açılır.",GRAY+" – Dural venöz sinüsler; "+NET)
q(A,"İnen-çıkan yollar","Tractus corticospinalis lateralis'i oluşturan liflerin çaprazlaştığı yer aşağıdakilerden hangisidir?",
 "Medulla oblongata'nın alt kısmındaki decussatio pyramidum",["Mesencephalon'daki decussatio tegmentalis","Pons'taki corpus trapezoideum","Medulla spinalis'teki commissura alba anterior","Capsula interna'nın genu'su"],
 "Kortikospinal liflerin yaklaşık %85-90'ı medulla oblongata'nın alt ucunda decussatio pyramidum'da çaprazlaşarak tractus corticospinalis lateralis'i oluşturur. Çaprazlaşmayan lifler tractus corticospinalis anterior olarak iner.",GRAY+"; "+SNELL)
q(A,"Serebral loblar","Konjuge (istemli) göz hareketlerini kontrol eden frontal göz alanı (Brodmann area 8) nerede yer alır?",
 "Gyrus frontalis medius'un arka kısmında",["Gyrus frontalis inferior'un pars opercularis'inde","Gyrus postcentralis'te","Cuneus'ta","Gyrus cinguli'de"],
 "Frontal göz alanı gyrus frontalis medius'un arka bölümünde, premotor korteksin önündedir. Uyarılması gözlerin karşı tarafa konjuge deviasyonuna yol açar; yıkıcı lezyonunda gözler lezyon tarafına bakar.",GRAY+"; "+SNELL)
q(A,"Göz anatomi – gözyaşı yolları","Ductus nasolacrimalis aşağıdakilerden hangisine açılır?",
 "Meatus nasi inferior",["Meatus nasi medius","Meatus nasi superior","Recessus sphenoethmoidalis","Sinus maxillaris"],
 "Gözyaşı punctum lacrimale → canaliculi lacrimales → saccus lacrimalis → ductus nasolacrimalis yoluyla concha nasalis inferior'un altındaki meatus nasi inferior'a dökülür. Bu yüzden ağlarken burun akar.",GRAYH+" – Orbita ve burun; "+NET)
q(A,"Meninksler","Aşağıdakilerden hangisi/hangileri dura mater'in oluşturduğu yapılardandır?<br>I. Falx cerebri<br>II. Tentorium cerebelli<br>III. Diaphragma sellae<br>IV. Plexus choroideus",
 "Yalnız I, II ve III",["Yalnız I ve II","Yalnız IV","Yalnız II ve IV","I, II, III ve IV"],
 "Dura mater'in iç tabakası kafa boşluğunu bölmelere ayıran falx cerebri, tentorium cerebelli, falx cerebelli ve diaphragma sellae'yi oluşturur. Plexus choroideus ise pia mater'in kapillerleri ile ependimden oluşan bir yapıdır.",GRAY+" – Meninksler; "+NET)
q(A,"Beyin sapı","Nucleus nervi oculomotorii beyin sapının hangi bölümünde ve hangi seviyede yer alır?",
 "Mesencephalon'da colliculus superior seviyesinde",["Mesencephalon'da colliculus inferior seviyesinde","Pons'ta colliculus facialis seviyesinde","Medulla oblongata'da oliva seviyesinde","Diencephalon'da corpus mamillare seviyesinde"],
 "N. oculomotorius çekirdeği mesencephalon'da colliculus superior seviyesinde, substantia grisea centralis'in önünde yer alır. Nucleus nervi trochlearis ise colliculus inferior seviyesindedir.",GRAY+"; "+SNELL)
q(A,"Kulak anatomi","Membrana tympani'nin en çökük noktası olan umbo, hangi kemikçiğe ait yapının tutunma yerine karşılık gelir?",
 "Malleus'un manubrium mallei'si",["Incus'un crus longum'u","Stapes'in basis'i","Incus'un processus lenticularis'i","Stapes'in caput'u"],
 "Manubrium mallei kulak zarının iç yüzüne tutunur ve ucu umbo'yu oluşturur. Otoskopide umbo'dan aşağı-öne doğru ışık üçgeni (ışık refleksi) görülür.",GRAYH+" – Kulak; "+NET)
q(A,"Kafa topografik – foramenler","Aşağıdaki yapılardan hangisi fissura orbitalis superior'dan geçmez?",
 "N. opticus",["N. oculomotorius","N. trochlearis","N. abducens","V. ophthalmica superior"],
 "N. opticus ve a. ophthalmica canalis opticus'tan geçer. Fissura orbitalis superior'dan n. oculomotorius, n. trochlearis, n. abducens, n. ophthalmicus'un dalları (n. lacrimalis, n. frontalis, n. nasociliaris) ve v. ophthalmica superior geçer.",GRAYH+" – Orbita; "+NET)
q(A,"Dermatomlar","Ayak başparmağının (hallux) sırt yüzü hangi dermatoma karşılık gelir?",
 "L5",["L2","L3","S2","S4"],
 "Klasik dermatom haritasında bacak ön-yan yüzü ve ayak sırtı ile başparmak L5, ayağın dış kenarı ve küçük parmak S1 dermatomuna aittir.",GRAY+" – Spinal sinirler; "+NET)
q(A,"Talamus","Yüz bölgesinden gelen somatik duyuları (lemniscus trigeminalis) alan talamus çekirdeği hangisidir?",
 "Nucleus ventralis posteromedialis",["Nucleus ventralis posterolateralis","Nucleus ventralis anterior","Corpus geniculatum laterale","Nucleus anterior thalami"],
 "Trigeminal duyu lifleri lemniscus trigeminalis ile nucleus ventralis posteromedialis'e (VPM) ulaşır; buradan gyrus postcentralis'in alt kısmına (yüz alanı) gider. Vücuttan gelen duyular ise VPL'de sonlanır.",SNELL+" – Talamus; "+GRAY)
q(A,"MSS arteriyel kanlanması","Dominant hemisferde Broca ve Wernicke alanlarını besleyen arter aşağıdakilerden hangisidir?",
 "A. cerebri media",["A. cerebri anterior","A. cerebri posterior","A. choroidea anterior","A. basilaris"],
 "A. cerebri media hemisferin lateral yüzünün büyük kısmını, dolayısıyla dil alanlarını, yüz ve üst ekstremitenin motor ve duyu alanlarını besler. Tıkanmasında karşı tarafta yüz ve kolda belirgin hemiparezi ve dominant hemisferde afazi görülür.",GRAY+" – Beynin arterleri; "+NET)
q(A,"MSS arteriyel kanlanması","A. basilaris'in terminal dalları aşağıdakilerden hangisidir?",
 "Aa. cerebri posteriores",["Aa. cerebri mediae","Aa. communicantes posteriores","Aa. inferiores posteriores cerebelli","Aa. vertebrales"],
 "İki a. vertebralis pons'un alt kenarında birleşerek a. basilaris'i oluşturur. A. basilaris pons'un üst kenarında iki a. cerebri posterior'a ayrılarak sonlanır. A. inferior posterior cerebelli (PICA) a. vertebralis'in dalıdır.",GRAY+" – Beynin arterleri; "+NET)
q(A,"Beyin sapı","Medulla oblongata'nın arka yüzündeki tuberculum gracile'nin altında aşağıdaki çekirdeklerden hangisi bulunur?",
 "Nucleus gracilis",["Nucleus cuneatus","Nucleus ambiguus","Nucleus olivaris inferior","Nucleus nervi hypoglossi"],
 "Tuberculum gracile nucleus gracilis'in, tuberculum cuneatum ise nucleus cuneatus'un oluşturduğu kabarıklıklardır. Bu çekirdekler dorsal kolon yolunun ikinci nöronlarını içerir.",GRAY+"; "+SNELL)
q(A,"Serebral loblar – işitme","Primer işitme korteksi (Brodmann area 41, 42) aşağıdakilerden hangisinde yer alır?",
 "Gyri temporales transversi (Heschl girusları)",["Gyrus temporalis inferior","Gyrus angularis","Gyrus parahippocampalis","Gyrus frontalis inferior"],
 "Primer işitme korteksi, sulcus lateralis'in tabanında gyrus temporalis superior'un üst yüzündeki gyri temporales transversi'de yer alır. Corpus geniculatum mediale'den radiatio acustica ile lif alır.",GRAY+"; "+GUY+" – İşitme duyusu")
q(A,"Göz anatomi","Lensi corpus ciliare'ye bağlayan yapı aşağıdakilerden hangisidir?",
 "Fibrae zonulares (zonula ciliaris)",["Lamina cribrosa sclerae","Membrana hyaloidea","Spatium episclerale","Lamina suprachoroidea"],
 "Zonula ciliaris lifleri processus ciliares'ten lens kapsülünün ekvatoruna uzanır. M. ciliaris kasıldığında bu lifler gevşer ve lens daha konveks hale gelerek yakına odaklanma (akomodasyon) sağlanır.",GRAYH+" – Göz; "+GUY+" – Göz optiği")
q(A,"Kulak anatomi","Corti organı aşağıdaki yapılardan hangisinin üzerinde yer alır?",
 "Lamina (membrana) basilaris",["Membrana vestibularis (Reissner)","Membrana tectoria","Modiolus","Stria vascularis"],
 "Corti organı ductus cochlearis içinde baziler membranın üzerine oturur; tüy hücrelerinin stereosilyaları üstteki membrana tectoria ile temas eder. Reissner membranı ductus cochlearis'i scala vestibuli'den ayırır.",GRAYH+" – İç kulak; "+GUY+" – İşitme duyusu")

F="Fizyoloji"
q(F,"Ağrı","Yavaş, yanıcı ve kronik ağrıyı ileten sinir lifi tipi aşağıdakilerden hangisidir?",
 "C lifleri",["Aα lifleri","Aβ lifleri","Aδ lifleri","Aγ lifleri"],
 "Yavaş-kronik ağrı miyelinsiz C lifleriyle (0,5–2 m/s) iletilir ve paleospinotalamik yol ile taşınır; zor lokalize edilir. Hızlı-keskin ağrı ise Aδ lifleriyle iletilir.",GUY+" – Ağrı duyusu")
q(F,"Somatik duyu – kas reseptörleri","Kas geriminin (tension) değişimini algılayan reseptör aşağıdakilerden hangisidir?",
 "Golgi tendon organı",["Kas iğciği","Pacini cisimciği","Merkel diski","Serbest sinir uçları"],
 "Golgi tendon organı kas-tendon bileşkesinde yer alır ve kasın gerimini algılar; aşırı gerimde kası inhibe ederek (ters gerilme refleksi) yırtılmayı önler. Kas iğciği ise kas boyunu ve boy değişim hızını algılar.",GUY+" – Omurilik motor fonksiyonları")
q(F,"Tat fizyoloji","Acı tadın algılanmasında rol oynayan reseptörler aşağıdakilerden hangisidir?",
 "T2R ailesi G proteinine kenetli reseptörler (gustdusin)",["Epitelyal Na⁺ kanalları (ENaC)","Proton (H⁺) kanalları","T1R1/T1R3 heterodimeri","Ligand kapılı Cl⁻ kanalları"],
 "Acı tat T2R reseptörleri ve gustdusin aracılığıyla PLCβ2 → IP₃ → Ca²⁺ artışı ve TRPM5 kanalı ile algılanır. Tuzlu tat ENaC, ekşi tat H⁺ kanalları, umami T1R1/T1R3, tatlı T1R2/T1R3 ile algılanır.",GUY+" – Tat ve koku")
q(F,"Cerebellum fizyolojisi","Spinoserebellumun intermediate zonunun temel işlevi aşağıdakilerden hangisidir?",
 "Ekstremitelerin distal kısımlarındaki hareketlerin anlık geri bildirimle düzeltilmesi",["Ardışık karmaşık hareketlerin planlanması","Denge ve göz hareketlerinin kontrolü","Duygusal davranışların düzenlenmesi","Gerilme refleksinin oluşturulması"],
 "Intermediate zon, motor korteksten gelen 'niyet' bilgisi ile omurilikten gelen anlık geri bildirimi karşılaştırır ve nucleus interpositus üzerinden distal ekstremite hareketlerini düzeltir. Planlama cerebrocerebellum'un, denge vestibulocerebellum'un işlevidir.",GUY+" – Cerebellum ve bazal gangliyonlar")
q(F,"Görme fizyolojisi","Retinada görme keskinliğinin en yüksek olduğu bölge ile ilgili aşağıdakilerden hangisi doğrudur?",
 "Fovea centralis'te yalnızca koni hücreleri bulunur",["Fovea centralis'te yalnızca çubuk hücreleri bulunur","Optik diskte koni yoğunluğu en fazladır","Retina periferinde koni yoğunluğu en fazladır","Fovea'da ganglion hücreleri fotoreseptörlerin önünde yoğunlaşır"],
 "Fovea centralis yalnızca ince ve uzun konilerden oluşur; üstteki iç retina tabakaları yana itildiği için ışık fotoreseptörlere doğrudan ulaşır. Bu nedenle görme keskinliği en yüksektir.",GUY+" – Göz: retinanın reseptör fonksiyonu")
q(F,"BOS","Beyin omurilik sıvısının başlıca görevi aşağıdakilerden hangisidir?",
 "Beyni kaldırma kuvveti ile yüzdürüp ani darbelere karşı yastık gibi korumak",["Beyne oksijen taşımak","Kan-beyin bariyerinin endotel tabakasını oluşturmak","Nöronlarda aksiyon potansiyeli üretmek","Beyinde glukozun başlıca deposu olmak"],
 "Beyin ve BOS'un özgül ağırlıkları yakın olduğundan beyin BOS içinde yüzer; bu, kafa darbelerinde beyni korur. BOS ayrıca metabolik artıkların uzaklaştırılmasına ve kafa içi hacim dengesine katkıda bulunur.",GUY+" – Beyin kan akımı, BOS ve beyin metabolizması")
q(F,"Bazal gangliyonlar","Huntington hastalığında başlıca hangi nöronların kaybı görülür?",
 "Nucleus caudatus ve putamendeki GABAerjik nöronlar",["Substantia nigra'daki dopaminerjik nöronlar","Serebellar Purkinje hücreleri","Omurilik ön boynuz motor nöronları","Locus coeruleus'taki noradrenerjik nöronlar"],
 "Huntington hastalığında striatumdaki GABA salgılayan nöronlar ve kolinerjik nöronlar kaybolur; globus pallidus ve substantia nigra üzerindeki inhibisyon azalır ve kore gibi hiperkinetik hareketler ortaya çıkar. Ayrıca demans gelişir.",GUY+" – Bazal gangliyonlar")
q(F,"Koku fizyoloji","Koku duyusunu diğer duyulardan ayıran özellik aşağıdakilerden hangisidir?",
 "Sinyallerin talamusta sinaps yapmadan doğrudan kortekse ulaşabilmesi",["Reseptörlerinin mekanoreseptör olması","Bilginin tek taraflı olarak karşı hemisfere iletilmesi","Reseptörlerinin hiç adapte olmaması","Reseptörlerinin iyonotropik glutamat reseptörü olması"],
 "Koku sinyalleri bulbus olfactorius'tan tractus olfactorius ile talamusa uğramadan primer koku korteksine (piriform korteks, amigdala, entorinal korteks) ulaşabilir. Diğer duyularda talamik bir aktarım çekirdeği zorunludur.",GUY+" – Tat ve koku")
q(F,"Vestibüler sistem","Yarım daire kanalları aşağıdakilerden hangisini algılar?",
 "Başın açısal (rotasyonel) ivmelenmesini",["Başın yerçekimine göre statik pozisyonunu","Dikey lineer ivmelenmeyi","Yatay lineer ivmelenmeyi","Ses dalgalarının frekansını"],
 "Yarım daire kanallarının ampullasındaki krista ampullarisler, baş döndüğünde endolenfin ataleti nedeniyle kupulanın bükülmesiyle uyarılır ve açısal ivmeyi algılar. Statik pozisyon ve lineer ivme utrikulus ve sakkulus makulaları tarafından algılanır.",GUY+" – Vestibüler duyular")
q(F,"Ağrı","Miyokard iskemisinde ağrının sol kolun iç yüzünde hissedilmesi (yansıyan ağrı) en iyi hangi mekanizmayla açıklanır?",
 "Visseral ve deri ağrı liflerinin omurilikte aynı ikinci nöronlarla sinaps yapması",["Kalpten çıkan ağrı liflerinin kol sinirlerine doğrudan katılması","Sol koldaki ağrı reseptörlerinin iskemik metabolitlerle uyarılması","Talamusta ağrı liflerinin çaprazlaşması","Aβ liflerinin kapı kontrol mekanizması ile aktive olması"],
 "Visseral ağrı lifleri, aynı spinal segmentlerden gelen deri ağrı lifleriyle ortak ikinci nöronlarla sinaps yapar; beyin bu sinyali deri kaynaklı olarak yorumlar. Kalp için bu segmentler T1–T5 civarındadır.",GUY+" – Ağrı duyusu")
q(F,"Somatik duyu – kas iğciği","Kas iğciğinin duyarlılığını ayarlayan ve intrafuzal lifleri innerve eden motor nöron aşağıdakilerden hangisidir?",
 "Gama motor nöron",["Alfa motor nöron","Renshaw hücresi","Preganglionik sempatik nöron","Ia afferent lif"],
 "Gama motor nöronlar intrafuzal liflerin uç kısımlarını kasarak iğciğin merkezini gerer ve kas boyu değişirken iğciğin duyarlılığını korur (alfa-gama koaktivasyonu). Alfa motor nöronlar ekstrafuzal lifleri innerve eder.",GUY+" – Omurilik motor fonksiyonları")
q(F,"İşitme fizyolojisi","Stapes tabanı oval pencereyi hareket ettirdiğinde oluşan basınç dalgası koklea içinde ilk olarak hangi bölmede ilerler?",
 "Scala vestibuli",["Scala tympani","Ductus cochlearis","Ductus endolymphaticus","Sacculus"],
 "Oval pencere scala vestibuli'ye açılır; basınç dalgası buradan Reissner ve baziler membranları hareket ettirerek scala tympani'ye geçer ve yuvarlak pencereden dengelenir.",GUY+" – İşitme duyusu")
q(F,"Kan-beyin bariyeri","Aşağıdaki maddelerden hangisi kan-beyin bariyerini en kolay geçer?",
 "CO₂",["H⁺ iyonu","HCO₃⁻ iyonu","Albümin","Na⁺ iyonu"],
 "Su, O₂, CO₂ ve lipitte çözünen maddeler (alkol, anestezikler) bariyeri kolayca geçer. Elektrolitler (H⁺, HCO₃⁻, Na⁺) çok az, plazma proteinleri ise neredeyse hiç geçmez. Bu nedenle kan PCO₂ değişiklikleri BOS pH'ını hızla etkiler.",GUY+" – Beyin kan akımı ve kan-beyin bariyeri")
q(F,"İşitme yolları","Sesin yönünü iki kulağa ulaşan ses şiddeti farkına göre belirleyen çekirdek aşağıdakilerden hangisidir?",
 "Nucleus olivaris superior lateralis",["Nucleus olivaris superior medialis","Nucleus cochlearis ventralis","Corpus geniculatum mediale","Colliculus superior"],
 "Lateral superior oliva iki kulak arasındaki ses şiddeti farkını, medial superior oliva ise zaman farkını değerlendirir.",GUY+" – İşitme duyusu")
q(F,"Cerebellum fizyolojisi","Serebellar korteksin tek çıkışını oluşturan Purkinje hücrelerinin kullandığı nörotransmitter ve etkisi hangi seçenekte doğru verilmiştir?",
 "GABA – derin serebellar çekirdekleri inhibe eder",["Glutamat – derin serebellar çekirdekleri uyarır","Asetilkolin – derin çekirdekleri uyarır","Glisin – granül hücrelerini inhibe eder","Dopamin – yosunsu lifleri inhibe eder"],
 "Purkinje hücreleri GABAerjiktir ve derin serebellar çekirdekleri inhibe eder. Derin çekirdekler ise yosunsu ve tırmanıcı liflerden doğrudan uyarı aldığı için çıkış bu iki etkinin dengesiyle belirlenir.",GUY+" – Cerebellum")
q(F,"Tat fizyoloji","Tat liflerinin beyin sapında ilk sinaps yaptığı çekirdek aşağıdakilerden hangisidir?",
 "Nucleus tractus solitarius",["Nucleus ambiguus","Nucleus salivatorius superior","Nucleus spinalis nervi trigemini","Nucleus cochlearis dorsalis"],
 "VII, IX ve X. kraniyal sinirlerle gelen tat lifleri nucleus tractus solitarius'un üst (rostral) kısmında sinaps yapar; buradan talamusun VPM çekirdeğine ve oradan tat korteksine iletilir.",GUY+" – Tat ve koku")
q(F,"İşitme fizyolojisi","Kokleadaki dış tüy hücrelerinin temel işlevi aşağıdakilerden hangisidir?",
 "Baziler membran titreşimini güçlendirerek işitme duyarlılığını ve frekans ayırımını artırmak",["İşitme sinirinin liflerinin büyük çoğunluğunu oluşturmak","Endolenfi salgılamak","Perilenfi emmek","Ses dalgalarını orta kulakta yükseltmek"],
 "Dış tüy hücreleri prestin proteini sayesinde boylarını değiştirerek baziler membran hareketini güçlendirir (koklear amplifikatör). Afferent işitme liflerinin yaklaşık %90-95'i ise iç tüy hücrelerinden kaynaklanır. Endolenfi stria vascularis salgılar.",GUY+" – İşitme duyusu")
q(F,"Somatik duyu","Dorsal kolon-medial lemniskus yolunda ikinci nöronların aksonları nerede çaprazlaşır?",
 "Medulla oblongata'da (decussatio lemniscorum)",["Omurilikte giriş seviyesinde","Pons'ta","Talamusta","Capsula interna'da"],
 "Birinci nöron aksonları aynı tarafta fasciculus gracilis ve cuneatus ile çıkar ve medulla oblongata'daki nucleus gracilis ve cuneatus'ta sinaps yapar. İkinci nöron aksonları medulla'da çaprazlaşarak lemniscus medialis ile talamusa (VPL) gider. Anterolateral sistem ise omurilikte çaprazlaşır.",GUY+" – Somatik duyular")
q(F,"Serebral kan akımı","Normal bir erişkinde ortalama beyin kan akımı yaklaşık ne kadardır?",
 "100 g beyin dokusu için dakikada 50–65 mL",["100 g beyin dokusu için dakikada 5–10 mL","100 g beyin dokusu için dakikada 15–20 mL","100 g beyin dokusu için dakikada 150–200 mL","100 g beyin dokusu için dakikada 300 mL"],
 "Normal beyin kan akımı 100 g dokuda dakikada 50–65 mL'dir; tüm beyin için dakikada yaklaşık 750–900 mL, yani kalp debisinin yaklaşık %15'idir.",GUY+" – Beyin kan akımı")
q(F,"BOS","BOS'un büyük kısmı nerede üretilir?",
 "Ventriküllerdeki koroid pleksuslarda (en çok lateral ventriküllerde)",["Araknoid granülasyonlarda","Sinus sagittalis superior'da","Subaraknoid aralıktaki pia materde","Aqueductus cerebri'de"],
 "BOS'un yaklaşık üçte ikisi veya daha fazlası koroid pleksuslardan, özellikle iki lateral ventrikülden salgılanır. Geri kalanı ependim yüzeyleri ve araknoid zarlar ile beyin damarlarının çevresinden gelir. Araknoid granülasyonlar emilim yeridir.",GUY+" – Beyin kan akımı, BOS")
q(F,"Görme fizyolojisi","Retinadaki üç tip koni hücresi en fazla hangi renklere duyarlıdır?",
 "Mavi, yeşil ve kırmızı",["Sarı, mor ve turuncu","Beyaz, siyah ve gri","Mavi, sarı ve mor","Yeşil, sarı ve turuncu"],
 "Koniler mavi (~445 nm), yeşil (~535 nm) ve kırmızı (~570 nm) ışığa en duyarlı üç farklı pigment içerir. Diğer renkler bu üç koni tipinin farklı oranlarda uyarılmasıyla algılanır.",GUY+" – Retinanın reseptör fonksiyonu")
q(F,"İşitme fizyolojisi","Endolenfin iyon bileşimi ile ilgili aşağıdakilerden hangisi doğrudur?",
 "K⁺ konsantrasyonu yüksek, Na⁺ konsantrasyonu düşüktür",["Na⁺ konsantrasyonu yüksek, K⁺ konsantrasyonu düşüktür","Bileşimi BOS ile aynıdır","Bileşimi plazma ile aynıdır","Ca²⁺ konsantrasyonu hücre içinden yüksektir ve K⁺ içermez"],
 "Scala media'yı dolduran endolenf, hücre içi sıvıya benzer şekilde K⁺'dan zengin ve Na⁺'dan fakirdir; stria vascularis tarafından salgılanır. Perilenf ise hücre dışı sıvıya benzer (Na⁺ yüksek).",GUY+" – İşitme duyusu")
q(F,"Görme fizyolojisi – akomodasyon","Yakındaki bir cisme bakıldığında gözde aşağıdakilerden hangisi meydana gelir?",
 "Gözlerde konverjans, pupillada miyozis ve lensin konveksliğinde artış",["Gözlerde diverjans, midriyazis ve lensin düzleşmesi","M. ciliaris'in gevşemesi ve zonüler liflerin gerilmesi","Yalnızca midriyazis","Sempatik uyarıyla lensin kalınlaşması"],
 "Yakın görme (akomodasyon) refleksinde parasempatik uyarı ile m. ciliaris kasılır, zonüler lifler gevşer ve lens kalınlaşır. Pupilla daralır (odak derinliği artar) ve gözler konverjans yapar.",GUY+" – Göz: görmenin optiği ve göz hareketleri")
q(F,"Görme fizyolojisi – pupilla refleksi","Pupilla ışık refleksinin efferent yolu aşağıdakilerden hangisidir?",
 "Edinger-Westphal çekirdeğinden başlayan n. oculomotorius parasempatik lifleri",["N. opticus lifleri","Ganglion cervicale superius'tan gelen sempatik lifler","N. trigeminus'un oftalmik dalı","N. facialis'in parasempatik lifleri"],
 "Afferent kol n. opticus ve tractus opticus ile area pretectalis'e ulaşır; buradan iki taraflı Edinger-Westphal çekirdeklerine lif gider. Efferent kol n. oculomotorius ile ganglion ciliare'ye ve m. sphincter pupillae'ye ulaşır. Bu nedenle tek göze ışık tutulunca her iki pupilla da daralır.",GUY+" – Göz hareketleri ve otonom kontrol")

B="Tıbbi Biyokimya"
q(B,"Monoaminerjik sistem","Dopamin sentezinde DOPA dekarboksilaz enziminin koenzimi aşağıdakilerden hangisidir?",
 "Piridoksal fosfat (B6 vitamini)",["Tiamin pirofosfat (B1 vitamini)","Biyotin","Koenzim A","FAD (B2 vitamini)"],
 "Aromatik L-aminoasit dekarboksilaz (DOPA dekarboksilaz) piridoksal fosfata bağımlıdır; DOPA'yı dopamine, 5-hidroksitriptofanı serotonine çevirir.",HARP+" – Katekolamin sentezi")
q(B,"Monoaminerjik sistem","Katekolaminlerin ve serotoninin yıkımında rol oynayan, mitokondri dış zarında bulunan enzim aşağıdakilerden hangisidir?",
 "Monoamin oksidaz (MAO)",["Asetilkolinesteraz","Tirozin hidroksilaz","Glutamat dekarboksilaz","Kolin asetiltransferaz"],
 "MAO monoaminleri oksidatif deaminasyonla yıkar; katekolaminlerin yıkımında COMT de rol oynar. Noradrenalinin son yıkım ürünü vanilmandelik asit (VMA), dopaminin homovanilik asit (HVA), serotoninin 5-HİAA'dır.",HARP+" – Katekolaminler ve serotonin")
q(B,"Nörotransmitter metabolizması","Asetilkolin aşağıdaki moleküllerden hangilerinden sentezlenir?",
 "Kolin ve asetil-KoA",["Glisin ve asetat","Serin ve asetil-KoA","Kolin ve glutamat","Etanolamin ve asetat"],
 "Asetilkolin, kolinerjik sinir uçlarında kolin asetiltransferaz enzimiyle kolin ve asetil-KoA'dan sentezlenir. Sinaptik aralıkta asetilkolinesteraz ile kolin ve asetata yıkılır; kolin geri alınarak yeniden kullanılır.",HARP+" – Aminoasitlerden özel ürünler")
q(B,"Serebral glukoz metabolizması","Glukozun kan-beyin bariyeri endotel hücrelerinden geçişini sağlayan taşıyıcı aşağıdakilerden hangisidir?",
 "GLUT1",["GLUT2","GLUT3","GLUT4","SGLT1"],
 "Kan-beyin bariyeri endotelinde ve astrositlerde GLUT1, nöronlarda GLUT3 bulunur. GLUT1 eksikliği sendromunda BOS glukozu düşük, kan glukozu normaldir ve çocuklarda konvülsiyon görülür.",HARP+" – Karbonhidrat metabolizması")
q(B,"Serebral metabolizma","Beyin, vücut ağırlığının yaklaşık %2'sini oluşturmasına rağmen istirahatte vücudun toplam oksijen tüketiminin yaklaşık yüzde kaçını kullanır?",
 "%20",["%2","%5","%50","%75"],
 "Beyin istirahatte toplam oksijen tüketiminin yaklaşık %20'sini kullanır ve kalp debisinin yaklaşık %15'ini alır. Enerji deposu çok az olduğundan oksijen veya glukoz kesintisine çok duyarlıdır.",HARP+" – Metabolizmanın entegrasyonu; "+GUY)
q(B,"Serebral metabolizma","Keton cisimleri ile ilgili aşağıdakilerden hangisi doğrudur?",
 "Karaciğerde sentezlenir, beyin tarafından açlıkta enerji kaynağı olarak kullanılır",["Beyinde sentezlenir ve karaciğerde kullanılır","Kan-beyin bariyerini hiç geçemez","Normal beslenmede beynin başlıca yakıtıdır","Yalnızca kas dokusunda sentezlenir"],
 "Keton cisimleri (asetoasetat, β-hidroksibütirat) karaciğer mitokondrisinde yağ asitlerinden sentezlenir. Uzun süreli açlıkta kan düzeyleri yükselir ve beyin bunları monokarboksilat taşıyıcılarla alarak enerji kaynağı olarak kullanır.",HARP+" – Ketogenez")
q(B,"Serebral aminoasit metabolizması","Sinaptik aralıktan astrositlere alınan glutamat, astrositlerde hangi enzimle hangi moleküle dönüştürülür?",
 "Glutamin sentetaz ile glutamine",["Glutaminaz ile glutamata","Glutamat dekarboksilaz ile GABA'ya","Transaminaz ile aspartata","Arginaz ile üreye"],
 "Astrositler sinaptik glutamatı alır, glutamin sentetaz ile amonyak ekleyerek glutamine çevirir. Glutamin nöronlara geçer ve glutaminaz ile yeniden glutamata dönüşür (glutamat-glutamin döngüsü). Bu döngü aynı zamanda beyinde amonyağın detoksifikasyonunu sağlar.",HARP+" – Aminoasit metabolizması")
q(B,"Serebral lipit metabolizması","Miyelin kılıfı ile ilgili aşağıdakilerden hangisi doğrudur?",
 "Kuru ağırlığının büyük kısmı (%70–80) lipitlerden oluşur",["Büyük kısmı proteinlerden oluşur ve lipit içermez","Başlıca karbonhidrat deposudur","Kolesterol içermez","Merkezi sinir sisteminde Schwann hücreleri tarafından yapılır"],
 "Miyelin lipitten çok zengin bir membrandır; kolesterol, galaktoserebrozid (ve sülfatid) ve plazmalojenler başlıca lipitleridir. MSS'de oligodendrositler, PSS'de Schwann hücreleri tarafından yapılır.",HARP+" – Lipitler ve membranlar; "+JUNQ)
q(B,"Serebral lipit metabolizması","Beyin ve retinada yüksek oranda bulunan omega-3 yağ asidi aşağıdakilerden hangisidir?",
 "Dokosaheksaenoik asit (DHA)",["Palmitik asit","Oleik asit","Stearik asit","Bütirik asit"],
 "DHA (22:6, ω-3) beyin gri maddesi ve retina fotoreseptör membranlarında çok yüksek oranda bulunur. İnsan vücudunda yeterli miktarda sentezlenemediği için diyetle (balık yağı) veya α-linolenik asitten alınması gerekir.",HARP+" – Yağ asitleri ve eikozanoidler")
q(B,"Monoaminerjik sistem","Epifiz bezinde sentezlenen melatoninin öncül molekülü aşağıdakilerden hangisidir?",
 "Serotonin",["Dopamin","Noradrenalin","Histamin","GABA"],
 "Melatonin, triptofandan oluşan serotoninin N-asetilasyonu ve O-metilasyonu ile epifizde sentezlenir. Salınımı karanlıkta artar ve sirkadiyen ritmin düzenlenmesinde rol oynar.",HARP+" – Aminoasitlerden özel ürünler")
q(B,"Nörotransmitter metabolizması","Histamin aşağıdaki reaksiyonlardan hangisi ile oluşur?",
 "Histidinin dekarboksilasyonu",["Triptofanın hidroksilasyonu","Tirozinin hidroksilasyonu","Glutamatın dekarboksilasyonu","Argininin hidrolizi"],
 "Histamin, histidinin histidin dekarboksilaz (PLP bağımlı) ile dekarboksilasyonu sonucu oluşur. Beyinde hipotalamusun tuberomamiller çekirdeğindeki nöronlarda bulunur ve uyanıklıkta rol oynar.",HARP+" – Aminoasitlerden özel ürünler")

H="Histoloji ve Embriyoloji"
q(H,"Sinir dokusu","Arka kök (spinal) gangliyonundaki duyusal nöronlar morfolojik olarak hangi tiptedir?",
 "Psödounipolar",["Multipolar","Bipolar","Piramidal","Purkinje tipi"],
 "Spinal ve kraniyal duyusal gangliyonlardaki nöronlar psödounipolardır: gövdeden çıkan tek uzantı T şeklinde periferik ve santral dala ayrılır. Retina ve koku epitelinde bipolar, motor nöronlarda multipolar nöronlar bulunur.",JUNQ+" – Sinir dokusu")
q(H,"Sinir dokusu","Nöron gövdesinde bulunan Nissl cisimcikleri ile ilgili aşağıdakilerden hangisi doğrudur?",
 "Granüllü endoplazmik retikulum ve serbest ribozom kümeleridir; akson tepeciğinde bulunmaz",["Lizozom kümeleridir ve aksonda yoğundur","Golgi kompleksinin parçalarıdır ve yalnızca dendritte bulunur","Mitokondri kümeleridir","Lipofuksin granülleridir ve yaşla azalır"],
 "Nissl cisimcikleri bazofilik boyanan granüllü ER ve poliribozomlardır; protein sentezinin yoğun olduğunu gösterir. Perikaryon ve büyük dendritlerde bulunur, akson tepeciği ve aksonda bulunmaz. Akson hasarında dağılır (kromatoliz).",JUNQ+" – Sinir dokusu")
q(H,"Deri histolojisi","Melanositler epidermisin hangi tabakasında yer alır?",
 "Stratum basale",["Stratum spinosum","Stratum granulosum","Stratum lucidum","Stratum corneum"],
 "Melanositler nöral krest kökenlidir ve epidermisin bazal tabakasında yer alır; uzantılarıyla melanozomları komşu keratinositlere aktarırlar. Irklar arasında melanosit sayısı değil, melanozom miktarı ve dağılımı farklıdır.",JUNQ+" – Deri")
q(H,"Deri histolojisi","Hafif dokunmaya duyarlı Meissner cisimcikleri derinin hangi bölümünde yer alır?",
 "Papiller dermisteki dermal papillalarda",["Hipodermiste","Stratum corneum'da","Retiküler dermisin en derin kısmında","Kıl folikülünün bulbusunda"],
 "Meissner cisimcikleri, özellikle parmak uçları, avuç içi ve dudaklar gibi tüysüz deride dermal papillalar içinde yer alır. Pacini cisimcikleri ise derin dermis ve hipodermiste bulunur.",JUNQ+" – Deri")
q(H,"Beyindeki hücreler","Periferik sinir sisteminde miyelin kılıfını oluşturan hücre aşağıdakilerden hangisidir?",
 "Schwann hücresi",["Oligodendrosit","Astrosit","Mikroglia","Ependim hücresi"],
 "PSS'de her Schwann hücresi tek bir aksonun bir internodal segmentini miyelinler. MSS'de ise bir oligodendrosit birden fazla aksonun internodal segmentlerini miyelinleyebilir.",JUNQ+" – Sinir dokusu")
q(H,"Cerebellum histoloji","Serebellar korteksin tabakaları dıştan içe doğru hangi seçenekte doğru sıralanmıştır?",
 "Moleküler tabaka – Purkinje hücre tabakası – granüler tabaka",["Granüler tabaka – Purkinje hücre tabakası – moleküler tabaka","Purkinje hücre tabakası – moleküler tabaka – granüler tabaka","Moleküler tabaka – granüler tabaka – Purkinje hücre tabakası","Granüler tabaka – moleküler tabaka – Purkinje hücre tabakası"],
 "Serebellar korteks yüzeyden derine moleküler tabaka (yıldız ve sepet hücreleri, Purkinje dendritleri, paralel lifler), tek sıralı Purkinje hücre tabakası ve granüler tabakadan (granül ve Golgi hücreleri, glomeruluslar) oluşur.",JUNQ+" – Sinir dokusu ve sinir sistemi")
q(H,"Embriyoloji – nöral tüp","Nöral tüp hangi embriyonik tabakadan gelişir?",
 "Ektoderm",["Mezoderm","Endoderm","Ekstraembriyonik mezoderm","Notokord"],
 "Notokordun indüksiyonuyla üstteki ektoderm kalınlaşarak nöral plağı oluşturur; nöral plak katlanarak nöral tüpe dönüşür. Notokord mezoderm kökenlidir ve nöral tüpü oluşturmaz, yalnızca indükler.",LANG+" – Merkezi sinir sistemi")
q(H,"Embriyoloji – beyin vezikülleri","Prosencephalon (ön beyin) hangi ikincil beyin veziküllerine ayrılır?",
 "Telencephalon ve diencephalon",["Metencephalon ve myelencephalon","Mesencephalon ve metencephalon","Telencephalon ve mesencephalon","Diencephalon ve rhombencephalon"],
 "Primer veziküller prosencephalon, mesencephalon ve rhombencephalon'dur. Prosencephalon telencephalon ve diencephalon'a, rhombencephalon metencephalon ve myelencephalon'a ayrılır; mesencephalon bölünmez.",LANG+" – Merkezi sinir sistemi")
q(H,"Embriyoloji – beyin vezikülleri","Myelencephalon'dan aşağıdakilerden hangisi gelişir?",
 "Medulla oblongata",["Pons","Cerebellum","Thalamus","Corpus striatum"],
 "Myelencephalon medulla oblongata'yı, metencephalon pons ve cerebellum'u oluşturur. Thalamus diencephalon'dan, corpus striatum telencephalon'dan gelişir.",LANG+" – Merkezi sinir sistemi")
q(H,"Beyindeki hücreler","Glial fibriler asidik protein (GFAP) aşağıdaki hücrelerden hangisinin karakteristik ara filamanıdır?",
 "Astrosit",["Oligodendrosit","Mikroglia","Nöron","Schwann hücresi"],
 "GFAP astrositlerin ara filamanıdır ve immünohistokimyada astrositlerin ve astrositik tümörlerin tanınmasında kullanılır. Nöronlarda nörofilamanlar bulunur.",JUNQ+" – Sinir dokusu")

P="Tıbbi Farmakoloji"
q(P,"Otonom sinir sistemine etkili ilaçlar","Myastenia gravis tanısında kullanılan kısa etkili kolinesteraz inhibitörü aşağıdakilerden hangisidir?",
 "Edrofonyum",["Piridostigmin","Neostigmin","Fizostigmin","Pralidoksim"],
 "Edrofonyumun etkisi birkaç dakika sürer; intravenöz verildiğinde myastenik hastada kas gücü kısa süreli düzelir (Tensilon testi). Piridostigmin ve neostigmin daha uzun etkili olup tedavide kullanılır.",KATZ+" – Kolinesteraz inhibitörleri")
q(P,"Genel anestezikler","Aşağıdaki inhalasyon anesteziklerinden hangisinin MAK değeri en düşük, yani potensi en yüksektir?",
 "Halotan",["Azot protoksit","Desfluran","Sevofluran","Ksenon"],
 "MAK değerleri yaklaşık: halotan %0,75, izofluran %1,2, sevofluran %2, desfluran %6, ksenon %71, N₂O %105. MAK ne kadar düşükse potens o kadar yüksektir.",KATZ+" – Genel anestezikler")
q(P,"Otonom sinir sistemine etkili ilaçlar","Dar açılı glokomu olan bir hastada aşağıdaki ilaçlardan hangisinin kullanımı kontrendikedir?",
 "Atropin",["Pilokarpin","Timolol","Asetazolamid","Latanoprost"],
 "Atropin midriyazis yaparak iris kökünün iridokorneal açıyı kapatmasına ve akut göz içi basınç artışına yol açabilir. Pilokarpin, timolol, asetazolamid ve latanoprost glokom tedavisinde kullanılır.",KATZ+" – Kolinoseptör blokerleri")
q(P,"Genel anestezikler – sedatif","Benzodiazepinlerin GABA-A reseptörü üzerindeki etkisi aşağıdakilerden hangisidir?",
 "Cl⁻ kanalının açılma sıklığını artırırlar",["Cl⁻ kanalının açılma süresini uzatırlar ve yüksek dozda kanalı doğrudan açarlar","GABA'nın geri alımını engellerler","GABA transaminazı inhibe ederler","NMDA reseptörlerini bloke ederler"],
 "Benzodiazepinler GABA varlığında kanalın açılma sıklığını artırır; GABA olmadan etkisizdir. Barbitüratlar ise açılma süresini uzatır ve yüksek dozda kanalı doğrudan açabilir; bu nedenle aşırı dozları daha tehlikelidir.",KATZ+" – Sedatif-hipnotikler")
q(P,"İlaçların beyne geçişi","Neostigminin santral sinir sistemi etkisinin olmamasının temel nedeni aşağıdakilerden hangisidir?",
 "Kuaterner amonyum yapısında olup kalıcı pozitif yük taşıdığından kan-beyin bariyerini geçememesi",["Karaciğerde ilk geçişte tamamen yıkılması","Molekül ağırlığının çok küçük olması","Plazma proteinlerine bağlanmaması","GLUT1 ile beyinden dışarı taşınması"],
 "Neostigmin, piridostigmin ve edrofonyum kuaterner aminlerdir; iyonize oldukları için lipit membranları geçemezler. Fizostigmin ise tersiyer amindir ve bariyeri geçerek santral etki gösterir.",KATZ+" – Kolinesteraz inhibitörleri; Farmakokinetik")
q(P,"Lokal anestezikler","Parmak bloğu (dijital blok) uygulamalarında adrenalinli lokal anesteziklerden geleneksel olarak kaçınılmasının nedeni aşağıdakilerden hangisidir?",
 "Uç arter bölgesinde vazokonstriksiyona bağlı iskemi ve doku nekrozu riski",["Adrenalinin lokal anesteziğin etkisini kısaltması","Adrenalinin alerji riskini artırması","Adrenalinin methemoglobinemi yapması","Adrenalinin lokal anestezikle kimyasal olarak etkileşerek inaktive olması"],
 "Adrenalin vazokonstriksiyonla etkiyi uzatır ve sistemik toksisiteyi azaltır; ancak parmak, penis, kulak memesi gibi uç arterlerle beslenen bölgelerde iskemi riski nedeniyle geleneksel olarak kaçınılır.",KATZ+" – Lokal anestezikler")
q(P,"Otonom sinir sistemine etkili ilaçlar","Propranololun astımlı hastalarda kontrendike olmasının nedeni aşağıdakilerden hangisidir?",
 "β2 reseptörlerini bloke ederek bronkokonstriksiyona yol açması",["α1 reseptörlerini uyarması","Muskarinik reseptörleri uyarması","Histamin salınımını artırması","Lökotrien sentezini artırması"],
 "Propranolol nonselektif β blokördür; bronş düz kasındaki β2 reseptörlerini bloke ederek astım atağını tetikleyebilir. Astımlılarda zorunluysa kardiyoselektif (β1) blokörler dikkatle tercih edilir.",KATZ+" – Adrenoseptör antagonistleri")
q(P,"Otonom sinir sistemine etkili ilaçlar","Botulinum toksininin etki mekanizması aşağıdakilerden hangisidir?",
 "SNARE proteinlerini parçalayarak asetilkolin salınımını engellemesi",["Asetilkolinin veziküle alınımını engellemesi","Kolinin sinir ucuna alınımını engellemesi","Asetilkolinesterazı inhibe etmesi","Nikotinik reseptörleri kompetitif olarak bloke etmesi"],
 "Botulinum toksini bir proteazdır; sinaptobrevin, SNAP-25 veya sintaksin gibi SNARE proteinlerini parçalayarak veziküllerin membranla birleşmesini ve asetilkolin salınımını engeller. Distoni, spastisite, blefarospazm ve kozmetik amaçlarla kullanılır.",KATZ+" – Otonom farmakolojiye giriş")
q(P,"Genel anestezikler","Tek doz intravenöz tiyopentalin etkisinin kısa sürmesinin başlıca nedeni aşağıdakilerden hangisidir?",
 "Beyinden kas ve yağ dokusuna yeniden dağılım (redistribüsyon)",["Böbreklerden çok hızlı atılması","Plazma kolinesterazı ile hızla yıkılması","Akciğerlerden ekshale edilmesi","Kan-beyin bariyerini geçememesi"],
 "Lipofilik tiyopental beyne hızla girer ve hızlı bilinç kaybı yapar; ardından kas ve yağ dokusuna yeniden dağılarak beyindeki konsantrasyonu düşer ve hasta uyanır. Tekrarlanan dozlarda yağ dokusunda birikerek derlenmeyi uzatır.",KATZ+" – Genel anestezikler")
q(P,"Otonom sinir sistemine etkili ilaçlar","Fenilefrin infüzyonu sırasında kan basıncı yükselirken kalp hızının azalmasının nedeni aşağıdakilerden hangisidir?",
 "Baroreseptör refleksi ile vagal (parasempatik) aktivitenin artması",["Fenilefrinin β1 reseptörlerini bloke etmesi","Fenilefrinin muskarinik reseptörleri doğrudan uyarması","Fenilefrinin SA düğümünde Ca²⁺ kanallarını bloke etmesi","Fenilefrinin α2 reseptörlerini uyararak santral sempatik çıkışı azaltması"],
 "Fenilefrin seçici α1 agonisttir; vazokonstriksiyon ile kan basıncını artırır. Artan basınç baroreseptörleri uyarır, refleks olarak vagal aktivite artar ve kalp hızı azalır (refleks bradikardi).",KATZ+" – Adrenoseptör agonistleri")

N="Nöroloji"
q(N,"Beyin sapı sendromları","Sol yüzde ve sağ gövde-ekstremitelerde ağrı ve ısı duyusu kaybı, solda Horner sendromu, yutma güçlüğü ve sol tarafta ataksi olan bir hastada en olası tıkanan arter hangisidir?",
 "Sol a. inferior posterior cerebelli (PICA) / a. vertebralis",["Sağ a. cerebri media","Sol a. cerebri anterior","A. basilaris'in paramedian dalları","Sağ a. choroidea anterior"],
 "Tablo lateral medüller (Wallenberg) sendromudur: aynı taraf yüzde (nucleus spinalis n. trigemini) ve karşı taraf vücutta (tractus spinothalamicus) ağrı-ısı kaybı, aynı taraf Horner, nucleus ambiguus tutulumuna bağlı disfaji-disfoni ve aynı taraf ataksi görülür.",ADAMS+" – Beyin sapı vasküler sendromları")
q(N,"Motor sistem – üst/alt motor nöron","Aşağıdakilerden hangisi/hangileri alt motor nöron lezyonu bulgusudur?<br>I. Kas atrofisi<br>II. Fasikülasyon<br>III. Hipotoni<br>IV. Babinski işareti",
 "Yalnız I, II ve III",["Yalnız IV","Yalnız I ve IV","Yalnız II ve IV","I, II, III ve IV"],
 "Alt motor nöron lezyonunda belirgin atrofi, fasikülasyon, hipotoni ve hipo/arefleksi görülür. Babinski işareti, spastisite ve hiperrefleksi üst motor nöron lezyonunu gösterir.",ADAMS+" – Motor felç")
q(N,"Kognitif fonksiyonlar – afazi","Konuşması akıcı olmayan, kelimeleri zorlanarak ve telgraf üslubuyla söyleyen ancak söyleneni büyük ölçüde anlayan bir hastada lezyon en olası nerededir?",
 "Dominant hemisferde gyrus frontalis inferior (Broca alanı)",["Dominant hemisferde gyrus temporalis superior'un arka kısmı","Nondominant hemisferde gyrus angularis","Lobus occipitalis","Cerebellum"],
 "Broca (motor, ekspresif) afazisinde konuşma akıcı değildir, kısa ve telgraf üslubundadır; anlama görece korunur ve hasta durumunun farkındadır. Sıklıkla sağ hemiparezi eşlik eder.",ADAMS+" – Afaziler")
q(N,"Duyu muayenesi – radikülopati","Bel ağrısından sonra baldır arkasından ayağın dış kenarına yayılan ağrı, ayak dış kenarında duyu kaybı ve Aşil refleksinde azalma olan hastada en olası tanı nedir?",
 "S1 radikülopatisi",["L4 radikülopatisi","Peroneal nöropati","Distal simetrik polinöropati","Santral kord sendromu"],
 "S1 kökü ayağın dış kenarı ve küçük parmağın duyusunu, plantar fleksiyonu ve Aşil refleksini sağlar. L4 kökü bacak medial yüzü ve patella refleksi, L5 kökü ayak sırtı ve başparmak dorsifleksiyonu ile ilişkilidir.",ADAMS+" – Bel ve boyun ağrısı")
q(N,"Hareket bozuklukları","Aşağıdakilerden hangisi/hangileri Parkinson hastalığının kardinal bulgularındandır?<br>I. İstirahat tremoru<br>II. Rijidite<br>III. Bradikinezi<br>IV. İntansiyonel tremor",
 "Yalnız I, II ve III",["Yalnız IV","Yalnız I ve IV","Yalnız II ve IV","I, II, III ve IV"],
 "Parkinson hastalığının kardinal bulguları istirahat tremoru (hap çevirme), dişli çark rijiditesi, bradikinezi ve postüral instabilitedir. İntansiyonel (hareket sonu) tremor serebellar bir bulgudur.",ADAMS+" – Bazal gangliyon hastalıkları")

BF="Biyofizik"
q(BF,"Mercekler – gözün optiği","Merceklerle ilgili aşağıdaki ifadelerden hangisi/hangileri doğrudur?<br>I. Yakınsak mercekler pozitif diyoptri değerine sahiptir.<br>II. Bir merceğin odak uzaklığı arttıkça kırma gücü artar.<br>III. Presbiyopi, yaşla birlikte lensin esnekliğini kaybetmesi sonucu oluşur.<br>IV. Odak uzaklığı 2 m olan merceğin kırma gücü 0,5 diyoptridir.",
 "Yalnız I, III ve IV",["Yalnız I ve II","Yalnız II","Yalnız II ve IV","I, II, III ve IV"],
 "Kırma gücü (D) = 1/odak uzaklığı (m) olduğundan odak uzaklığı arttıkça kırma gücü azalır; II yanlıştır. 1/2 m = 0,5 D'dir. Presbiyopide lens esnekliğini kaybettiği için akomodasyon gücü azalır ve yakın görme için konveks mercek gerekir.",GUY+" – Göz: görmenin optiği")
q(BF,"Ses biyofiziği","Ses dalgalarıyla ilgili aşağıdaki ifadelerden hangisi/hangileri doğrudur?<br>I. Ses boyuna (longitudinal) bir dalgadır.<br>II. Ses boşlukta yayılmaz.<br>III. Ses havada sudan daha hızlı yayılır.<br>IV. Frekans arttıkça sesin perdesi (tizliği) artar.",
 "Yalnız I, II ve IV",["Yalnız I ve III","Yalnız III","Yalnız II ve III","I, II, III ve IV"],
 "Ses, ortam moleküllerinin sıkışma-gevşemesiyle yayılan mekanik boyuna dalgadır ve boşlukta yayılmaz. Ses hızı sıvılarda gazlardan daha yüksektir (havada ~340 m/s, suda ~1500 m/s); III yanlıştır. Perde frekansla, şiddet ise genlikle ilişkilidir.",GUY+" – İşitme duyusu")

K="Kulak Burun Boğaz Hastalıkları"
q(K,"İşitme kaybı","Aşağıdakilerden hangisi iletim tipi işitme kaybına neden olur?",
 "Otoskleroz",["Presbiakuzi","Akustik travma (gürültüye bağlı işitme kaybı)","Ototoksik ilaç kullanımı","Akustik nörinom"],
 "Otosklerozda stapes tabanı oval pencereye fikse olur ve ses iletimi bozulur, yani iletim tipi kayıp gelişir. Presbiakuzi, gürültü, ototoksik ilaçlar ve akustik nörinom koklea veya sinir düzeyinde sensörinöral işitme kaybı yapar.",CUMM+" – İşitme kayıpları")
