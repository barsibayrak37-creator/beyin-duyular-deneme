# -*- coding: utf-8 -*-
KATZ="Katzung, Basic & Clinical Pharmacology"
GG="Goodman & Gilman's The Pharmacological Basis of Therapeutics"
LIP="Lippincott Illustrated Reviews: Pharmacology"
Q=[]
def q(topic,stem,correct,dis,expl,src): Q.append(dict(dept=topic.split("|")[0],topic=topic.split("|")[1],stem=stem,correct=correct,dis=dis,expl=expl,src=src))
T="Kolinerjik ve antikolinerjik ilaçlar|"
q(T+"Antikolinesteraz zehirlenmesi","Organofosfat zehirlenmesinde bronkore, bradikardi ve miyozis gibi muskarinik bulguları gidermek için ilk verilmesi gereken ilaç aşağıdakilerden hangisidir?","Atropin",["Neostigmin","Pilokarpin","Fizostigmin","Betanekol"],
 "Organofosfatlar asetilkolinesterazı irreversibl inhibe eder ve ACh birikir. Muskarinik bulgular yüksek doz atropinle, salgılar kuruyana kadar tedavi edilir. Pralidoksim yaşlanma (aging) olmadan önce verilirse enzimi reaktive eder.",KATZ+" – Kolinesteraz inhibitörleri; "+LIP)
q(T+"Antimuskarinikler","Taşıt tutmasının (hareket hastalığı) önlenmesinde transdermal bant şeklinde kullanılan antimuskarinik ilaç aşağıdakilerden hangisidir?","Skopolamin",["Pilokarpin","Betanekol","Propranolol","Fenilefrin"],
 "Skopolamin KBB'yi kolayca geçen tersiyer bir amindir. Vestibüler sistemden kusma merkezine giden kolinerjik iletiyi baskılar; kulak arkasına uygulanan transdermal bant olarak kullanılır.",KATZ+" – Kolinoseptör blokerleri")
q(T+"Antimuskarinikler","Göz dibi muayenesi için kısa süreli midriyazis ve siklopleji sağlamak amacıyla tercih edilen ilaç aşağıdakilerden hangisidir?","Tropikamid",["Pilokarpin","Timolol","Asetazolamid","Latanoprost"],
 "Tropikamid ve siklopentolat kısa etkili antimuskariniklerdir (saatler). Atropinin göz üzerindeki etkisi 7–10 gün sürebildiği için muayenede tercih edilmez. Pilokarpin miyozis yapar.",KATZ+" – Kolinoseptör blokerleri; "+LIP)
q(T+"Kolinesteraz inhibitörleri","Myasthenia gravis tedavisinde kullanılan, kuaterner yapısı nedeniyle KBB'yi geçmeyen kolinesteraz inhibitörü aşağıdakilerden hangisidir?","Piridostigmin",["Fizostigmin","Atropin","Pralidoksim","Donepezil"],
 "Piridostigmin ve neostigmin kuaterner aminlerdir; santral etki göstermeden nöromüsküler kavşakta ACh miktarını artırırlar. Fizostigmin ve donepezil tersiyer yapıdadır, beyne geçer.",KATZ+" – Kolinomimetikler")
q(T+"Kolinesteraz inhibitörleri","Alzheimer hastalığında santral kolinerjik iletiyi artırmak amacıyla kullanılan kolinesteraz inhibitörü aşağıdakilerden hangisidir?","Donepezil",["Neostigmin","Piridostigmin","Edrofonyum","Betanekol"],
 "Donepezil, rivastigmin ve galantamin beyne geçen kolinesteraz inhibitörleridir ve Alzheimer hastalığında hafif semptomatik düzelme sağlar. Neostigmin ve piridostigmin beyne geçmez; edrofonyum çok kısa etkilidir.",KATZ+" – Kolinomimetikler; "+GG)
q(T+"Antimuskarinikler","Kuaterner yapısı nedeniyle KBB'yi geçmeyen ve inhalasyonla bronkodilatör olarak kullanılan antimuskarinik ilaç aşağıdakilerden hangisidir?","İpratropium",["Atropin","Skopolamin","Benztropin","Triheksifenidil"],
 "İpratropium ve tiotropium kuaterner amonyum bileşikleridir; inhalasyonla sistemik ve santral yan etki yapmadan bronkodilatasyon sağlar. Benztropin ve triheksifenidil beyne geçerek Parkinson tedavisinde kullanılır.",KATZ+" – Kolinoseptör blokerleri")
