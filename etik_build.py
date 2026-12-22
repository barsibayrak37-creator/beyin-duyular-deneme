import html
import json
import os

L = "ABCDE"

PILLAR_SHORT = {
    "BİYOİSTATİSTİK": "Biyoistatistik",
    "HALK SAĞLIĞI VE EPİDEMİYOLOJİ": "Halk Sağlığı ve Epidemiyoloji",
    "BİLİMSEL ARAŞTIRMA TEKNİKLERİ VE YAZIM SÜRECİ": "Bilimsel Araştırma ve Yazım",
    "TIP ETİĞİ, HASTA HAKLARI VE LABORATUVAR ETİĞİ": "Tıp Etiği ve Laboratuvar Etiği",
}


def fmt_text(s):
    return html.escape(s).replace("\n", "<br>")


def build_etik():
    d = json.load(open("etik_data.json", encoding="utf-8"))
    tmpl = open("quiz_template.html", encoding="utf-8").read()
    tmap = {t["id"]: t for t in d["topics"]}

    def make_exam(qs, out, title, key, minutes, group_fn):
        items = []
        for idx, q in enumerate(qs, 1):
            t = tmap[q["topic_id"]]
            pillar = PILLAR_SHORT.get(t["pillar"], t["pillar"])
            opt_keys = [k for k in L if k in q["options"]]
            opts = [fmt_text(q["options"][k]) for k in opt_keys]
            ans_idx = opt_keys.index(q["answer"])
            imgs = ["etik-img/" + os.path.basename(p) for p in q.get("images", [])]
            item = dict(
                n=idx,
                g=group_fn(q),
                d=pillar,
                t=f"{t['id']}. {t['name']}",
                s=fmt_text(q["stem"]),
                o=opts,
                a=ans_idx,
                e=fmt_text(q["explanation"]),
                r=html.escape(q["source"]),
            )
            if imgs:
                item["imgs"] = imgs
            items.append(item)
        out_html = (
            tmpl.replace("__DATA__", json.dumps(items, ensure_ascii=False))
            .replace("__TITLE__", title)
            .replace("__KEY__", key)
            .replace("__MIN__", str(minutes))
        )
        open(out, "w", encoding="utf-8").write(out_html)
        return len(items)

    exams = [
        ("2025-2026", "site/etik-2025-2026.html", "Etik 2025–2026 Blok Sonu Sınavı", "etik_2526_v1", 100, "2025–2026 Blok Sonu Sınavı (1–80)"),
        ("2024-2025", "site/etik-2024-2025.html", "Etik 2024–2025 Blok Sonu Sınavı", "etik_2425_v1", 100, "2024–2025 Blok Sonu Sınavı (1–80)"),
        ("2023-2024", "site/etik-2023-2024.html", "Etik 2023–2024 Blok Sonu Sınavı", "etik_2324_v1", 100, "2023–2024 Blok Sonu Sınavı (1–80)"),
        ("2022-2023", "site/etik-2022-2023.html", "Etik 2022–2023 Blok Sonu Sınavı", "etik_2223_v1", 100, "2022–2023 Blok Sonu Sınavı (1–80)"),
    ]
    for ex_id, out, title, key, mins, grp in exams:
        qs = [q for q in d["questions"] if q["exam"] == ex_id]
        n = make_exam(qs, out, title, key, mins, lambda _q, g=grp: g)
        print(f"Built {out}: {n} questions")

    final_labels = {
        "Final-2024-2025": "2024–2025 Final Çıkmışları (12 Soru)",
        "Final-2023-2024": "2023–2024 Final Çıkmışları (12 Soru)",
        "Final-2022-2023": "2022–2023 Final Çıkmışları (12 Soru)",
    }
    final_qs = [q for q in d["questions"] if q["exam"] in final_labels]
    n_fin = make_exam(
        final_qs,
        "site/etik-finaller.html",
        "Etik Final Çıkmışları (2022–2025)",
        "etik_final_v1",
        45,
        lambda q: final_labels[q["exam"]],
    )
    print(f"Built site/etik-finaller.html: {n_fin} questions")

    build_etik_notes(d)


