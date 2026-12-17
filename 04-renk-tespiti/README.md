# 4. Renk Tabanlı Nesne Tespiti

Görüntüyü **HSV** renk uzayına çevirip belirli renk aralıklarını maskeler.
Morfolojik açma/kapama ile gürültüyü temizler, konturlardan sınırlayıcı kutu,
merkez noktası ve alan hesaplar. Desteklenen renkler: kırmızı, sarı, yeşil, mavi.

```bash
python renk_tespiti.py --girdi ../ornekler/sekiller.png
python renk_tespiti.py --girdi ../ornekler/sekiller.png --renk mavi
python renk_tespiti.py --kamera --renk kirmizi       # canlı webcam, çıkış: q
```

Neden HSV? RGB'de bir rengin tonu ışıkla birlikte üç kanalda birden değişir.
HSV'de ise renk tonu (H) tek kanaldadır, bu da aydınlatma değişimlerine karşı daha dayanıklı bir eşikleme sağlar.

![Sonuç](../goruntuler/renk_tespiti.png)