q(T+"Muskarinik reseptörler","Ekzokrin bezlerde, düz kasta ve damar endotelinde (NO salınımı) etkili olan, Gq proteinine kenetli muskarinik reseptör alt tipi aşağıdakilerden hangisidir?","M3",["M2","M4","Nm","Nn"],
 "M1, M3 ve M5 Gq'ya kenetlidir (fosfolipaz C – IP₃ – DAG). M2 ve M4 Gi'ye kenetlidir; M2 kalpte bradikardi yapar. Nikotinik reseptörler (Nm, Nn) iyon kanalıdır.",KATZ+" – Kolinomimetikler")
T="Nöromüsküler blokerler|"
q(T+"Depolarizan blokerler","Depolarizan nöromüsküler bloker olup faz I blokta fasikülasyonlara ve hiperkalemiye yol açabilen ilaç aşağıdakilerden hangisidir?","Süksinilkolin",["Rokuronyum","Vekuronyum","Atrakuryum","d-Tubokurarin"],
 "Süksinilkolin nikotinik reseptörde sürekli depolarizasyon oluşturur: önce fasikülasyon, sonra flask paralizi olur. Hücreden K⁺ çıkışı hiperkalemiye yol açabilir; malign hipertermiyi tetikleyebilir. Plazma psödokolinesterazı ile yıkılır.",KATZ+" – İskelet kası gevşeticileri")
q(T+"Blokun geri çevrilmesi","Rokuronyum ve vekuronyumu kapsülleyerek etkisini hızla ortadan kaldıran ilaç aşağıdakilerden hangisidir?","Sugammadeks",["Dantrolen","Flumazenil","Nalokson","Edrofonyum"],
 "Sugammadeks steroid yapılı nondepolarizan blokerleri plazmada bağlayıp etkisizleştiren bir siklodekstrindir. Neostigmin ise ACh miktarını artırarak blokajı geri çevirir; muskarinik yan etkileri önlemek için glikopirolat ile verilir.",KATZ+" – İskelet kası gevşeticileri")
T="Adrenerjik ilaçlar|"
q(T+"Adrenerjik agonistler","Düşük dozda D1 reseptörlerini uyararak böbrek damarlarında vazodilatasyon yapan katekolamin aşağıdakilerden hangisidir?","Dopamin",["Dobutamin","Fenilefrin","İzoproterenol","Noradrenalin"],
 "Dopamin dozla değişen etki gösterir: düşük dozda D1 (renal ve mezenterik vazodilatasyon), orta dozda β1 (pozitif inotropi), yüksek dozda α1 (vazokonstriksiyon).",KATZ+" – Adrenoseptör agonistleri")
q(T+"Adrenerjik antagonistler","Selektif α1 reseptör antagonisti olup ilk dozdan sonra belirgin postural hipotansiyon (ilk doz etkisi) yapabilen ilaç aşağıdakilerden hangisidir?","Prazosin",["Fenoksibenzamin","Fentolamin","Yohimbin","Klonidin"],
 "Prazosin, terazosin ve doksazosin selektif α1 blokerleridir; ilk doz senkopundan korunmak için düşük dozla ve yatarken başlanır. Fenoksibenzamin ve fentolamin nonselektif α blokerdir, yohimbin α2 antagonistidir.",KATZ+" – Adrenoseptör antagonistleri")
q(T+"İndirekt sempatomimetikler","Sinir uçlarından noradrenalin salınımını artıran ve KBB'yi kolayca geçerek santral uyarı yapan indirekt etkili sempatomimetik aşağıdakilerden hangisidir?","Amfetamin",["Dobutamin","Fenilefrin","İzoproterenol","Salbutamol"],
 "Amfetamin VMAT ve NET üzerinden katekolaminlerin sitoplazmaya ve sinaptik aralığa salınmasını sağlar; lipofilik olduğu için santral uyarı, iştahsızlık ve uykusuzluk yapar. Diğerleri direkt etkili agonistlerdir.",KATZ+" – Adrenoseptör agonistleri")
T="Glokom ilaçları|"
q(T+"Glokom","Asetazolamidin göz içi basıncını düşürme mekanizması aşağıdakilerden hangisidir?","Siliyer epitelde karbonik anhidrazı inhibe ederek humor aquosus yapımını azaltması",["M. ciliaris'i kasarak trabeküler dışa akımı artırması","Uveoskleral dışa akımı artırması","Siliyer epitelde β reseptörlerini bloke etmesi","Pupillayı genişleterek açıyı açması"],
 "Karbonik anhidraz inhibitörleri (asetazolamid sistemik, dorzolamid topikal) HCO₃⁻ ve sıvı salgısını azaltır. Pilokarpin trabeküler, latanoprost uveoskleral dışa akımı artırır; timolol β blokajıyla yapımı azaltır.",KATZ+" – Diüretikler ve glokom tedavisi")
