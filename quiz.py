import json, random, importlib, html
L="ABCDE"
def build(mod, out, title, key, minutes, seed=2026):
    Q=importlib.import_module(mod).Q; rng=random.Random(seed); data=[]
    for i,x in enumerate(Q,1):
        opts=[x['correct']]+x['dis']; rng.shuffle(opts)
        data.append(dict(n=i,d=x['dept'],t=x['topic'],s=x['stem'],o=opts,a=opts.index(x['correct']),e=x['expl'],r=x['src']))
    t=open("quiz_template.html").read().replace("__DATA__",json.dumps(data,ensure_ascii=False)).replace("__TITLE__",title).replace("__KEY__",key).replace("__MIN__",str(minutes))
    open(out,"w").write(t); return data
d1=build("sorular","site/beyin-duyular.html","Beyin ve Duyular Deneme Sınavı 1","bd_deneme_v2",130)
d3=build("sorular2","site/beyin-duyular-2.html","Beyin ve Duyular Deneme Sınavı 2","bd_deneme2_v1",130,seed=777)
build("sorular3","site/beyin-duyular-3.html","Beyin ve Duyular Deneme Sınavı 3","bd_deneme3_v1",130,seed=31)
build("sorular4","site/beyin-duyular-4.html","Beyin ve Duyular Deneme Sınavı 4","bd_deneme4_v1",130,seed=4242)
build("sorular5","site/beyin-duyular-5.html","Beyin ve Duyular Deneme Sınavı 5","bd_deneme5_v1",130,seed=5005)
build("fizyo_mini","site/fizyoloji-mini.html","Fizyoloji Mini Deneme","fizyo_mini_v1",30,seed=11)
build("farma_mini","site/farmakoloji-mini.html","Farmakoloji Mini Deneme","farma_mini_v1",30,seed=12)
build("biyo_mini","site/biyokimya-mini.html","Biyokimya Mini Deneme","biyo_mini_v1",30,seed=13)
d2=build("farma_sinav","site/farmakoloji.html","Farmakoloji Deneme Sınavı","farma_deneme_v1",45)
import collections; print(collections.Counter(L[x['a']] for x in d3)); print(''.join(L[x['a']] for x in d1[:20])); print(''.join(L[x['a']] for x in d3[:20]))
# çözümler + konu anlatımı
from farma_data import COZ, KONU, KATZ, GG, LIP
css="""body{margin:0;font-family:system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;background:#f3f4f6;color:#1f2937;line-height:1.55}
header{background:#1e3a5f;color:#fff;padding:12px 16px}header a{color:#fde68a;text-decoration:none}
main{max-width:900px;margin:16px auto;padding:0 12px}h2{color:#1e3a5f;border-bottom:2px solid #1e3a5f;padding-bottom:4px;margin-top:28px}
.c{background:#fff;border-radius:10px;padding:12px 16px;margin-bottom:10px;box-shadow:0 1px 3px #0002}
.ans{display:inline-block;background:#dcfce7;color:#166534;font-weight:700;padding:2px 8px;border-radius:5px;margin:4px 0}
nav a{display:inline-block;margin:4px 6px 4px 0;padding:6px 10px;background:#fff;border-radius:6px;text-decoration:none;color:#1e3a5f;box-shadow:0 1px 2px #0002}
.cta{display:inline-block;background:#f59e0b;color:#111;font-weight:700;padding:10px 16px;border-radius:8px;text-decoration:none;margin-top:10px}
li{margin-bottom:6px}.src{color:#555;font-size:14px;font-style:italic}"""
h=[f"<!DOCTYPE html><html lang='tr'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>Farmakoloji – Çözümler ve Konu Anlatımı</title><style>{css}</style></head><body>",
"<header><a href='index.html'>← Ana sayfa</a> · <b>Farmakoloji – Soru Çözümleri ve Konu Anlatımı</b></header><main>",
"<nav><a href='#cozum'>Soru çözümleri (24)</a>"+"".join(f"<a href='#k{i}'>{html.escape(k[0])}</a>" for i,k in enumerate(KONU))+"<a href='farmakoloji.html'>Farmakoloji denemesine geç →</a></nav>",
"<h2 id='cozum'>Geçmiş Sınav Sorularının Çözümleri</h2><p class='src'>Soru numaraları gönderdiğiniz metindeki numaralardır. 'Resmi anahtar' notu olan sorularda cevap fakültenin cevap anahtarına göre verilmiş, tartışmalı noktalar açıklamada belirtilmiştir.</p>"]
for no,ozet,cev,ac in COZ:
    h.append(f"<div class='c'><b>Soru {no}.</b> {html.escape(ozet)}<br><span class='ans'>Cevap: {html.escape(cev)}</span><br>{html.escape(ac)}</div>")
