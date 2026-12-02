from sorular import GRAY,GRAYH,NET,SOB,SNELL,GUY,HARP,JUNQ,LANG,KATZ,ADAMS,CUMM
Q=[]
def q(dept,topic,stem,correct,dis,expl,src): Q.append(dict(dept=dept,topic=topic,stem=stem,correct=correct,dis=dis,expl=expl,src=src))
C4=lambda c,o:(c,o)
A="Anatomi"
q(A,"Koku anatomi","Aşağıdakilerden hangisi/hangileri koku yolları ile ilişkilidir?<br>I. Bulbus olfactorius<br>II. Stria olfactoria lateralis<br>III. Uncus<br>IV. Corpus geniculatum laterale",
 "Yalnız I, II ve III",["Yalnız IV","Yalnız I ve IV","Yalnız II ve IV","I, II, III ve IV"],
 "Koku lifleri bulbus olfactorius → tractus olfactorius → stria olfactoria lateralis → uncus ve çevresindeki primer koku korteksi yolunu izler. Corpus geniculatum laterale görme yolunun talamik çekirdeğidir.",SNELL+" – Koku sistemi; "+GRAY)
q(A,"Kraniyal sinirler","Aşağıdaki kaslardan hangisi n. oculomotorius tarafından innerve edilmez?",
 "M. rectus lateralis",["M. levator palpebrae superioris","M. rectus medialis","M. rectus inferior","M. obliquus inferior"],
 "N. oculomotorius; m. levator palpebrae superioris, m. rectus superior, medialis, inferior ve m. obliquus inferior'u innerve eder. M. rectus lateralis n. abducens, m. obliquus superior n. trochlearis tarafından innerve edilir.",NET+"; "+GRAYH+" – Orbita")
q(A,"Cerebellum anatomi","Kafa içi basınç artışında foramen magnum'dan aşağı doğru herniye olarak medulla oblongata'ya bası yapan serebellar yapı aşağıdakilerden hangisidir?",
 "Tonsilla cerebelli",["Flocculus","Lingula cerebelli","Nodulus","Lobulus quadrangularis"],
 "Tonsilla cerebelli, serebellar hemisferin alt yüzünde foramen magnum'un hemen üzerinde yer alır. Kafa içi basınç arttığında foramen magnum'a sıkışarak medulla oblongata'daki solunum ve dolaşım merkezlerine bası yapabilir (tonsiller herniasyon).",GRAY+" – Cerebellum; "+SNELL)
q(A,"Cerebellum anatomi","Kronik alkoliklerde geniş tabanlı yürüyüş ve özellikle alt ekstremitelerde ataksiye yol açan serebellar dejenerasyon en çok hangi bölgeyi tutar?",
 "Lobus anterior ve vermis'in ön-üst kısmı",["Lobus flocculonodularis","Serebellar hemisferlerin lateral kısımları","Nucleus dentatus","Pedunculus cerebellaris medius"],
 "Alkolik serebellar dejenerasyonda başlıca lobus anterior'un vermis kısmı (paleocerebellum) etkilenir; bu nedenle gövde ve alt ekstremite ataksisi, geniş tabanlı yürüyüş belirgindir. Üst ekstremiteler ve konuşma görece korunur.",SNELL+" – Cerebellum")
q(A,"Telencephalon – lifler","Aşağıdakilerden hangisi komissural lif değildir?",
 "Fasciculus longitudinalis superior",["Corpus callosum","Commissura anterior","Commissura posterior","Commissura fornicis"],
 "Komissural lifler iki hemisferin karşılıklı bölgelerini bağlar (corpus callosum, commissura anterior, posterior ve fornicis). Fasciculus longitudinalis superior (fasciculus arcuatus) aynı hemisferdeki lobları bağlayan bir asosiasyon lif demetidir.",GRAY+"; "+SNELL)
q(A,"Limbik sistem","Hippocampus'un başlıca efferent lif demeti aşağıdakilerden hangisidir?",
 "Fornix",["Corpus callosum","Stria medullaris thalami","Fasciculus uncinatus","Commissura anterior"],
 "Hippocampus'tan çıkan lifler alveus ve fimbria hippocampi'yi oluşturduktan sonra fornix ile corpus mamillare'ye ve septal bölgeye ulaşır. Fornix Papez devresinin bir parçasıdır.",SNELL+" – Limbik sistem; "+GRAY)
q(A,"MSS arteriyel kanlanması","Capsula interna ve bazal çekirdeklerin büyük kısmını besleyen lentikülostriat arterler aşağıdaki arterlerden hangisinin dallarıdır?",
 "A. cerebri media",["A. cerebri posterior","A. basilaris","A. communicans anterior","A. vertebralis"],
 "Lentikülostriat (aa. centrales anterolaterales) arterler a. cerebri media'nın ilk kısmından çıkar ve capsula interna ile bazal çekirdekleri besler. Hipertansif hastalarda yırtılmaları intraserebral kanamanın sık nedenidir ('inme arterleri').",GRAY+" – Beynin arterleri; "+NET)
q(A,"Serebral loblar","Karşı taraf bacak ve ayağın motor ve duyu alanlarını içeren, hemisferin medial yüzündeki yapı aşağıdakilerden hangisidir?",
 "Lobulus paracentralis",["Cuneus","Gyrus cinguli","Gyrus lingualis","Precuneus"],
 "Lobulus paracentralis, gyrus precentralis ve postcentralis'in medial yüze uzanan devamıdır; karşı taraf bacak ve ayağın motor ve duyu alanlarını ve miksiyonun istemli kontrol merkezini içerir.",GRAY+"; "+SNELL)
q(A,"Serebral loblar","Aşağıdakilerden hangisi/hangileri lobus occipitalis'te yer alır?<br>I. Cuneus<br>II. Gyrus lingualis<br>III. Precuneus<br>IV. Gyrus angularis",
 "Yalnız I ve II",["Yalnız III","Yalnız III ve IV","Yalnız I, II ve III","I, II, III ve IV"],
 "Cuneus ve gyrus lingualis, sulcus calcarinus'un üstünde ve altında lobus occipitalis'in medial yüzündedir. Precuneus ve gyrus angularis lobus parietalis'e aittir.",GRAY+"; "+SOB)
q(A,"Diencephalon","Retinadan doğrudan lif alan ve sirkadiyen ritmi düzenleyen hipotalamus çekirdeği aşağıdakilerden hangisidir?",
 "Nucleus suprachiasmaticus",["Nucleus supraopticus","Nucleus paraventricularis","Nucleus ventromedialis","Corpus mamillare"],
 "Nucleus suprachiasmaticus chiasma opticum'un hemen üstündedir; retinohipotalamik yol ile ışık bilgisini alarak biyolojik saati düzenler ve epifizden melatonin salınımını kontrol eder. Supraoptik ve paraventriküler çekirdekler ADH ve oksitosin üretir.",SNELL+" – Hipotalamus; "+GRAY)
q(A,"Ventrikül sistemi – BOS","Ventriculus lateralis'in lobus temporalis içinde yer alan bölümü aşağıdakilerden hangisidir?",
 "Cornu inferius (temporale)",["Cornu anterius (frontale)","Cornu posterius (occipitale)","Pars centralis","Trigonum collaterale"],
 "Ventriculus lateralis; lobus frontalis'te cornu anterius, lobus parietalis'te pars centralis, lobus occipitalis'te cornu posterius ve lobus temporalis'te cornu inferius'tan oluşur. Cornu inferius'un tabanında hippocampus bulunur.",GRAY+"; "+NET)
q(A,"Kraniyal sinirler","Omuz silkmede güçsüzlük ve başı karşı tarafa çevirmede zayıflık olan bir hastada hangi sinir etkilenmiştir?",
 "N. accessorius (radix spinalis)",["N. vagus","N. hypoglossus","N. phrenicus","N. dorsalis scapulae"],
 "N. accessorius'un spinal kökü m. sternocleidomastoideus ve m. trapezius'u innerve eder. Trapezius felcinde omuz silkme zayıflar; sternocleidomastoideus felcinde başı karşı tarafa çevirmek güçleşir.",GRAYH+" – Boyun; "+NET)
q(A,"Beyin sapı","Aşağıdaki kraniyal sinirlerden hangisi/hangileri nucleus ambiguus'tan motor lif alır?<br>I. N. glossopharyngeus<br>II. N. vagus<br>III. N. accessorius'un radix cranialis'i<br>IV. N. hypoglossus",
 "Yalnız I, II ve III",["Yalnız IV","Yalnız I ve II","Yalnız II ve IV","I, II, III ve IV"],
 "Nucleus ambiguus medulla oblongata'da yer alan özel visseral efferent çekirdektir; IX (m. stylopharyngeus), X ve XI'in kranial kökü ile farinks, larinks ve damak kaslarını innerve eder. N. hypoglossus'un kendi çekirdeği (nucleus nervi hypoglossi) vardır.",SNELL+" – Kraniyal sinir çekirdekleri; "+GRAY)
