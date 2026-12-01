import random, collections, html, sys, importlib
Q=importlib.import_module(sys.argv[1]).Q
OUT=sys.argv[2]; TITLE=sys.argv[3]
L="ABCDE"
rng=random.Random(int(sys.argv[4]) if len(sys.argv)>4 else 2026)
for i,x in enumerate(Q,1):
    opts=[x['correct']]+x['dis']
    while True:
        rng.shuffle(opts)
        if True: break
    x['opts']=opts; x['ans']=L[opts.index(x['correct'])]; x['n']=i
# dengele: cevap dağılımı
print(collections.Counter(x['ans'] for x in Q))
depts=[]
for x in Q:
    if x['dept'] not in depts: depts.append(x['dept'])
rows=""
for d in depts:
    ns=[x['n'] for x in Q if x['dept']==d]
    rows+=f"<tr><td>{d}</td><td>{len(ns)}</td><td>{ns[0]} - {ns[-1]}</td></tr>"
css="""
@page{size:A4;margin:14mm 12mm}
body{font-family:'DejaVu Sans',sans-serif;font-size:9.4pt;line-height:1.32}
h1{text-align:center;font-size:15pt;margin:4px 0}
h2{font-size:12pt;border-bottom:2px solid #333;padding-bottom:3px;margin-top:6px}
.cover{text-align:center}
.cols{column-count:2;column-gap:9mm;column-rule:1px solid #bbb}
.q{break-inside:avoid;margin-bottom:9px}
.q b.num{margin-right:3px}
.opt{margin-left:14px}
.dept{column-span:all;background:#eee;padding:3px 6px;font-weight:bold;margin:8px 0 6px;border-left:4px solid #555}
table{border-collapse:collapse;margin:8px auto}
td,th{border:1px solid #777;padding:3px 8px}
.key td{text-align:center;padding:2px 6px}
.ex{break-inside:avoid;margin-bottom:8px;border-bottom:1px dotted #aaa;padding-bottom:5px}
.src{color:#444;font-style:italic;font-size:8.5pt}
.pb{break-before:page}
.small{font-size:8.5pt;color:#333}
"""
h=[f"<html><head><meta charset='utf-8'><style>{css}</style></head><body>"]
h.append("""<div class='cover'><h1>"""+TITLE+"""</h1>
<p>2. Sınıf · 100 soru · Önerilen süre: 130 dakika</p>
<p class='small'>Konu ve anabilim dalı dağılımı 2022–2023, 2023–2024, 2024–2025 ve 2025–2026 Beyin ve Duyular blok sınavlarına göre hazırlanmıştır.<br>
Sorular özgündür; açıklamalar Guyton & Hall, Gray's Anatomy, Netter, Sobotta, Snell, Junqueira, Langman/Moore, Harper/Lippincott, Katzung/Goodman & Gilman, Adams & Victor ve Cummings temel alınarak yazılmıştır.</p>
<table><tr><th>Anabilim Dalı</th><th>Soru Sayısı</th><th>Soru Numaraları</th></tr>"""+rows+"</table></div>")
h.append("<div class='cols'>")
cur=None
for x in Q:
    if x['dept']!=cur:
        cur=x['dept']; h.append(f"<div class='dept'>{cur}</div>")
    o="".join(f"<div class='opt'>{L[k]}) {html.escape(t)}</div>" for k,t in enumerate(x['opts']))
    h.append(f"<div class='q'><b class='num'>{x['n']}.</b> {x['stem']}{o}</div>")
h.append("</div>")
# cevap anahtarı
h.append("<div class='pb'><h2>Cevap Anahtarı</h2><table class='key'>")
for r in range(20):
    h.append("<tr>"+"".join(f"<td><b>{r+1+20*c}.</b> {Q[r+20*c]['ans']}</td>" for c in range(5))+"</tr>")
h.append("</table>")
# konu dağılımı
h.append("<h2>Konu Dağılımı</h2><div class='cols small'>")
for d in depts:
    c=collections.Counter(x['topic'] for x in Q if x['dept']==d)
    h.append(f"<p><b>{d}</b><br>"+"<br>".join(f"{t} ({n})" for t,n in c.items())+"</p>")
h.append("</div></div>")
# açıklamalar
h.append("<div class='pb'><h2>Açıklamalı Çözümler ve Kaynaklar</h2>")
for x in Q:
    h.append(f"<div class='ex'><b>{x['n']}. Cevap: {x['ans']}</b> <span class='small'>({x['dept']} – {x['topic']})</span><br>{html.escape(x['expl'])}<br><span class='src'>Kaynak: {html.escape(x['src'])}</span></div>")
h.append("</div></body></html>")
open(OUT,"w").write("\n".join(h))
