# 2. Görüntü Filtreleri

Konvolüsyon çekirdekleri ve renk dönüşümleriyle sekiz filtre:

| Filtre | Yöntem |
|--------|--------|
| `gri` | BGR → gri tonlama |
| `bulanik` | 15×15 Gauss bulanıklaştırma |
| `keskin` | Keskinleştirme çekirdeği |
| `sepya` | Renk dönüşüm matrisi |
| `negatif` | Bit düzeyinde ters çevirme |
| `kabartma` | Yönlü türev çekirdeği (emboss) |
| `karakalem` | Ters bulanık görüntüyle "color dodge" |
| `karikatur` | Bilateral filtre + uyarlamalı eşikle kenar |

```bash
python filtreler.py --girdi ../ornekler/sekiller.png            # hepsi
python filtreler.py --girdi foto.jpg --filtre karakalem --goster
```

![Sonuç](../goruntuler/filtreler.png)