for i,(bas,mad) in enumerate(KONU):
    h.append(f"<h2 id='k{i}'>{html.escape(bas)}</h2><div class='c'><ul>"+"".join(f"<li>{html.escape(m)}</li>" for m in mad)+"</ul></div>")
h.append(f"<p class='src'>Kaynaklar: {KATZ}; {GG}; {LIP}.</p><a class='cta' href='farmakoloji.html'>Farmakoloji deneme sınavını başlat →</a></main></body></html>")
open("site/farmakoloji-cozumler.html","w").write("\n".join(h))
from notlar import NOTLAR
for sayfa,bas,mini,kay,konular in NOTLAR:
    h=[f"<!DOCTYPE html><html lang='tr'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>{bas}</title><style>{css}</style></head><body>",
    f"<header><a href='index.html'>← Ana sayfa</a> · <b>{bas}</b></header><main>",
    "<nav>"+"".join(f"<a href='#k{i}'>{html.escape(k[0])}</a>" for i,k in enumerate(konular))+f"<a href='{mini}'>Mini denemeye geç →</a></nav>"]
    for i,(k,mad) in enumerate(konular):
        h.append(f"<h2 id='k{i}'>{html.escape(k)}</h2><div class='c'><ul>"+"".join(f"<li>{html.escape(m)}</li>" for m in mad)+"</ul></div>")
    h.append(f"<p class='src'>Kaynaklar: {html.escape(kay)}.</p><a class='cta' href='{mini}'>Mini denemeyi başlat →</a></main></body></html>")
    open("site/"+sayfa,"w").write("\n".join(h))