q(A,"Kulak anatomi","Aşağıdakilerden hangisi cavitas tympani'nin ön (karotik) duvarında açılır?",
 "Ostium tympanicum tubae auditivae",["Aditus ad antrum mastoideum","Fenestra vestibuli","Fenestra cochleae","Eminentia pyramidalis"],
 "Ön duvarda tuba auditiva'nın timpanik ağzı ve m. tensor tympani'nin semikanalı bulunur; bu duvar a. carotis interna ile komşudur. Aditus ad antrum ve eminentia pyramidalis arka, fenestralar medial duvardadır.",GRAYH+" – Kulak; "+NET)
q(A,"Serebral loblar","Hemisferin medial yüzünde gyrus cinguli'yi gyrus frontalis superior'dan ayıran oluk aşağıdakilerden hangisidir?",
 "Sulcus cinguli",["Sulcus corporis callosi","Sulcus calcarinus","Sulcus parietooccipitalis","Sulcus collateralis"],
 "Gyrus cinguli, alttan sulcus corporis callosi ile corpus callosum'dan, üstten sulcus cinguli ile gyrus frontalis superior'un medial yüzünden ve lobulus paracentralis'ten ayrılır.",GRAY+"; "+SOB)
q(A,"Serebral loblar","Aşağıdakilerden hangisi/hangileri lobus frontalis'in lateral yüzünde yer alır?<br>I. Gyrus frontalis superior<br>II. Gyrus frontalis medius<br>III. Gyrus frontalis inferior<br>IV. Gyrus supramarginalis",
 "Yalnız I, II ve III",["Yalnız IV","Yalnız I ve II","Yalnız III ve IV","I, II, III ve IV"],
 "Lobus frontalis'in lateral yüzünde gyrus precentralis ile gyrus frontalis superior, medius ve inferior bulunur. Gyrus supramarginalis lobulus parietalis inferior'a aittir.",GRAY+"; "+NET)
q(A,"Kafa kemikleri","Hipofiz bezinin yerleştiği sella turcica aşağıdaki kemiklerden hangisinde bulunur?",
 "Os sphenoidale",["Os ethmoidale","Os temporale","Os occipitale","Os frontale"],
 "Sella turcica, os sphenoidale'nin corpus'unun üst yüzündeki çukurdur; ortasındaki fossa hypophysialis'e hipofiz yerleşir. Üstünü dura materin diaphragma sellae'si örter.",GRAYH+" – Kafatası; "+SOB)
q(A,"Cerebellum anatomi","Cerebellum'un en büyük ve en lateral derin çekirdeği aşağıdakilerden hangisidir?",
 "Nucleus dentatus",["Nucleus fastigii","Nucleus globosus","Nucleus emboliformis","Nucleus olivaris inferior"],
 "Nucleus dentatus kıvrımlı bir kese şeklindedir ve hemisferin ak maddesinde en lateralde yer alır. Lateral hemisferlerden (cerebrocerebellum) lif alır ve pedunculus cerebellaris superior ile talamusa ve nucleus ruber'e projekte olur.",GRAY+"; "+SNELL)
q(A,"Kraniyal sinirler – tat","Dilin arka 1/3'ünden hem genel duyu hem de tat duyusunu taşıyan sinir aşağıdakilerden hangisidir?",
 "N. glossopharyngeus",["N. lingualis","Chorda tympani","N. hypoglossus","N. vagus"],
 "Dilin arka 1/3'ünün (papillae vallatae dahil) genel duyu ve tat duyusu n. glossopharyngeus ile taşınır. Ön 2/3'te genel duyu n. lingualis, tat chorda tympani ile; epiglottis bölgesinden tat n. vagus ile iletilir.",GRAYH+"; "+NET)
q(A,"Göz anatomi","Camera anterior bulbi'yi sınırlayan yapılar aşağıdakilerden hangisinde doğru verilmiştir?",
 "Önde cornea'nın arka yüzü, arkada iris'in ön yüzü ve pupilla bölgesinde lens",["Önde iris, arkada lens","Önde lens, arkada corpus vitreum","Önde sclera, arkada choroidea","Önde corpus ciliare, arkada retina"],
 "Camera anterior, cornea ile iris arasındaki boşluktur ve pupilla aracılığıyla camera posterior ile bağlantılıdır. Camera posterior iris'in arkası ile lens ve zonüler lifler arasında kalır. İki bölme de humor aquosus içerir.",GRAYH+" – Göz; "+SOB)
q(A,"Göz anatomi","Horner sendromunda görülen hafif pitozisin nedeni aşağıdaki kaslardan hangisinin felcidir?",
 "M. tarsalis superior (Müller kası)",["M. levator palpebrae superioris'in çizgili kısmı","M. orbicularis oculi","M. rectus superior","M. obliquus superior"],
 "M. tarsalis superior düz kastır ve sempatik lifler alır. Sempatik yolun kesilmesiyle (Horner sendromu) hafif pitozis, miyozis ve aynı taraf yüzde anhidroz görülür. M. levator palpebrae superioris'in felci (n. oculomotorius) ise tam pitozis yapar.",GRAYH+" – Orbita; "+SNELL)
q(A,"MSS venöz kanlanması","Yüzün 'tehlikeli üçgenindeki' enfeksiyonların sinus cavernosus'a yayılmasına aracılık eden ven aşağıdakilerden hangisidir?",
 "V. ophthalmica superior",["V. jugularis externa","V. retromandibularis","V. emissaria mastoidea","V. cerebri magna"],
 "V. facialis, v. angularis aracılığıyla kapaksız olan v. ophthalmica superior'a bağlanır; bu ven fissura orbitalis superior'dan geçerek sinus cavernosus'a açılır. Bu yol üzerinden burun ve üst dudak enfeksiyonları kavernöz sinüs trombozuna yol açabilir.",GRAYH+"; "+NET)
q(A,"İnen-çıkan yollar","Aşağıdaki yollardan hangisi/hangileri medulla spinalis'in funiculus posterior'unda seyreder?<br>I. Fasciculus gracilis<br>II. Fasciculus cuneatus<br>III. Tractus spinothalamicus lateralis<br>IV. Tractus corticospinalis lateralis",
 "Yalnız I ve II",["Yalnız III","Yalnız III ve IV","Yalnız I, II ve IV","I, II, III ve IV"],
 "Funiculus posterior'da bilinçli derin duyu, vibrasyon ve ince dokunmayı taşıyan fasciculus gracilis (alt vücut) ve fasciculus cuneatus (T6 üstü) bulunur. Tractus spinothalamicus lateralis ve tractus corticospinalis lateralis funiculus lateralis'tedir.",GRAY+"; "+SNELL)
q(A,"Serebral loblar – dil alanları","Dominant hemisferde lezyonunda okuma ve yazma bozukluğu (aleksi-agrafi), parmak agnozisi ve sağ-sol ayırt edememe görülen yapı aşağıdakilerden hangisidir?",
 "Gyrus angularis",["Gyrus precentralis","Gyrus cinguli","Cuneus","Gyrus parahippocampalis"],
 "Gyrus angularis görsel, işitsel ve somatik bilgileri birleştiren bir asosiasyon alanıdır. Dominant taraf lezyonunda Gerstmann sendromu (agrafi, akalkuli, parmak agnozisi, sağ-sol ayrımı bozukluğu) ve aleksi görülür.",GRAY+"; "+ADAMS)
q(A,"Kulak anatomi","M. stapedius'u innerve eden sinir aşağıdakilerden hangisidir? (Felcinde hiperakuzi görülür.)",
 "N. facialis",["N. mandibularis","N. glossopharyngeus","N. vagus","N. vestibulocochlearis"],
 "M. stapedius n. facialis'in canalis facialis içinde verdiği n. stapedius ile innerve edilir; yüksek seslerde stapes'in hareketini sınırlar. Bell paralizisinde bu dalın tutulumu hiperakuziye yol açar. M. tensor tympani ise n. mandibularis tarafından innerve edilir.",GRAYH+" – Kulak; "+NET)
