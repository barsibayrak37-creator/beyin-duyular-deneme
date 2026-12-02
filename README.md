# Beyin ve Duyular Bloğu – Deneme Sınavları

2. sınıf Beyin ve Duyular blok sınavı için hazırlanmış deneme sınavları.

## İçerik (`site/`)

| Sayfa | Açıklama |
|---|---|
| `index.html` | Ana sayfa |
| `beyin-duyular.html` | Deneme Sınavı 1 – 100 soru, 130 dk, işaretlenebilir |
| `beyin-duyular-2.html` | Deneme Sınavı 2 – 100 soru, 130 dk, işaretlenebilir |
| `beyin-duyular-3.html`, `beyin-duyular-4.html` | Deneme Sınavı 3 ve 4 – 100 soru, 130 dk |
| `farmakoloji.html` | Farmakoloji denemesi – 32 soru, 45 dk |
| `farmakoloji-cozumler.html` | Geçmiş farmakoloji sorularının çözümleri ve konu anlatımı |
| `Beyin_ve_Duyular_Deneme_Sinavi_1.pdf`, `_2.pdf`, `_3.pdf`, `_4.pdf` | Yazdırılabilir sürümler (cevap anahtarı + açıklamalar) |

Anabilim dalı dağılımı: Anatomi 37, Fizyoloji 24, Tıbbi Biyokimya 11, Histoloji ve Embriyoloji 10, Tıbbi Farmakoloji 10, Nöroloji 5, Biyofizik 2, KBB 1.

## Yerelde çalıştırma

```bash
python3 -m http.server 8080 --directory site
```

## Soruları düzenleme ve yeniden oluşturma

Sorular `sorular.py` (Deneme 1), `sorular2.py` (Deneme 2), `farma_sinav.py` (farmakoloji denemesi) ve `farma_data.py` (çözümler, konu anlatımı) dosyalarındadır.

```bash
python3 quiz.py                                   # HTML sayfaları
python3 build.py sorular deneme.html "BAŞLIK" 2026 # PDF için HTML (Deneme 1)
python3 build.py sorular2 deneme2.html "BAŞLIK" 777
google-chrome --headless=new --no-pdf-header-footer --print-to-pdf=site/Beyin_ve_Duyular_Deneme_Sinavi_1.pdf deneme.html
```

Kaynaklar: Guyton & Hall, Gray's Anatomy, Netter, Sobotta, Snell, Junqueira, Langman/Moore, Harper/Lippincott, Katzung, Goodman & Gilman, Adams & Victor, Cummings.
