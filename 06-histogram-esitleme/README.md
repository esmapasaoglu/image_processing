# 6. Histogram Eşitleme

Düşük kontrastlı görüntülerde piksel değerlerini tüm aralığa yayarak kontrastı artırır.

- **Global histogram eşitleme**: Tüm görüntü için tek bir dönüşüm
- **CLAHE**: Görüntüyü küçük karelere bölüp her birini ayrı eşitler; kontrast sınırı sayesinde gürültüyü aşırı büyütmez

Renkli görüntülerde renklerin bozulmaması için yalnızca **LAB** uzayındaki parlaklık (L) kanalı işlenir.
Sonuçta orijinal ve işlenmiş görüntüler histogramlarıyla birlikte tek bir grafikte gösterilir.

```bash
python histogram.py --girdi ../ornekler/dusuk_kontrast.png
python histogram.py --girdi foto.jpg --clip 3.0 --izgara 8
```

![Sonuç](../goruntuler/histogram.png)