q(A,"Meninksler","Pterion bölgesindeki kırıklarda yırtılarak epidural hematoma en sık neden olan damar aşağıdakilerden hangisidir?",
 "A. meningea media",["A. cerebri media","Sinus sagittalis superior","V. cerebri magna","A. carotis interna"],
 "A. meningea media foramen spinosum'dan girer ve pterion'un iç yüzünde dura ile kemik arasında seyreder. Bu bölgedeki kırıklarda yırtılması dura ile kemik arasında (epidural) kanamaya yol açar; klasik olarak 'lusid aralık' görülür.",GRAYH+" – Kafatası ve meninksler; "+NET)
q(A,"Beyin sapı","Mesencephalon'da crus cerebri ile tegmentum arasında yer alan pigmentli çekirdek aşağıdakilerden hangisidir?",
 "Substantia nigra",["Nucleus ruber","Locus coeruleus","Nucleus olivaris inferior","Nucleus dentatus"],
 "Substantia nigra, mesencephalon'da crus cerebri'nin arkasında yer alan ve nöromelanin içeren nöronları nedeniyle koyu renkli görünen çekirdektir; pars compacta dopaminerjik nöronlar içerir. Nucleus ruber tegmentumda daha medial ve arkadadır.",GRAY+"; "+SNELL)
q(A,"Kulak anatomi","Aşağıdakilerden hangisi/hangileri labyrinthus osseus'un bölümlerindendir?<br>I. Vestibulum<br>II. Canales semicirculares ossei<br>III. Cochlea<br>IV. Ductus cochlearis",
 "Yalnız I, II ve III",["Yalnız IV","Yalnız I ve II","Yalnız III ve IV","I, II, III ve IV"],
 "Kemik labirent vestibulum, kemik yarım daire kanalları ve cochlea'dan oluşur ve perilenf içerir. Ductus cochlearis, utriculus, sacculus ve ductus semicirculares zar labirente aittir ve endolenf içerir.",GRAYH+" – İç kulak; "+NET)
q(A,"Kafa topografik – foramenler","Aşağıdaki yapılardan hangisi foramen jugulare'den geçmez?",
 "N. hypoglossus",["N. glossopharyngeus","N. vagus","N. accessorius","V. jugularis interna (bulbus superior)"],
 "Foramen jugulare'den IX, X, XI. kraniyal sinirler, sinus petrosus inferior ve sinus sigmoideus'un devamı olan v. jugularis interna geçer. N. hypoglossus canalis nervi hypoglossi'den çıkar.",GRAYH+" – Kafa tabanı; "+NET)
q(A,"Dermatomlar","Kasık bölgesi (ligamentum inguinale üzeri) hangi dermatoma karşılık gelir?",
 "L1",["T6","T10","L4","S1"],
 "Klasik dermatom haritasında meme başı T4, ksifoid T6, göbek T10, kasık bölgesi L1 dermatomuna karşılık gelir.",GRAY+" – Spinal sinirler; "+NET)
q(A,"Talamus","Talamusun işitme ile ilgili aktarım çekirdeği aşağıdakilerden hangisidir?",
 "Corpus geniculatum mediale",["Corpus geniculatum laterale","Pulvinar","Nucleus ventralis anterior","Nucleus medialis dorsalis"],
 "Colliculus inferior'dan brachium colliculi inferioris ile gelen işitme lifleri corpus geniculatum mediale'de sinaps yapar; buradan radiatio acustica ile primer işitme korteksine gider.",SNELL+" – Talamus; "+GRAY)
q(A,"MSS arteriyel kanlanması","Sağ a. cerebri anterior'un tıkanmasında en belirgin bulgu aşağıdakilerden hangisidir?",
 "Sol bacakta belirgin güçsüzlük ve duyu kaybı",["Sağ homonim hemianopsi","Sol yüz ve kolda belirgin güçsüzlük","Akıcı olmayan afazi","Sağ tarafta ataksi"],
 "A. cerebri anterior hemisferin medial yüzünü, dolayısıyla lobulus paracentralis'teki bacak motor ve duyu alanlarını besler. Tıkanmasında karşı tarafta bacakta belirgin güçsüzlük ve duyu kaybı olur. Yüz-kol ağırlıklı tutulum a. cerebri media'yı, homonim hemianopsi a. cerebri posterior'u düşündürür.",GRAY+" – Beynin arterleri; "+ADAMS)
q(A,"MSS arteriyel kanlanması","A. vertebralis kafa boşluğuna aşağıdaki açıklıklardan hangisinden girer?",
 "Foramen magnum",["Foramen jugulare","Canalis caroticus","Foramen lacerum","Canalis nervi hypoglossi"],
 "A. vertebralis servikal omurların foramina transversaria'sından yükselir, atlasın arkasında kıvrılır ve foramen magnum'dan kafa boşluğuna girer. Pons'un alt kenarında karşı taraf arterle birleşerek a. basilaris'i oluşturur.",GRAY+"; "+NET)
q(A,"Beyin sapı","N. trigeminus beyin sapından nereden çıkar?",
 "Pons'un ön-yan yüzünden, pedunculus cerebellaris medius ile birleşme yerinden",["Medulla oblongata'nın sulcus preolivaris'inden","Mesencephalon'un dorsal yüzünden","Ponto-medüller oluğun medialinden","Fossa interpeduncularis'ten"],
 "N. trigeminus pons'un ön-yan yüzünden büyük bir duyusal kök ve küçük bir motor kök halinde çıkar. Ponto-medüller oluktan medialden laterale VI, VII ve VIII. sinirler çıkar.",GRAY+"; "+NET)
q(A,"Serebral korteks","Neokorteks (isokorteks) kaç tabakadan oluşur?",
 "6",["3","4","5","7"],
 "Neokorteks dıştan içe lamina molecularis, granularis externa, pyramidalis externa, granularis interna, pyramidalis interna ve multiformis olmak üzere 6 tabakadır. Hippocampus gibi arkikorteks bölgeleri ise 3 tabakalıdır.",GRAY+" – Serebral korteks; "+JUNQ)
q(A,"Göz anatomi","M. dilatator pupillae'yi innerve eden postganglionik sempatik lifler hangi ganglionda sinaps yapar?",
 "Ganglion cervicale superius",["Ganglion ciliare","Ganglion pterygopalatinum","Ganglion trigeminale","Ganglion stellatum"],
 "Sempatik preganglionik lifler T1 düzeyinden çıkar ve ganglion cervicale superius'ta sinaps yapar. Postganglionik lifler a. carotis interna çevresindeki pleksusla orbita'ya ulaşır ve ganglion ciliare'den sinaps yapmadan geçerek m. dilatator pupillae'ye gider.",GRAYH+" – Orbita; "+NET)
q(A,"Kulak anatomi","Utriculus ve sacculus'ta denge (statik ve lineer ivme) reseptörlerinin bulunduğu yapı aşağıdakilerden hangisidir?",
 "Macula",["Crista ampullaris","Organum spirale (Corti)","Stria vascularis","Helicotrema"],
 "Utriculus ve sacculus'ta macula utriculi ve macula sacculi bulunur; tüy hücreleri otolit zarı ile örtülüdür. Ampulla'lardaki crista ampullaris açısal ivmeyi, Corti organı işitmeyi algılar.",GRAYH+" – İç kulak; "+GUY)

F="Fizyoloji"
q(F,"Ağrı","Ağrı reseptörleri ile ilgili aşağıdakilerden hangisi doğrudur?",
 "Çok az adapte olurlar veya hiç adapte olmazlar",["Kapsüllü özel reseptörlerdir","Yalnızca mekanik uyaranlara yanıt verirler","Beyin dokusunda çok yoğundurlar","Hızlı adapte olan reseptörlerdir"],
 "Ağrı reseptörleri serbest sinir uçlarıdır; mekanik, termal ve kimyasal uyaranlara yanıt verir. Çok az adapte olurlar, hatta uyarı sürdükçe duyarlılıkları artabilir (hiperaljezi); bu, kişiyi doku hasarı hakkında sürekli uyarır. Beyin parankiminde ağrı reseptörü yoktur.",GUY+" – Ağrı duyusu")
q(F,"Somatik duyu","Aşağıdaki reseptörlerden hangisi hızlı adapte olur?",
 "Meissner cisimciği",["Merkel diski","Ruffini sonlanması","Kas iğciği","Golgi tendon organı"],
 "Meissner ve Pacini cisimcikleri hızlı adapte olan (faz) reseptörlerdir ve hareket eden uyaranları algılar. Merkel diskleri, Ruffini sonlanmaları, kas iğciği ve Golgi tendon organı yavaş adapte olan (tonik) reseptörlerdir.",GUY+" – Somatik duyular")
