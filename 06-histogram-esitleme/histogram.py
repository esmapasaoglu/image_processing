"""Histogram Eşitleme: düşük kontrastlı görüntüleri global histogram
eşitleme ve CLAHE (Contrast Limited Adaptive Histogram Equalization) ile
iyileştirir; histogramları grafik olarak karşılaştırır.

Kullanım:
    python histogram.py --girdi ../ornekler/dusuk_kontrast.png
    python histogram.py --girdi foto.jpg --clip 3.0 --izgara 8
"""
import argparse
from pathlib import Path

import cv2
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402


def renkli_esitle(img: np.ndarray, clahe=None) -> np.ndarray:
    """Renkli görüntüde yalnızca parlaklık (L) kanalını eşitler, renkleri korur."""
    lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)
    l, a, b = cv2.split(lab)
    l = clahe.apply(l) if clahe else cv2.equalizeHist(l)
    return cv2.cvtColor(cv2.merge([l, a, b]), cv2.COLOR_LAB2BGR)


def gri_mi(img: np.ndarray) -> bool:
    return img.ndim == 2 or (np.array_equal(img[..., 0], img[..., 1]) and np.array_equal(img[..., 1], img[..., 2]))


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--girdi", required=True)
    p.add_argument("--cikti", default="ciktilar")
    p.add_argument("--clip", type=float, default=2.0, help="CLAHE kontrast sınırı")
    p.add_argument("--izgara", type=int, default=8, help="CLAHE ızgara boyutu")
    a = p.parse_args()

    img = cv2.imread(a.girdi)
    if img is None:
        raise SystemExit(f"Görüntü okunamadı: {a.girdi}")

    clahe = cv2.createCLAHE(clipLimit=a.clip, tileGridSize=(a.izgara, a.izgara))
    if gri_mi(img):
        g = img[..., 0] if img.ndim == 3 else img
        sonuclar = {"Orijinal": g, "Histogram Esitleme": cv2.equalizeHist(g), "CLAHE": clahe.apply(g)}
    else:
        sonuclar = {"Orijinal": img, "Histogram Esitleme": renkli_esitle(img), "CLAHE": renkli_esitle(img, clahe)}

    cikti = Path(a.cikti)
    cikti.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(cikti / "esitlenmis.png"), sonuclar["Histogram Esitleme"])
    cv2.imwrite(str(cikti / "clahe.png"), sonuclar["CLAHE"])

    fig, eksen = plt.subplots(2, 3, figsize=(15, 8))
    for i, (ad, im) in enumerate(sonuclar.items()):
        gri = im if im.ndim == 2 else cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
        goster = im if im.ndim == 2 else cv2.cvtColor(im, cv2.COLOR_BGR2RGB)
        eksen[0, i].imshow(goster, cmap="gray" if im.ndim == 2 else None, vmin=0, vmax=255)
        eksen[0, i].set_title(f"{ad}\nkontrast (std) = {gri.std():.1f}")
        eksen[0, i].axis("off")
        hist = cv2.calcHist([gri], [0], None, [256], [0, 256]).ravel()
        eksen[1, i].fill_between(range(256), hist, color="#4a6fa5")
        eksen[1, i].set_xlim(0, 255)
        eksen[1, i].set_xlabel("Piksel değeri")
        eksen[1, i].set_ylabel("Piksel sayısı")
    fig.tight_layout()
    fig.savefig(cikti / "karsilastirma.png", dpi=110)

    for ad, im in sonuclar.items():
        gri = im if im.ndim == 2 else cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
        print(f"{ad:20s} std={gri.std():6.1f}  min={gri.min():3d}  max={gri.max():3d}")
    print(f"Sonuçlar -> {cikti.resolve()}")


if __name__ == "__main__":
    main()