from etik_build import build_etik
build_etik()
ed1=build("etik_deneme1","site/etik-deneme-1.html","Etik ve Tıbbi Araştırma Deneme Sınavı 1","etik_deneme1_v1",100,seed=101)
ed2=build("etik_deneme2","site/etik-deneme-2.html","Etik ve Tıbbi Araştırma Deneme Sınavı 2","etik_deneme2_v1",100,seed=202)
ed3=build("etik_deneme3","site/etik-deneme-3.html","Etik ve Tıbbi Araştırma Deneme Sınavı 3","etik_deneme3_v1",100,seed=303)
print("Etik Deneme 1-3 answer balance:", [dict(collections.Counter(L[x['a']] for x in d)) for d in (ed1,ed2,ed3)])
idx=f"""<!DOCTYPE html><html lang='tr'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>Tıp Blok Çalışma – Deneme Sınavları ve Notlar</title><style>{css}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:14px}}.card{{background:#fff;border-radius:12px;padding:18px;box-shadow:0 1px 4px #0002;text-decoration:none;color:inherit;display:block}}.card:hover{{box-shadow:0 3px 10px #0003}}.card h3{{margin:0 0 6px;color:#1e3a5f}}h2:first-child{{margin-top:8px}}</style></head><body>
<header><b>OMÜ Tıp – Blok Sınavları ve Konu Notları</b></header><main>
<h2>Etik ve Tıbbi Araştırma Teknikleri Bloğu</h2>
<div class='grid'>
<a class='card' href='etik-deneme-1.html'><h3>Etik Deneme Sınavı 1 (Özgün)</h3>80 soru · 100 dk<br>Biyoistatistik (35), Epidemiyoloji (13), Araştırma/Yazım (14), Tıp &amp; Lab Etiği (18)</a>
<a class='card' href='etik-deneme-2.html'><h3>Etik Deneme Sınavı 2 (Özgün)</h3>80 soru · 100 dk<br>Aynı blok dağılımında ve seviyede yeni özgün sorular</a>
<a class='card' href='etik-deneme-3.html'><h3>Etik Deneme Sınavı 3 (Özgün)</h3>80 soru · 100 dk<br>Aynı blok dağılımında ve seviyede yeni özgün sorular</a>
<a class='card' href='etik-2025-2026.html'><h3>Etik 2025–2026 Blok Sonu</h3>80 soru · 100 dk<br>Çıkmış sorular, grafik/tablolar, resmi cevap anahtarı ve kaynaklı açıklamalar</a>
<a class='card' href='etik-2024-2025.html'><h3>Etik 2024–2025 Blok Sonu</h3>80 soru · 100 dk<br>Çıkmış sorular, grafik/tablolar, resmi cevap anahtarı ve kaynaklı açıklamalar</a>
<a class='card' href='etik-2023-2024.html'><h3>Etik 2023–2024 Blok Sonu</h3>80 soru · 100 dk<br>Çıkmış sorular, grafik/tablolar, resmi cevap anahtarı ve kaynaklı açıklamalar</a>
<a class='card' href='etik-2022-2023.html'><h3>Etik 2022–2023 Blok Sonu</h3>80 soru · 100 dk<br>Çıkmış sorular, grafik/tablolar, resmi cevap anahtarı ve kaynaklı açıklamalar</a>
<a class='card' href='etik-finaller.html'><h3>Etik Final Çıkmışları (2022–2025)</h3>36 soru · 45 dk<br>Son 3 yılın final çıkmışları, şekiller ve açıklamalı çözümler</a>
<a class='card' href='etik-notlar.html'><h3>Etik – Konu Anlatım Notları (37 Konu)</h3>Biyoistatistik, epidemiyoloji, bilimsel araştırma, tıp ve laboratuvar etiği özetleri + çıkmış dağılımı</a>
</div>
<h2>Beyin ve Duyular Bloğu</h2>
<div class='grid'>
<a class='card' href='beyin-duyular.html'><h3>Beyin ve Duyular Deneme Sınavı 1</h3>100 soru · 130 dk<br>Anatomi, fizyoloji, biyokimya, histoloji-embriyoloji, farmakoloji, nöroloji, biyofizik, KBB</a>
<a class='card' href='beyin-duyular-2.html'><h3>Beyin ve Duyular Deneme Sınavı 2</h3>100 soru · 130 dk<br>Aynı anabilim dalı dağılımında yeni sorular</a>
<a class='card' href='beyin-duyular-3.html'><h3>Beyin ve Duyular Deneme Sınavı 3</h3>100 soru · 130 dk<br>Aynı anabilim dalı dağılımında yeni sorular</a>
<a class='card' href='beyin-duyular-4.html'><h3>Beyin ve Duyular Deneme Sınavı 4</h3>100 soru · 130 dk<br>Aynı anabilim dalı dağılımında yeni sorular</a>
<a class='card' href='beyin-duyular-5.html'><h3>Beyin ve Duyular Deneme Sınavı 5</h3>100 soru · 130 dk<br>Aynı anabilim dalı dağılımında yeni sorular</a>
<a class='card' href='fizyoloji-mini.html'><h3>Fizyoloji Mini Deneme</h3>20 soru · 30 dk<br>Ağrı, görme, işitme-denge, tat-koku, motor sistem, BOS</a>
<a class='card' href='fizyoloji-notlar.html'><h3>Fizyoloji – Kısa Notlar</h3>Duyu sistemleri, motor sistem, beyin kan akımı ve BOS özetleri</a>
<a class='card' href='farmakoloji-mini.html'><h3>Farmakoloji Mini Deneme</h3>20 soru · 30 dk<br>Otonom ilaçlar, nöromüsküler blokerler, glokom, anestezikler</a>
<a class='card' href='farmakoloji-notlar.html'><h3>Farmakoloji – Kısa Notlar</h3>Kolinerjik-adrenerjik ilaçlar, glokom, lokal ve genel anestezik özetleri</a>
<a class='card' href='biyokimya-mini.html'><h3>Biyokimya Mini Deneme</h3>20 soru · 30 dk<br>Nörotransmitter sentezi, beyin enerji ve lipit metabolizması, vitaminler</a>
<a class='card' href='biyokimya-notlar.html'><h3>Biyokimya – Kısa Notlar</h3>Nörotransmitter yolları, beyin metabolizması, sinir dokusu lipitleri</a>
<a class='card' href='farmakoloji.html'><h3>Farmakoloji Deneme Sınavı</h3>32 soru · 45 dk<br>İlaçların beyne geçişi, lokal ve genel anestezikler, kolinerjik ve adrenerjik ilaçlar</a>
<a class='card' href='farmakoloji-cozumler.html'><h3>Farmakoloji Soru Çözümleri ve Konu Anlatımı</h3>Geçmiş sınavlardan 24 sorunun çözümü ve 6 konu özeti</a>
<a class='card' href='Beyin_ve_Duyular_Deneme_Sinavi_1.pdf'><h3>Deneme Sınavı 1 (PDF)</h3>Yazdırılabilir sürüm, cevap anahtarı ve açıklamalar</a>
<a class='card' href='Beyin_ve_Duyular_Deneme_Sinavi_2.pdf'><h3>Deneme Sınavı 2 (PDF)</h3>Yazdırılabilir sürüm, cevap anahtarı ve açıklamalar</a>
<a class='card' href='Beyin_ve_Duyular_Deneme_Sinavi_3.pdf'><h3>Deneme Sınavı 3 (PDF)</h3>Yazdırılabilir sürüm, cevap anahtarı ve açıklamalar</a>
<a class='card' href='Beyin_ve_Duyular_Deneme_Sinavi_4.pdf'><h3>Deneme Sınavı 4 (PDF)</h3>Yazdırılabilir sürüm, cevap anahtarı ve açıklamalar</a>
<a class='card' href='Beyin_ve_Duyular_Deneme_Sinavi_5.pdf'><h3>Deneme Sınavı 5 (PDF)</h3>Yazdırılabilir sürüm, cevap anahtarı ve açıklamalar</a>
</div></main></body></html>"""
open("site/index.html","w").write(idx)