q(F,"Tat fizyoloji","Umami tadı oluşturan ve algılanmasında T1R1/T1R3 reseptörlerinin rol oynadığı molekül aşağıdakilerden hangisidir?",
 "L-glutamat",["Sukroz","Kinin","Sodyum klorür","Hidrojen iyonu"],
 "Umami tadı L-glutamat (ör. monosodyum glutamat) ile oluşur ve T1R1/T1R3 heterodimeri ile algılanır. Sukroz tatlı, kinin acı, NaCl tuzlu, H⁺ ekşi tadı oluşturur.",GUY+" – Tat ve koku")
q(F,"Cerebellum fizyolojisi","Aşağıdakilerden hangisi serebellar lezyonlarda görülmez?",
 "İstirahat tremoru",["Dismetri","İntansiyonel tremor","Disdiadokokinezi","Nistagmus"],
 "Serebellar lezyonlarda dismetri, intansiyonel (hareket) tremoru, disdiadokokinezi, dizartri, hipotoni ve nistagmus görülür. İstirahat tremoru bazal gangliyon (Parkinson) hastalığının bulgusudur.",GUY+" – Cerebellum")
q(F,"Görme fizyolojisi","Çubuk hücreleri ile ilgili aşağıdakilerden hangisi doğrudur?",
 "Düşük ışıkta (gece) görmeden sorumludur ve rodopsin içerir",["Renkli görmeden sorumludur","Fovea centralis'te en yoğun bulunur","Işığa konilerden daha az duyarlıdır","Her biri tek bir ganglion hücresine bağlanır"],
 "Çubuklar rodopsin içerir, çok duyarlıdır ve skotopik (gece) görmeyi sağlar; fovea'da bulunmazlar, retina periferinde yoğundurlar. Çok sayıda çubuk tek ganglion hücresine yakınsar; bu duyarlılığı artırır ama keskinliği azaltır.",GUY+" – Retinanın reseptör fonksiyonu")
q(F,"BOS","Yatar pozisyonda normal BOS basıncı yaklaşık ne kadardır?",
 "10 mmHg (yaklaşık 130 mmH₂O)",["1 mmHg","40 mmHg","80 mmHg","120 mmHg"],
 "Yatar pozisyonda normal BOS basıncı ortalama 10 mmHg'dir (yaklaşık 130 mm su; normal aralık 65–195 mm su). Basınç, BOS üretimi ile araknoid villuslardan emilim arasındaki dengeyle belirlenir.",GUY+" – Beyin kan akımı, BOS")
q(F,"Bazal gangliyonlar","Bazal gangliyonlarda doğrudan yolun aktivasyonu aşağıdakilerden hangisine yol açar?",
 "Talamusun disinhibisyonu ile hareketin kolaylaşması",["Talamusun inhibisyonu ile hareketin baskılanması","Serebellar korteksin inhibisyonu","Omurilik motor nöronlarının doğrudan inhibisyonu","Dopamin salınımının azalması"],
 "Doğrudan yolda striatum, globus pallidus internus'u inhibe eder; böylece GPi'nin talamus üzerindeki inhibisyonu kalkar ve talamokortikal aktivite artarak hareket kolaylaşır. Dolaylı yol ise hareketi baskılar; dopamin D1 ile doğrudan yolu uyarır, D2 ile dolaylı yolu inhibe eder.",GUY+" – Bazal gangliyonlar")
q(F,"Koku fizyoloji","Koku reseptör hücreleri ile ilgili aşağıdakilerden hangisi doğrudur?",
 "Bazal hücrelerden yaşam boyu yenilenebilen bipolar nöronlardır",["Epitel kökenli, aksonsuz reseptör hücreleridir","Talamusta sinaps yaparlar","Yalnızca dilin üzerinde bulunurlar","İyonotropik reseptörlerle uyarılırlar"],
 "Koku reseptör hücreleri doğrudan aksonlarını bulbus olfactorius'a gönderen bipolar nöronlardır; koku epitelindeki bazal kök hücrelerden yaklaşık 1–2 ayda bir yenilenirler. Koku molekülleri G proteinine kenetli reseptörlere bağlanır.",GUY+" – Tat ve koku; "+JUNQ)
q(F,"Vestibüler sistem","Utrikulus ve sakkulus makulalarındaki otolitler (otokonyalar) aşağıdakilerden hangisinden oluşur?",
 "Kalsiyum karbonat kristalleri",["Kalsiyum fosfat kristalleri","Sodyum klorür kristalleri","Kolesterol kristalleri","Ürik asit kristalleri"],
 "Otolitler jelatinöz otolit zarı içine gömülü kalsiyum karbonat kristalleridir. Endolenften daha yoğun oldukları için başın eğilmesi ve lineer ivmelenmeyle yer değiştirerek tüy hücrelerini uyarırlar. Yerinden kopan otokonyalar BPPV'ye yol açar.",GUY+" – Vestibüler duyular")
q(F,"Ağrı – analjezi sistemi","Aşağıdakilerden hangisi endojen opioid peptit değildir?",
 "Substans P",["β-endorfin","Met-enkefalin","Leu-enkefalin","Dinorfin"],
 "Endojen opioidler β-endorfin, enkefalinler (met- ve leu-) ve dinorfindir; beyin analjezi sisteminde ağrı iletimini baskılarlar. Substans P ise C lifleri tarafından salgılanan ve yavaş ağrının iletiminde rol oynayan bir nörotransmitterdir.",GUY+" – Ağrı duyusu")
q(F,"Spinal refleksler","Gerilme (miyotatik) refleksinin afferent kolunu oluşturan lif aşağıdakilerden hangisidir?",
 "Kas iğciğinden çıkan Ia lifleri",["Golgi tendon organından çıkan Ib lifleri","C lifleri","Gama motor lifler","Aδ lifleri"],
 "Kas gerildiğinde kas iğciğinin primer sonlanmalarından çıkan Ia lifleri omurilikte aynı kasın alfa motor nöronlarıyla doğrudan sinaps yapar (monosinaptik refleks). Patellar refleks buna örnektir. Ib lifleri Golgi tendon organından gelir.",GUY+" – Omurilik motor fonksiyonları")
q(F,"İşitme fizyolojisi","Yüksek şiddetli seslerde m. stapedius ve m. tensor tympani'nin refleks kasılmasının (attenuation refleksi) temel işlevi aşağıdakilerden hangisidir?",
 "Kemikçik zincirinin hareketini sınırlayarak kokleayı yüksek seslere karşı korumak",["Yüksek frekanslı sesleri güçlendirmek","Östaki borusunu açmak","Endolenf üretimini artırmak","Ses lokalizasyonunu sağlamak"],
 "Yüksek sese maruz kalındığında 40–80 ms içinde iki kas kasılarak kemikçik zincirini sertleştirir ve özellikle düşük frekanslı seslerin iletimini azaltır. Bu, kokleayı zararlı titreşimlere karşı korur ve gürültülü ortamda konuşmanın ayırt edilmesine yardımcı olur.",GUY+" – İşitme duyusu")
q(F,"Kan-beyin bariyeri","Kan-beyin bariyerinin yapısal temelini oluşturan özellik aşağıdakilerden hangisidir?",
 "Beyin kapiller endotel hücreleri arasındaki sıkı bağlantılar",["Kapiller endotelinde geniş fenestrasyonlar","Nöron gövdelerinin kapillerleri sarması","Araknoid zarın kapillerleri örtmesi","Mikroglialar arasındaki boşluk bağlantıları"],
 "Beyin kapillerlerinde endotel hücreleri sıkı bağlantılarla birbirine bağlıdır, fenestrasyon ve pinositoz çok azdır. Bazal lamina, perisitler ve astrosit ayakçıkları da bariyerin oluşmasına katkıda bulunur.",GUY+" – Beyin kan akımı ve kan-beyin bariyeri")
q(F,"İşitme fizyolojisi","Sesin şiddeti (yüksekliği) arttığında aşağıdakilerden hangisi meydana gelir?",
 "Baziler membranın titreşim genliği artar, daha fazla tüy hücresi uyarılır ve sinir liflerinin ateşleme hızı artar",["Baziler membranın titreşen bölgesi helikotremaya kayar","Tüy hücrelerinin sayısı azalır","Sinir liflerinin ateşleme hızı azalır","Endokoklear potansiyel tersine döner"],
 "Ses şiddeti üç mekanizmayla kodlanır: titreşim genliğinin artmasıyla sinir uçlarının daha hızlı uyarılması, titreşen bölgenin genişlemesiyle daha fazla tüy hücresinin uyarılması ve yüksek şiddette dış tüy hücrelerinin de katkısı. Frekans ise titreşen bölgenin yeriyle kodlanır.",GUY+" – İşitme duyusu")
