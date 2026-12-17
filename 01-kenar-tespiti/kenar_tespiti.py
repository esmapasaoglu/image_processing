"""Kenar Tespiti: Sobel, Laplacian ve Canny yöntemlerini karşılaştırır.

Kullanım:
    python kenar_tespiti.py --girdi ../ornekler/sekiller.png
    python kenar_tespiti.py --girdi foto.jpg --alt 50 --ust 150 --goster
"""
import argparse
from pathlib import Path

import cv2
import numpy as np


def sobel(gri: np.ndarray) -> np.ndarray:
    gx = cv2.Sobel(gri, cv2.CV_64F, 1, 0, ksize=3)
    gy = cv2.Sobel(gri, cv2.CV_64F, 0, 1, ksize=3)
    buyukluk = np.hypot(gx, gy)
    return np.uint8(np.clip(buyukluk / buyukluk.max() * 255, 0, 255))


def laplacian(gri: np.ndarray) -> np.ndarray:
    return cv2.convertScaleAbs(cv2.Laplacian(gri, cv2.CV_64F, ksize=3))


def canny(gri: np.ndarray, alt: int, ust: int) -> np.ndarray:
    return cv2.Canny(gri, alt, ust)


def otomatik_canny(gri: np.ndarray, sigma: float = 0.33) -> np.ndarray:
    """Eşikleri medyan parlaklığa göre otomatik seçer."""
    medyan = np.median(gri)
    alt = int(max(0, (1.0 - sigma) * medyan))
    ust = int(min(255, (1.0 + sigma) * medyan))
    return cv2.Canny(gri, alt, ust)


def etiketle(img: np.ndarray, metin: str) -> np.ndarray:
    img = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR) if img.ndim == 2 else img.copy()
    cv2.rectangle(img, (0, 0), (img.shape[1], 32), (0, 0, 0), -1)
    cv2.putText(img, metin, (8, 23), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
    return img


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--girdi", required=True, help="Girdi görüntüsünün yolu")
    p.add_argument("--cikti", default="ciktilar", help="Çıktı klasörü")
    p.add_argument("--alt", type=int, default=50, help="Canny alt eşik")
    p.add_argument("--ust", type=int, default=150, help="Canny üst eşik")
    p.add_argument("--goster", action="store_true", help="Sonucu pencerede göster")
    a = p.parse_args()

    img = cv2.imread(a.girdi)
    if img is None:
        raise SystemExit(f"Görüntü okunamadı: {a.girdi}")

    gri = cv2.GaussianBlur(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY), (5, 5), 1.4)
    sonuclar = {
        "sobel": sobel(gri),
        "laplacian": laplacian(gri),
        "canny": canny(gri, a.alt, a.ust),
        "canny_otomatik": otomatik_canny(gri),
    }

    cikti = Path(a.cikti)
    cikti.mkdir(parents=True, exist_ok=True)
    for ad, sonuc in sonuclar.items():
        cv2.imwrite(str(cikti / f"{ad}.png"), sonuc)

    ust_satir = np.hstack([etiketle(img, "Orijinal"), etiketle(sonuclar["sobel"], "Sobel")])
    alt_satir = np.hstack([etiketle(sonuclar["laplacian"], "Laplacian"), etiketle(sonuclar["canny"], "Canny")])
    karsilastirma = np.vstack([ust_satir, alt_satir])
    cv2.imwrite(str(cikti / "karsilastirma.png"), karsilastirma)
    print(f"Sonuçlar kaydedildi: {cikti.resolve()}")

    if a.goster:
        cv2.imshow("Kenar Tespiti", karsilastirma)
        cv2.waitKey(0)
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