def build_etik_notes(d):
    css = """*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;background:#f3f4f6;color:#1f2937;line-height:1.58}
header{position:sticky;top:0;z-index:5;background:#1e3a5f;color:#fff;padding:12px 16px;box-shadow:0 2px 6px #0003}header a{color:#fde68a;text-decoration:none}
main{max-width:960px;margin:16px auto;padding:0 12px 40px}
h2{color:#1e3a5f;border-bottom:2px solid #1e3a5f;padding-bottom:4px;margin-top:32px;scroll-margin-top:64px}
h3{color:#1e3a5f;margin:0 0 8px;font-size:16px}
.sub{color:#4b5563;font-size:14px;margin:-4px 0 12px}
.c{background:#fff;border-radius:10px;padding:14px 18px;margin-bottom:12px;box-shadow:0 1px 3px #0002}
nav{margin-bottom:14px}nav a{display:inline-block;margin:4px 6px 4px 0;padding:6px 11px;background:#fff;border-radius:6px;text-decoration:none;color:#1e3a5f;font-weight:600;font-size:14px;box-shadow:0 1px 2px #0002}
nav a:hover{background:#eff6ff}
.cta{display:inline-block;background:#f59e0b;color:#111;font-weight:700;padding:10px 16px;border-radius:8px;text-decoration:none;margin:8px 8px 0 0}
ul{margin:6px 0 0;padding-left:20px}li{margin-bottom:6px}
.src{color:#555;font-size:13.5px;font-style:italic;margin-top:8px}
.tbl-wrap{overflow-x:auto;margin-top:10px}
table{border-collapse:collapse;width:100%;font-size:13.5px;background:#fff}
td,th{border:1px solid #d1d5db;padding:6px 9px;text-align:left;vertical-align:top}
th{background:#f3f4f6;color:#1e3a5f;font-weight:700}
td.num,th.num{text-align:center;font-variant-numeric:tabular-nums}
.note-box{background:#fffbeb;border-left:4px solid #f59e0b;padding:10px 14px;border-radius:6px;font-size:14px;margin:14px 0}"""

    nav_links = "".join(
        f"<a href='#p{i}'>{html.escape(n['short'])}</a>" for i, n in enumerate(d["notes"])
    )
    nav_links += "<a href='#dagilim'>Çıkmış Soru Dağılımı (37 Konu)</a>"
    nav_links += "<a href='etik-2025-2026.html'>2025–2026 Sınavına Geç →</a>"

    h = [
        f"<!DOCTYPE html><html lang='tr'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>Etik ve Tıbbi Araştırma Teknikleri – Konu Anlatım Notları</title><style>{css}</style></head><body>",
        "<header><a href='index.html'>← Ana sayfa</a> · <b>Etik ve Tıbbi Araştırma Teknikleri – Konu Anlatım Notları (37 Konu)</b></header><main>",
        f"<nav>{nav_links}</nav>",
        "<div class='note-box'><b>Sınav Notu:</b> Notlar 2022–2026 Blok Sonu (320 soru) ve Final (36 soru) çıkmışlarının tüm 37 konusunu kapsar. <b>2024–2025 Soru 22</b> resmi cevap anahtarında D (70/80 = NPV) basılmış olup, teorik PPV formülü (90/120 = E) ilgili sorunun açıklamasında ayrıca belirtilmiştir.</div>",
    ]

    for i, pillar in enumerate(d["notes"]):
        h.append(f"<h2 id='p{i}'>{html.escape(pillar['short'])}</h2>")
        if pillar.get("subtitle"):
            h.append(f"<p class='sub'>{html.escape(pillar['subtitle'])}</p>")
        for sec in pillar["sections"]:
            bullets = "".join(f"<li>{html.escape(b)}</li>" for b in sec["bullets"])
            tbl_html = ""
            if sec.get("table"):
                th = "".join(f"<th>{html.escape(c)}</th>" for c in sec["table"]["headers"])
                rows = "".join(
                    "<tr>" + "".join(f"<td>{html.escape(c)}</td>" for c in r) + "</tr>"
                    for r in sec["table"]["rows"]
                )
                tbl_html = f"<div class='tbl-wrap'><table><thead><tr>{th}</tr></thead><tbody>{rows}</tbody></table></div>"
            h.append(
                f"<div class='c'><h3>{html.escape(sec['title'])}</h3><ul>{bullets}</ul>{tbl_html}</div>"
            )
        if pillar.get("sources"):
            srcs = " · ".join(html.escape(s) for s in pillar["sources"])
            h.append(f"<p class='src'><b>Kaynaklar:</b> {srcs}</p>")

    # 37-topic past exam distribution table
    h.append("<h2 id='dagilim'>Çıkmış Soru Dağılımı (37 Konu · 356 Soru)</h2>")
    h.append("<div class='c'><div class='tbl-wrap'><table><thead><tr><th class='num'>#</th><th>Konu</th><th>Bölüm</th><th class='num'>25–26</th><th class='num'>24–25</th><th class='num'>23–24</th><th class='num'>22–23</th><th class='num'>Final</th><th class='num'>Toplam</th></tr></thead><tbody>")
    for t in d["topics"]:
        by = t["by_exam"]
        p_short = PILLAR_SHORT.get(t["pillar"], t["pillar"])
        h.append(
            f"<tr><td class='num'>{t['id']}</td><td>{html.escape(t['name'])}</td><td>{html.escape(p_short)}</td>"
            f"<td class='num'>{by.get('2025-2026', 0)}</td><td class='num'>{by.get('2024-2025', 0)}</td>"
            f"<td class='num'>{by.get('2023-2024', 0)}</td><td class='num'>{by.get('2022-2023', 0)}</td>"
            f"<td class='num'>{by.get('Finaller', 0)}</td><td class='num'><b>{t['total_all']}</b></td></tr>"
        )
    h.append("</tbody></table></div></div>")

    h.append(
        "<div>"
        "<a class='cta' href='etik-2025-2026.html'>2025–2026 Blok Sonu →</a>"
        "<a class='cta' href='etik-2024-2025.html'>2024–2025 Blok Sonu →</a>"
        "<a class='cta' href='etik-2023-2024.html'>2023–2024 Blok Sonu →</a>"
        "<a class='cta' href='etik-2022-2023.html'>2022–2023 Blok Sonu →</a>"
        "<a class='cta' href='etik-finaller.html'>Final Çıkmışları →</a>"
        "</div></main></body></html>"
    )
    open("site/etik-notlar.html", "w", encoding="utf-8").write("\n".join(h))
    print("Built site/etik-notlar.html")


if __name__ == "__main__":
    build_etik()