q(F,"Cerebellum fizyolojisi","Serebellar kortekste paralel lifler hangi hücrelerin aksonlarıdır?",
 "Granül hücreleri",["Purkinje hücreleri","Sepet hücreleri","Golgi hücreleri","Nucleus olivaris inferior nöronları"],
 "Yosunsu lifler granül hücrelerini uyarır; granül hücrelerin aksonları moleküler tabakaya çıkarak T şeklinde ayrılır ve folyalara paralel seyreden paralel lifleri oluşturur. Paralel lifler çok sayıda Purkinje hücre dendritiyle uyarıcı sinaps yapar.",GUY+" – Cerebellum; "+JUNQ)
q(F,"Tat fizyoloji","Tat tomurcuğundaki reseptör hücreleri yaklaşık ne kadar sürede yenilenir?",
 "Yaklaşık 10 günde",["Yaklaşık 1 saatte","Yaklaşık 6 ayda","Yaklaşık 1 yılda","Yenilenmez"],
 "Tat hücreleri çevredeki epitel hücrelerinin mitozuyla sürekli yenilenir; ömürleri yaklaşık 10 gündür. Yaşlılıkta tat tomurcuğu sayısının azalması tat duyusunun zayıflamasına katkıda bulunur.",GUY+" – Tat ve koku")
q(F,"İşitme fizyolojisi","Yuvarlak pencerenin (fenestra cochleae) işlevi aşağıdakilerden hangisidir?",
 "Oval pencereden gelen basınç dalgası sırasında perilenfin yer değiştirmesine izin vermek",["Sesi kemikçik zincirine iletmek","Endolenf salgılamak","Orta kulak basıncını dış ortamla eşitlemek","Yüksek frekanslı sesleri güçlendirmek"],
 "Sıvılar sıkıştırılamaz; stapes oval pencereyi içeri ittiğinde scala tympani sonundaki yuvarlak pencere orta kulağa doğru bombeleşerek perilenfin hareket etmesine olanak tanır. Böylece baziler membran titreşebilir. Orta kulak basıncını Östaki borusu eşitler.",GUY+" – İşitme duyusu")
q(F,"Somatik duyu","Gyrus postcentralis'teki duyusal homunkulusta en geniş temsil alanına sahip bölgeler aşağıdakilerden hangisidir?",
 "El (özellikle başparmak), dudaklar ve yüz",["Gövde ve sırt","Uyluk ve bacak","Ayak tabanı ve topuk","Omuz ve kol"],
 "Kortikal temsil alanının büyüklüğü bölgenin büyüklüğüne değil, duyusal reseptör yoğunluğuna bağlıdır. Dudaklar, yüz, dil ve el parmakları (özellikle başparmak) en geniş alanı kaplar; gövde ve proksimal ekstremiteler küçük temsil edilir.",GUY+" – Somatik duyular")
q(F,"Serebral kan akımı","Beyin kan akımının otoregülasyonla sabit tutulduğu ortalama arter basıncı aralığı yaklaşık aşağıdakilerden hangisidir?",
 "60–140 mmHg",["10–40 mmHg","20–60 mmHg","150–250 mmHg","200–300 mmHg"],
 "Ortalama arter basıncı yaklaşık 60 ile 140 mmHg arasında değiştiğinde serebral damarlar çaplarını ayarlayarak beyin kan akımını sabit tutar. Kronik hipertansiyonda bu eğri daha yüksek basınçlara kayar.",GUY+" – Beyin kan akımı")
q(F,"BOS","Araknoid villuslarda BOS emiliminin bozulması sonucu gelişen ve ventriküller ile subaraknoid aralığın birlikte genişlediği hidrosefali tipi aşağıdakilerden hangisidir?",
 "Komünikan hidrosefali",["Obstrüktif (nonkomünikan) hidrosefali","Ex vacuo hidrosefali","Aquadukt stenozu","Dandy-Walker malformasyonu"],
 "Ventrikül sistemi içinde tıkanıklık yoksa ve emilim (araknoid villuslar) bozulmuşsa ventriküller ile subaraknoid aralık arasındaki bağlantı açık kalır; buna komünikan hidrosefali denir. Ventrikül içi tıkanıklıkta (ör. aquadukt stenozu) obstrüktif hidrosefali gelişir.",GUY+" – BOS; "+ADAMS)
q(F,"Görme fizyolojisi","Retinada aksiyon potansiyeli ile sinyal ileten ve aksonları n. opticus'u oluşturan hücreler aşağıdakilerden hangisidir?",
 "Ganglion hücreleri",["Çubuk hücreleri","Koni hücreleri","Bipolar hücreler","Horizontal hücreler"],
 "Fotoreseptörler, bipolar ve horizontal hücreler sinyalleri elektrotonik (dereceli potansiyel) olarak iletir. Ganglion hücreleri ise aksiyon potansiyeli üretir ve aksonları n. opticus'u oluşturur.",GUY+" – Retinanın nöral fonksiyonu")
q(F,"Vestibüler sistem","Vestibüler tüy hücreleri ile ilgili aşağıdakilerden hangisi doğrudur?",
 "İstirahatte de sürekli düşük düzeyde nörotransmitter salgılar ve afferent liflerde tonik ateşleme oluşturur",["İstirahatte hiç nörotransmitter salgılamaz","Stereosilyalar kinosilyumdan uzaklaşınca depolarize olur","Aksiyon potansiyeli ile uyarılır","Perilenf içindeki K⁺ ile depolarize olur"],
 "Vestibüler afferent lifler istirahatte saniyede yaklaşık 100 impulsluk tonik ateşleme gösterir. Stereosilyaların kinosilyuma doğru bükülmesi ateşlemeyi artırır, ters yönde bükülmesi azaltır; böylece hareketin iki yönü de kodlanır.",GUY+" – Vestibüler duyular")
q(F,"Görme yolları","Colliculus superior'un temel işlevi aşağıdakilerden hangisidir?",
 "Ani görsel uyaranlara doğru gözlerin ve başın refleks olarak yönlendirilmesi",["Renklerin bilinçli algılanması","Sesin frekansının analiz edilmesi","Pupilla ışık refleksinin efferent kolunu oluşturmak","Tat bilgisinin talamusa iletilmesi"],
 "Colliculus superior retinadan ve görme korteksinden lif alır; ani bir görsel (ve işitsel) uyarana göz ve başın hızlıca çevrilmesini sağlar. Bilinçli görme LGN üzerinden oksipital kortekste gerçekleşir; pupilla refleksi area pretectalis üzerinden yürür.",GUY+" – Görme: santral nörofizyoloji")
q(F,"Görme fizyolojisi","Derinlik algısının (stereopsis) temel mekanizması aşağıdakilerden hangisidir?",
 "İki gözün retinasındaki görüntüler arasındaki farkın (binoküler paralaks) değerlendirilmesi",["Yalnızca koni hücrelerinin uyarılması","Pupillanın daralması","Lensin akomodasyonu","Tek gözle bakıldığında görüntünün büyüklüğü"],
 "Gözler arasındaki yaklaşık 5 cm'lik mesafe nedeniyle yakın cisimlerin iki retinadaki görüntüleri farklı noktalara düşer; görme korteksi bu farkı derinlik bilgisine dönüştürür. Uzak cisimlerde derinlik daha çok görüntü büyüklüğü ve hareket paralaksı ile algılanır.",GUY+" – Göz: görmenin optiği")

B="Tıbbi Biyokimya"
q(B,"Monoaminerjik sistem","Tirozin hidroksilaz enziminin ürünü aşağıdakilerden hangisidir?",
 "L-DOPA",["Dopamin","Noradrenalin","Adrenalin","Fenilalanin"],
 "Tirozin hidroksilaz tirozini L-DOPA'ya (dihidroksifenilalanin) çevirir; bu, katekolamin sentezinin hız kısıtlayıcı basamağıdır. Ardından DOPA dekarboksilaz ile dopamin, dopamin β-hidroksilaz ile noradrenalin oluşur.",HARP+" – Katekolamin sentezi")
q(B,"Monoaminerjik sistem","Noradrenalinden adrenalin sentezi vücutta en fazla hangi dokuda gerçekleşir?",
 "Adrenal medulla",["Adrenal korteks","Karaciğer","Tiroid bezi","Pankreas"],
 "Adrenalini sentezleyen feniletanolamin N-metiltransferaz (PNMT) en fazla adrenal medullanın kromaffin hücrelerinde bulunur; adrenal korteksten gelen kortizol bu enzimi indükler. Adrenal medulla salgısının yaklaşık %80'i adrenalindir.",HARP+" – Katekolamin sentezi")