q(T+"Glokom","Glokom tedavisinde kullanılan latanoprostun karakteristik yan etkisi aşağıdakilerden hangisidir?","İrisin kahverengi pigmentasyonunun artması",["Miyozis","Bradikardi","Bronkospazm","Metabolik asidoz"],
 "Prostaglandin F2α analogları (latanoprost) uveoskleral dışa akımı artırır. Yan etki olarak iris pigmentasyonu ve kirpik uzaması yapabilir. Bradikardi ve bronkospazm timolol, metabolik asidoz asetazolamid ile ilişkilidir.",KATZ+" – Otakoidler; glokom tedavisi")
T="Lokal anestezikler|"
q(T+"Lokal anestezikler","Aşağıdakilerden hangisi amid yapılı bir lokal anesteziktir?","Ropivakain",["Prokain","Tetrakain","Benzokain","Kokain"],
 "Amidlerin adında 'i' harfi iki kez geçer (lidokain, bupivakain, ropivakain, mepivakain, prilokain) ve karaciğerde metabolize edilir. Esterler (prokain, tetrakain, benzokain, kokain) plazma psödokolinesterazı ile yıkılır.",KATZ+" – Lokal anestezikler")
q(T+"Lokal anestezikler","Bir lokal anesteziğin etkisinin başlama hızını en çok belirleyen özellik aşağıdakilerden hangisidir?","pKa değeri (fizyolojik pH'ta noniyonize form oranı)",["Plazma proteinlerine bağlanma oranı","Molekül ağırlığı","Ester yapıda olması","Plazma kolinesteraz aktivitesi"],
 "pKa'sı fizyolojik pH'a yakın olan ilaçların noniyonize kısmı daha fazladır ve sinir membranını daha hızlı geçer. Potensi lipit çözünürlüğü, etki süresini ise proteine bağlanma ve vazokonstriksiyon belirler.",KATZ+" – Lokal anestezikler")
T="Genel anestezikler|"
q(T+"İnhalasyon anestezikleri","Azot protoksit (N₂O) kesildikten sonra alveollere hızla geçip oksijeni seyrelterek hipoksiye yol açmasına ne ad verilir?","Difüzyon hipoksisi",["Malign hipertermi","İkinci gaz etkisi","Halotan hepatiti","Redistribüsyon"],
 "N₂O kanda çok az çözünür; uygulama bitince büyük miktarda N₂O alveollere döner ve alveoler O₂'yi seyreltir. Bu nedenle anestezi sonunda birkaç dakika %100 O₂ verilir.",KATZ+" – Genel anestezikler")
q(T+"İnhalasyon anestezikleri","Metabolizması sonucu açığa çıkan florür iyonları nedeniyle nefrotoksisite (vazopressine dirençli poliüri) yaptığından artık kullanılmayan inhalasyon anesteziği aşağıdakilerden hangisidir?","Metoksifluran",["Desfluran","İzofluran","Azot protoksit","Halotan"],
 "Metoksifluran yüksek oranda metabolize edilir ve oluşan inorganik florür böbrek toplayıcı kanallarını etkiler. Halotan hepatotoksisite ve aritmi ile, desfluran havayolu irritasyonu ile bilinir.",KATZ+" – Genel anestezikler")
q(T+"İntravenöz anestezikler","Nöroleptanaljezi oluşturmak için birlikte kullanılan ilaç kombinasyonu aşağıdakilerden hangisidir?","Droperidol + fentanil",["Propofol + ketamin","Midazolam + flumazenil","Tiyopental + süksinilkolin","Atropin + neostigmin"],
 "Bir nöroleptik (droperidol) ile güçlü bir opioidin (fentanil) birlikte verilmesi, hastanın sakin, ilgisiz ama emirlere yanıt verebilir olduğu nöroleptanaljezi durumunu oluşturur; N₂O eklenirse nöroleptanestezi olur.",KATZ+" – Genel anestezikler")
q(T+"Anestezi yardımcıları","Anestezi sırasında verilen fentanile bağlı postoperatif solunum depresyonunu geri çevirmek için kullanılan ilaç aşağıdakilerden hangisidir?","Nalokson",["Flumazenil","Neostigmin","Sugammadeks","Dantrolen"],
 "Nalokson μ opioid reseptör antagonistidir. Etki süresi fentanilin etkisinden kısa olabileceği için tekrar dozlar gerekebilir. Flumazenil benzodiazepin, sugammadeks rokuronyum antagonistidir; dantrolen malign hipertermide kullanılır.",KATZ+" – Opioid analjezikler")
