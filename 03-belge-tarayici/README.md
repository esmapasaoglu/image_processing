# 3. Belge Tarayıcı

Telefonla çekilmiş eğik bir belge fotoğrafını düz, taranmış bir görüntüye çevirir.

1. Gri tonlama, Gauss bulanıklaştırma ve Canny ile kenarları bulur
2. En büyük **dört köşeli konturu** belge olarak seçer (`approxPolyDP`)
3. Köşeleri sıralar ve **perspektif dönüşümü** ile kuş bakışı görünüm elde eder
4. **Uyarlamalı eşikleme** ile siyah-beyaz tarama efekti verir

```bash
python belge_tarayici.py --girdi ../ornekler/belge.png
```

Çıktılar: `1_kenarlar.png`, `2_tespit.png`, `3_duzeltilmis.png`, `4_taranmis.png`

<img src="../goruntuler/belge_tespit.png" width="55%"> <img src="../goruntuler/belge_taranmis.png" width="35%">

> İpucu: En iyi sonuç için belgeyi zıt renkli (koyu) bir zemin üzerinde fotoğraflayın.