q(B,"Monoaminerjik sistem","Katekolaminleri metil grubu ekleyerek inaktive eden enzim aşağıdakilerden hangisidir?",
 "Katekol-O-metiltransferaz (COMT)",["Monoamin oksidaz (MAO)","Tirozin hidroksilaz","Dopamin β-hidroksilaz","Asetilkolinesteraz"],
 "COMT, S-adenozilmetiyoninden aldığı metil grubunu katekol halkasına ekleyerek katekolaminleri (ör. noradrenalin → normetanefrin) inaktive eder. MAO ise oksidatif deaminasyonla yıkım yapar.",HARP+" – Katekolaminlerin yıkımı")
q(B,"Monoaminerjik sistem","Serotoninin idrarla atılan başlıca yıkım ürünü aşağıdakilerden hangisidir?",
 "5-hidroksiindolasetik asit (5-HİAA)",["Vanilmandelik asit (VMA)","Homovanilik asit (HVA)","Ürik asit","Metanefrin"],
 "Serotonin MAO ve aldehit dehidrogenaz ile 5-HİAA'ya yıkılır ve idrarla atılır; idrarda 5-HİAA artışı karsinoid tümörü düşündürür. VMA ve metanefrin katekolaminlerin, HVA dopaminin yıkım ürünüdür.",HARP+" – Triptofan ve serotonin metabolizması")
q(B,"Serebral aminoasit metabolizması","Glutamat aşağıdaki sitrik asit döngüsü ara ürünlerinden hangisinden oluşur?",
 "α-ketoglutarat",["Oksaloasetat","Süksinat","Fumarat","Sitrat"],
 "α-ketoglutarat transaminasyon veya glutamat dehidrogenaz reaksiyonu ile glutamata dönüşür. Bu nedenle beyinde glukoz metabolizması ile glutamat ve GABA sentezi birbirine bağlıdır. Oksaloasetat transaminasyonla aspartatı oluşturur.",HARP+" – Aminoasit metabolizması")
q(B,"Serebral glukoz metabolizması","Aerobik koşullarda beyinde glikolizin son ürünü olup mitokondriye girerek asetil-KoA'ya dönüşen molekül aşağıdakilerden hangisidir?",
 "Piruvat",["Laktat","Gliserol","Glukoz-6-fosfat","Oksaloasetat"],
 "Glikolizin son ürünü piruvattır. Oksijen varlığında piruvat mitokondriye girer, piruvat dehidrogenaz (tiamin, B1 vitamini gerektirir) ile asetil-KoA'ya dönüşür ve sitrik asit döngüsüne katılır. Oksijen yetersizliğinde laktata indirgenir.",HARP+" – Glikoliz ve piruvat oksidasyonu")
q(B,"Nörotransmitter metabolizması","Asetilkolinesteraz enzimi asetilkolini hangi ürünlere yıkar?",
 "Kolin ve asetat",["Kolin ve asetil-KoA","Glisin ve asetat","Serin ve kolin","Betain ve asetat"],
 "Asetilkolinesteraz sinaptik aralıkta asetilkolini hızla kolin ve asetata hidrolize eder. Kolin sinir ucuna geri alınarak yeniden asetilkolin sentezinde kullanılır.",HARP+" – Aminoasitlerden özel ürünler; "+KATZ)
q(B,"Serebral lipit metabolizması","Beyin gri maddesinde ve nöron membranlarında bol bulunan, sialik asit (N-asetilnöraminik asit) içeren glikosfingolipitler aşağıdakilerden hangisidir?",
 "Gangliozidler",["Trigliseritler","Kolesterol esterleri","Fosfatidilkolinler","Serbest yağ asitleri"],
 "Gangliozidler seramide bağlı oligosakkarit zincirinde sialik asit içeren glikosfingolipitlerdir; özellikle nöron membranlarında yoğundur. Lizozomal yıkım enzimlerinin eksikliğinde birikirler (ör. Tay-Sachs hastalığında GM2).",HARP+" – Glikolipitler ve sfingolipitler")
q(B,"Görme biyokimyası","A vitamini eksikliğinde ortaya çıkan ilk göz bulgusu genellikle aşağıdakilerden hangisidir?",
 "Gece körlüğü",["Renk körlüğü","Katarakt","Glokom","Miyopi"],
 "A vitamini eksikliğinde rodopsin yeterince yenilenemez ve çubuk hücrelerinin işlevi bozulur; ilk bulgu gece körlüğüdür (niktalopi). İlerlemiş eksiklikte kseroftalmi, Bitot lekeleri ve keratomalazi gelişir.",HARP+" – Yağda çözünen vitaminler: A vitamini")
q(B,"Nörotransmitter metabolizması","Omurilikte başlıca inhibitör nörotransmitter olarak görev yapan aminoasit aşağıdakilerden hangisidir?",
 "Glisin",["Glutamat","Aspartat","Tirozin","Lizin"],
 "Glisin özellikle omurilik ve beyin sapında başlıca inhibitör nörotransmitterdir; Cl⁻ kanallarını açarak hiperpolarizasyon yapar. Striknin glisin reseptörlerini bloke ederek konvülsiyona yol açar. Beyinde başlıca inhibitör nörotransmitter GABA'dır.",HARP+" – Aminoasitlerden özel ürünler; "+GUY)
q(B,"Monoaminerjik sistem","Dopaminin başlıca yıkım ürünü aşağıdakilerden hangisidir?",
 "Homovanilik asit (HVA)",["5-hidroksiindolasetik asit (5-HİAA)","Vanilmandelik asit (VMA)","Ürik asit","Kreatinin"],
 "Dopamin MAO ve COMT ile homovanilik aside yıkılır. Noradrenalin ve adrenalinin başlıca yıkım ürünü VMA, serotoninin ise 5-HİAA'dır.",HARP+" – Katekolaminlerin yıkımı")

H="Histoloji ve Embriyoloji"
q(H,"Sinir dokusu","Nöronda aksiyon potansiyelinin başladığı bölge aşağıdakilerden hangisidir?",
 "Akson tepeciği (başlangıç segmenti)",["Dendritlerin ucu","Nissl cisimciklerinin bulunduğu perikaryon","Akson terminali","Ranvier düğümleri arasındaki internodal segment"],
 "Akson tepeciği ve başlangıç segmentinde voltaj kapılı Na⁺ kanalları çok yoğundur ve eşik değeri en düşüktür; bu nedenle aksiyon potansiyeli burada başlar. Bu bölgede Nissl cisimciği bulunmaz.",JUNQ+" – Sinir dokusu")
q(H,"Sinir dokusu","Ranvier düğümleri ile ilgili aşağıdakilerden hangisi doğrudur?",
 "Miyelin kılıfının kesintiye uğradığı, voltaj kapılı Na⁺ kanallarının yoğun olduğu bölgelerdir",["Akson terminalinde sinaps yapılan bölgelerdir","Miyelinin en kalın olduğu bölgelerdir","Yalnızca miyelinsiz liflerde bulunur","Nöron gövdesinde protein sentezinin yapıldığı yerlerdir"],
 "Ranvier düğümleri iki komşu miyelin segmenti arasındaki çıplak akson bölgeleridir. Na⁺ kanallarının burada yoğunlaşması aksiyon potansiyelinin düğümden düğüme sıçramasına (saltatorik iletim) ve iletim hızının artmasına olanak tanır.",JUNQ+" – Sinir dokusu; "+GUY)
q(H,"Deri histolojisi","Epidermisi oluşturan epitel tipi aşağıdakilerden hangisidir?",
 "Çok katlı yassı keratinize epitel",["Tek katlı kübik epitel","Çok sıralı silyalı silindirik epitel","Değişici (transisyonel) epitel","Tek katlı yassı epitel"],
 "Epidermis keratinositlerden oluşan çok katlı yassı keratinize epiteldir; içten dışa stratum basale, spinosum, granulosum, (kalın deride lucidum) ve corneum tabakalarından oluşur. Damar içermez, dermisten difüzyonla beslenir.",JUNQ+" – Deri")
q(H,"Deri histolojisi","Epidermisin bazal tabakasında yer alan ve dokunma duyusunda mekanoreseptör olarak görev yapan hücre aşağıdakilerden hangisidir?",
 "Merkel hücresi",["Langerhans hücresi","Melanosit","Mast hücresi","Fibroblast"],
 "Merkel hücreleri stratum basale'de yer alır ve altlarındaki afferent sinir uçlarıyla Merkel diskini oluşturarak hafif dokunma ve basıncı algılar. Özellikle parmak uçlarında yoğundur.",JUNQ+" – Deri")
