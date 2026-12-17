# 1. Kenar Tespiti

Bir görüntüdeki kenarları dört yöntemle bulur ve karşılaştırır:

- **Sobel**: Yatay ve dikey gradyanların büyüklüğü
- **Laplacian**: İkinci türev, her yöndeki ani değişimler
- **Canny**: Gürültü azaltma, gradyan, maksimum olmayanı bastırma ve histerezis eşikleme
- **Otomatik Canny**: Eşikleri görüntünün medyan parlaklığından hesaplar

```bash
python kenar_tespiti.py --girdi ../ornekler/sekiller.png
python kenar_tespiti.py --girdi foto.jpg --alt 30 --ust 100 --goster
```

| Parametre | Açıklama | Varsayılan |
|-----------|----------|------------|
| `--girdi` | Girdi görüntüsü | zorunlu |
| `--alt`, `--ust` | Canny eşikleri | 50, 150 |
| `--cikti` | Çıktı klasörü | `ciktilar` |
| `--goster` | Sonucu pencerede göster | kapalı |

![Sonuç](../goruntuler/kenar_tespiti.png)
