import json, random
from sorular import Q
L="ABCDE"; rng=random.Random(2026)
data=[]
for i,x in enumerate(Q,1):
    opts=[x['correct']]+x['dis']; rng.shuffle(opts)
    data.append(dict(n=i,d=x['dept'],t=x['topic'],s=x['stem'],o=opts,a=opts.index(x['correct']),e=x['expl'],r=x['src']))
tpl=open("quiz_template.html").read()
open("Beyin_ve_Duyular_Deneme_Sinavi.html","w").write(tpl.replace("__DATA__",json.dumps(data,ensure_ascii=False)))
print("".join(L[d['a']] for d in data[:20]))
