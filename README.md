Görüntü İşleme
Görüntü işleme, dijital görüntülerle çalışarak bilgi çıkarma ve manipülasyon yapma sürecidir. Bu alandaki temel amaç, bir görüntüden anlamlı bilgiler çıkarmak, görüntüdeki özellikleri vurgulamak veya görüntüyü iyileştirmek gibi hedeflere yönelik işlemler yapmaktır.
Bu kod, temel düzeyde görüntü işleme becerilerimi sergilemek amacıyla yazılmıştır.

1. Görüntüyü okuma,açma
2. Kırpma
3. Yeniden şekillendirme
4. Yatay ve Dikey birleştirme
5. BGR mantığı
6. Ağırlıklı Toplama
7. Filtreleme
8. Video yükleme
9. Video kamera açma,kaydetme


---

## Projeler

Python ve **OpenCV** ile hazırlanmış, temelden orta seviyeye altı görüntü işleme projesi.
Her proje tek bir dosyadan oluşur, komut satırından çalışır ve sonuçlarını `ciktilar/` klasörüne kaydeder.

| # | Proje | Konular |
|---|-------|---------|
| 1 | [Kenar Tespiti](01-kenar-tespiti) | Sobel, Laplacian, Canny, otomatik eşik seçimi |
| 2 | [Görüntü Filtreleri](02-goruntu-filtreleri) | Konvolüsyon çekirdekleri, sepya, karakalem, çizgi film efekti |
| 3 | [Belge Tarayıcı](03-belge-tarayici) | Kontur bulma, perspektif dönüşümü, uyarlamalı eşikleme |
| 4 | [Renk Tabanlı Nesne Tespiti](04-renk-tespiti) | HSV renk uzayı, maskeleme, morfolojik işlemler, webcam |
| 5 | [Yüz ve Göz Tespiti](05-yuz-tespiti) | Haar Cascade sınıflandırıcıları, yüz anonimleştirme, webcam |
| 6 | [Histogram Eşitleme](06-histogram-esitleme) | Histogram analizi, global eşitleme, CLAHE |

### Kurulum

```bash
git clone https://github.com/esmapasaoglu/image_processing.git
cd image_processing
python -m venv venv
venv\Scripts\activate        # Linux/macOS: source venv/bin/activate
pip install -r requirements.txt
```

> **Not:** OpenCV 5 sürümünde Haar Cascade sınıflandırıcıları ana paketten çıkarıldı.
> Bu yüzden `requirements.txt` dosyası OpenCV 4.x sürümünü kurar.

### Hızlı Başlangıç

Örnek görüntüler `ornekler/` klasöründe hazır. Silerseniz yeniden üretebilirsiniz:

```bash
python ornek_uret.py
```

Ardından herhangi bir projeyi çalıştırın:

```bash
cd 01-kenar-tespiti
python kenar_tespiti.py --girdi ../ornekler/sekiller.png --goster
```

Tüm betikler `--help` parametresini destekler.

### Örnek Sonuçlar

**Kenar Tespiti**
![Kenar tespiti](goruntuler/kenar_tespiti.png)

**Görüntü Filtreleri**
![Filtreler](goruntuler/filtreler.png)

**Belge Tarayıcı** — eğik fotoğraftan düz, taranmış belgeye

<img src="goruntuler/belge_tespit.png" width="48%"> <img src="goruntuler/belge_taranmis.png" width="30%">

**Renk Tabanlı Nesne Tespiti**
![Renk tespiti](goruntuler/renk_tespiti.png)

**Histogram Eşitleme**
![Histogram](goruntuler/histogram.png)

### Klasör Yapısı

```
image_processing/
├── *.py, scenery.jpg       # temel görüntü işleme örnekleri (1-9)
├── 01-kenar-tespiti/
├── 02-goruntu-filtreleri/
├── 03-belge-tarayici/
├── 04-renk-tespiti/
├── 05-yuz-tespiti/
├── 06-histogram-esitleme/
├── ornekler/               # örnek girdi görüntüleri
├── goruntuler/             # README'deki sonuç görselleri
├── ornek_uret.py           # örnek görüntü üretici
└── requirements.txt
```