q(H,"Beyindeki hücreler","Beyin ventriküllerini ve omuriliğin canalis centralis'ini döşeyen hücreler aşağıdakilerden hangisidir?",
 "Ependim hücreleri",["Oligodendrositler","Mikroglialar","Schwann hücreleri","Satellit hücreler"],
 "Ependim hücreleri ventrikülleri ve canalis centralis'i döşeyen kübik-silindirik, silyalı ve mikrovilluslu epitel benzeri glia hücreleridir; silyaları BOS akımına katkıda bulunur. Koroid pleksusta modifiye ependim hücreleri BOS salgılar.",JUNQ+" – Sinir dokusu")
q(H,"Beyindeki hücreler","Merkezi sinir sisteminde fagositoz yaparak hasarlı doku artıklarını temizleyen ve bağışıklık yanıtında rol oynayan hücre aşağıdakilerden hangisidir?",
 "Mikroglia",["Astrosit","Oligodendrosit","Ependim hücresi","Purkinje hücresi"],
 "Mikroglialar MSS'nin yerleşik makrofajlarıdır; hasar ve enfeksiyonda aktive olup fagositoz yapar, sitokin salgılar ve antijen sunar. Küçük, uzun ve dallı uzantılara sahip hücrelerdir.",JUNQ+" – Sinir dokusu")
q(H,"Embriyoloji – nöral krest","Nöral krest hücreleri embriyoda nereden köken alır?",
 "Nöral katlantıların (nöral plağın kenarlarının) dorsal uçlarından",["Notokorddan","Endodermden","Somitlerden","Ara mezodermden"],
 "Nöral katlantılar birleşip nöral tüp oluşurken katlantıların uç kısmındaki hücreler ayrılarak nöral krest hücrelerini oluşturur. Bu hücreler göç ederek duyusal ve otonom gangliyonlar, Schwann hücreleri, melanositler ve adrenal medulla gibi birçok yapıyı oluşturur.",LANG+" – Merkezi sinir sistemi ve nöral krest")
q(H,"Embriyoloji – beyin vezikülleri","Mesencephalon'un boşluğu gelişim sonunda aşağıdakilerden hangisini oluşturur?",
 "Aqueductus cerebri",["Ventriculus tertius","Ventriculus quartus","Ventriculi laterales","Canalis centralis"],
 "Telencephalon'un boşluğu lateral ventrikülleri, diencephalon'un boşluğu üçüncü ventrikülü, mesencephalon'un boşluğu aqueductus cerebri'yi ve rhombencephalon'un boşluğu dördüncü ventrikülü oluşturur.",LANG+" – Merkezi sinir sistemi")
q(H,"Embriyoloji – nöral tüp","Nöral tüp defektlerinde (ör. anensefali, açık spina bifida) maternal serum ve amniyon sıvısında düzeyi artan belirteç aşağıdakilerden hangisidir?",
 "α-fetoprotein (AFP)",["İnsan koryonik gonadotropini (hCG)","Östriol","İnhibin A","Prolaktin"],
 "Açık nöral tüp defektlerinde fetal AFP amniyon sıvısına ve maternal dolaşıma geçer; maternal serum AFP düzeyi yükselir. Gebelik öncesi ve erken gebelikte folik asit kullanımı bu defektlerin riskini belirgin şekilde azaltır.",LANG+" – Merkezi sinir sistemi")
q(H,"Embriyoloji – beyin vezikülleri","Corpus striatum (bazal çekirdekler) hangi beyin vezikülünden gelişir?",
 "Telencephalon",["Diencephalon","Mesencephalon","Metencephalon","Myelencephalon"],
 "Telencephalon'dan serebral hemisferler, bazal çekirdekler (corpus striatum) ve lateral ventriküller gelişir. Thalamus ve hypothalamus diencephalon'dan gelişir.",LANG+" – Merkezi sinir sistemi")

P="Tıbbi Farmakoloji"
q(P,"Otonom sinir sistemine etkili ilaçlar","Ameliyat sonunda nondepolarizan kas gevşeticinin (rokuronyum) etkisini geri çevirmek için atropin veya glikopirolat ile birlikte verilen ilaç aşağıdakilerden hangisidir?",
 "Neostigmin",["Süksinilkolin","Dantrolen","Pralidoksim","Fizostigmin"],
 "Neostigmin asetilkolinesterazı inhibe ederek nöromüsküler kavşakta asetilkolini artırır ve nondepolarizan blokajı kompetitif olarak geri çevirir. Muskarinik yan etkileri (bradikardi, salivasyon) önlemek için antimuskarinik ilaçla birlikte verilir.",KATZ+" – Kolinesteraz inhibitörleri ve kas gevşeticiler")
q(P,"Genel anestezikler","Aşağıdaki inhalasyon anesteziklerinden hangisinin analjezik etkisi belirgindir ve diş hekimliği ile doğumda kullanılabilir?",
 "Azot protoksit (N₂O)",["Halotan","Sevofluran","Desfluran","İzofluran"],
 "N₂O potensi düşük (MAK >%100) ancak analjezik etkisi belirgin bir gazdır; düşük konsantrasyonlarda analjezi ve sedasyon sağlar. Volatil ajanların analjezik etkisi ise zayıftır.",KATZ+" – Genel anestezikler")
q(P,"Otonom sinir sistemine etkili ilaçlar","Aşağıdakilerden hangisi atropin zehirlenmesinde görülmez?",
 "Miyozis",["Taşikardi","Kuru ve kızarık deri","Hipertermi","Deliryum"],
 "Atropin zehirlenmesi 'kuru (ter ve tükürük yok), sıcak (hipertermi), kırmızı (vazodilatasyon), kör (midriyazis, siklopleji), deli (deliryum)' şeklinde özetlenir; taşikardi ve idrar retansiyonu görülür. Miyozis kolinerjik (muskarinik) uyarının bulgusudur.",KATZ+" – Kolinoseptör blokerleri")
q(P,"Genel anestezikler","Barbitüratların kullanımının kesin kontrendike olduğu durum aşağıdakilerden hangisidir?",
 "Akut intermitan porfiri",["Epilepsi","Kafa içi basınç artışı","Hipertansiyon","Hipertiroidi"],
 "Barbitüratlar karaciğerde δ-aminolevulinik asit sentazı indükleyerek porfirin sentezini artırır ve akut porfiri atağını tetikleyebilir. Barbitüratlar serebral metabolizmayı azalttığından kafa içi basınç artışında ve antiepileptik olarak kullanılabilir.",KATZ+" – Sedatif-hipnotikler")
q(P,"İlaçların beyne geçişi","İkinci kuşak antihistaminiklerin (ör. feksofenadin) birinci kuşağa göre daha az sedasyon yapmasının temel nedeni aşağıdakilerden hangisidir?",
 "Daha az lipofilik olmaları ve P-glikoprotein substratı olmaları nedeniyle kan-beyin bariyerini az geçmeleri",["H1 reseptörlerine hiç bağlanmamaları","Karaciğerde ilk geçişte tamamen yıkılmaları","Yarı ömürlerinin çok kısa olması","Yalnızca H2 reseptörlerini bloke etmeleri"],
 "Birinci kuşak antihistaminikler (difenhidramin) lipofiliktir ve bariyeri kolayca geçerek santral H1 blokajı ile sedasyon yapar. İkinci kuşak ilaçlar daha polardır ve P-glikoprotein ile beyinden uzaklaştırılır.",KATZ+" – Histamin ve antihistaminikler")
q(P,"Lokal anestezikler","Aşağıdaki lokal anesteziklerden hangisinin etki süresi en uzundur?",
 "Bupivakain",["Prokain","Lidokain","Klorprokain","Benzokain"],
 "Bupivakain yüksek lipofilisitesi ve proteine bağlanma oranı nedeniyle uzun etkilidir (2–4 saat veya daha uzun); epidural ve sinir bloklarında kullanılır. Prokain ve klorprokain kısa, lidokain orta etkilidir.",KATZ+" – Lokal anestezikler")
q(P,"Otonom sinir sistemine etkili ilaçlar","Astım tedavisinde kullanılan salbutamolun (β2 agonisti) en sık görülen yan etkisi aşağıdakilerden hangisidir?",
 "İskelet kası tremoru",["Bradikardi","Bronkospazm","Miyozis","Hiperkalemi"],
 "β2 agonistler iskelet kasındaki β2 reseptörleri aracılığıyla tremor yapar. Ayrıca taşikardi (β1 ve refleks), hipokalemi (K⁺'un hücre içine geçişi) ve hiperglisemi görülebilir.",KATZ+" – Adrenoseptör agonistleri; Astım tedavisi")
