# 5. Yüz ve Göz Tespiti

OpenCV ile birlikte gelen önceden eğitilmiş **Haar Cascade** sınıflandırıcılarını kullanır.
Göz araması, hız ve doğruluk için yalnızca bulunan yüzün üst yarısında yapılır.
`--anonim` seçeneği yüzleri bulanıklaştırarak gizlilik sağlar.

```bash
python yuz_tespiti.py --girdi grup_fotografi.jpg
python yuz_tespiti.py --girdi grup_fotografi.jpg --anonim
python yuz_tespiti.py --kamera                     # canlı webcam, çıkış: q
```

> Bu proje için kendi fotoğrafınızı kullanın; depodaki sentetik örneklerde yüz yoktur.
> OpenCV 5'te Haar Cascade ana paketten çıkarıldığı için `opencv-python<5` gerekir.