q(P,"Otonom sinir sistemine etkili ilaçlar","Feokromositoma ameliyatı öncesinde kullanılan, α reseptörlerini irreversibl (kovalent) olarak bloke eden ilaç aşağıdakilerden hangisidir?",
 "Fenoksibenzamin",["Prazosin","Fentolamin","Propranolol","Klonidin"],
 "Fenoksibenzamin α1 ve α2 reseptörlerine kovalent bağlanır; etkisi yeni reseptör sentezlenene kadar (günlerce) sürer. Fentolamin reversibl α blokördür; β blokör ancak α blokajı sağlandıktan sonra eklenir.",KATZ+" – Adrenoseptör antagonistleri")
q(P,"Genel anestezikler","Ketamin anestezisinden uyanan bir hastada görülebilecek en karakteristik yan etki aşağıdakilerden hangisidir?",
 "Halüsinasyon ve canlı rüyalar (derlenme reaksiyonu)",["Belirgin bradikardi","Adrenal supresyon","Malign hipertermi","Methemoglobinemi"],
 "Ketamin dissosiyatif anestezi yapar; derlenme sırasında halüsinasyon, canlı rüyalar ve deliryum görülebilir. Benzodiazepinlerle birlikte verilerek bu etki azaltılabilir.",KATZ+" – Genel anestezikler")
q(P,"Otonom sinir sistemine etkili ilaçlar","Kalpte kalp hızını azaltan muskarinik reseptör alt tipi ve kenetli olduğu G proteini hangi seçenekte doğru verilmiştir?",
 "M2 – Gi",["M1 – Gq","M3 – Gq","M2 – Gs","M4 – Gs"],
 "Kalpteki M2 reseptörleri Gi'ye kenetlidir; cAMP'yi azaltır ve K⁺ kanallarını açarak SA düğümünde hiperpolarizasyon ve bradikardi yapar. M1, M3 ve M5 Gq'ye kenetlidir.",KATZ+" – Otonom farmakolojiye giriş")

N="Nöroloji"
q(N,"Beyin sapı sendromları","Dil dışarı çıkarıldığında sola deviye olan ve sağ hemipleji ile sağ tarafta vibrasyon ve pozisyon duyusu kaybı bulunan bir hastada lezyon en olası nerededir?",
 "Sol medulla oblongata'nın medial kısmı (medial medüller sendrom)",["Sağ medulla oblongata'nın lateral kısmı","Sol mesencephalon ventral kısmı","Sağ capsula interna","Sol serebellar hemisfer"],
 "Medial medüller sendromda (a. spinalis anterior veya a. vertebralis dalları) aynı taraf n. hypoglossus (dil lezyon tarafına deviye), karşı taraf pyramis (hemipleji) ve lemniscus medialis (derin duyu kaybı) etkilenir.",ADAMS+" – Beyin sapı vasküler sendromları")
q(N,"Meningeal irritasyon","Aşağıdakilerden hangisi/hangileri meningeal irritasyon bulgusudur?<br>I. Ense sertliği<br>II. Kernig bulgusu<br>III. Brudzinski bulgusu<br>IV. Romberg bulgusu",
 "Yalnız I, II ve III",["Yalnız IV","Yalnız I ve IV","Yalnız II ve IV","I, II, III ve IV"],
 "Menenjit ve subaraknoid kanamada ense sertliği, Kernig ve Brudzinski bulguları meningeal irritasyonu gösterir. Romberg bulgusu propriyoseptif (duyusal) ataksiyi değerlendiren bir testtir.",ADAMS+" – Menenjit ve BOS")
q(N,"Kognitif fonksiyonlar – bellek","Yeni bilgileri öğrenememe (anterograd amnezi) en çok hangi yapının iki taraflı hasarı ile ilişkilidir?",
 "Hippocampus",["Nucleus caudatus","Cerebellum","Gyrus precentralis","Lobus occipitalis"],
 "Hippocampus yeni bilgilerin uzun süreli belleğe aktarılmasında (konsolidasyon) kritik rol oynar. İki taraflı hippocampal hasarda (ör. H.M. vakası, hipoksi, Alzheimer) kişi yeni bilgi öğrenemez, eski anılar görece korunur.",ADAMS+" – Bellek bozuklukları; "+GUY)
q(N,"Duyu muayenesi – omurilik lezyonları","Her iki omuz ve kolda pelerin tarzında ağrı ve ısı duyusu kaybı olan, aynı bölgede dokunma ve pozisyon duyusu korunmuş bir hastada en olası tanı nedir?",
 "Siringomiyeli (santral kord lezyonu)",["Brown-Séquard sendromu","Distal simetrik polinöropati","Posterior kord sendromu","C6 radikülopatisi"],
 "Canalis centralis çevresindeki genişleme, commissura alba anterior'da çaprazlaşan spinotalamik lifleri etkiler. Bu nedenle tutulan segmentlerde iki taraflı ağrı ve ısı kaybı olur, dorsal kolonlar korunduğu için dokunma ve pozisyon duyusu sağlamdır (disosiye duyu kaybı).",ADAMS+" – Omurilik hastalıkları; "+SNELL)
q(N,"Nörolojik muayene","Gözler açıkken dengede durabilen ancak gözler kapanınca belirgin şekilde sallanan bir hastada (Romberg pozitif) en olası bozukluk hangisidir?",
 "Propriyoseptif (duyusal) ataksi – dorsal kolon veya periferik sinir tutulumu",["Serebellar vermis lezyonu","Bazal gangliyon lezyonu","Frontal lob lezyonu","Kas hastalığı (miyopati)"],
 "Dengenin korunmasında görme, vestibüler sistem ve propriyosepsiyon birlikte çalışır. Propriyosepsiyon bozuk olan hasta gözü açıkken görme ile kompanse eder, gözü kapanınca düşer. Serebellar ataksi ise gözler açıkken de belirgindir.",ADAMS+" – Nörolojik muayene")

BF="Biyofizik"
q(BF,"Işığın kırılması","Işığın kırılması ile ilgili aşağıdaki ifadelerden hangisi/hangileri doğrudur?<br>I. Işık az yoğun ortamdan çok yoğun ortama geçerken normale yaklaşarak kırılır.<br>II. Kırılma indisi, ışığın boşluktaki hızının ortamdaki hızına oranıdır.<br>III. Korneanın kırılma indisi havanınkinden büyüktür.<br>IV. Işık tüm ortamlarda aynı hızla yayılır.",
 "Yalnız I, II ve III",["Yalnız IV","Yalnız I ve IV","Yalnız II ve IV","I, II, III ve IV"],
 "Işık yoğun ortamda yavaşlar; bu nedenle kırılma indisi n = c/v olarak tanımlanır ve ortama göre değişir (IV yanlış). Hava (n≈1) ile kornea (n≈1,38) arasındaki büyük indis farkı nedeniyle gözün en güçlü kırıcı yüzeyi kornea ön yüzüdür.",GUY+" – Göz: görmenin optiği")
q(BF,"Ses biyofiziği","Desibel ölçeği ile ilgili aşağıdaki ifadelerden hangisi/hangileri doğrudur?<br>I. Desibel, ses şiddetini logaritmik olarak ifade eden bir birimdir.<br>II. Ses şiddetinin 10 kat artması ses şiddet düzeyini 100 dB artırır.<br>III. Normal işitme eşiği 0 dB olarak kabul edilir.<br>IV. Yaklaşık 120–130 dB'lik sesler ağrı oluşturabilir.",
 "Yalnız I, III ve IV",["Yalnız I ve II","Yalnız II","Yalnız II ve IV","I, II, III ve IV"],
 "Ses şiddet düzeyi L = 10·log(I/I₀) dB'dir; şiddetin 10 kat artması 10 dB, 100 kat artması 20 dB artış demektir (II yanlış). 0 dB normal işitme eşiğidir; 120–130 dB civarındaki sesler ağrı ve akustik travma oluşturabilir.",GUY+" – İşitme duyusu")

K="Kulak Burun Boğaz Hastalıkları"
q(K,"İşitme kaybı – akort çatalı testleri","Sol kulakta sensörinöral işitme kaybı olan bir hastada akort çatalı testlerinin beklenen sonucu aşağıdakilerden hangisidir?",
 "Weber sağa lateralize, Rinne solda pozitif",["Weber sola lateralize, Rinne solda negatif","Weber sola lateralize, Rinne solda pozitif","Weber sağa lateralize, Rinne solda negatif","Weber ortada, Rinne iki tarafta negatif"],
 "Sensörinöral kayıpta hava yolu kemik yolundan hâlâ iyidir (Rinne pozitif), Weber testinde ses sağlam kulağa lateralize olur. İletim tipi kayıpta ise Rinne negatif olur ve Weber hasta kulağa lateralize olur.",CUMM+" – Klinik işitme değerlendirmesi")
