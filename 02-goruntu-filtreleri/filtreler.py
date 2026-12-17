"""Görüntü Filtreleri: gri tonlama, bulanıklaştırma, keskinleştirme, sepya,
negatif, kabartma, karakalem ve çizgi film efektleri.

Kullanım:
    python filtreler.py --girdi ../ornekler/sekiller.png
    python filtreler.py --girdi foto.jpg --filtre karikatur --goster
"""
import argparse
from pathlib import Path

import cv2
import numpy as np


def gri(img):
    return cv2.cvtColor(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR)


def bulanik(img):
    return cv2.GaussianBlur(img, (15, 15), 0)


def keskin(img):
    cekirdek = np.array([[0, -1, 0], [-1, 5, -1], [0, -1, 0]], np.float32)
    return cv2.filter2D(img, -1, cekirdek)


def sepya(img):
    matris = np.array([[0.272, 0.534, 0.131],
                       [0.349, 0.686, 0.168],
                       [0.393, 0.769, 0.189]])  # BGR sırası
    return np.clip(cv2.transform(img.astype(np.float32), matris), 0, 255).astype(np.uint8)


def negatif(img):
    return cv2.bitwise_not(img)


def kabartma(img):
    cekirdek = np.array([[-2, -1, 0], [-1, 0, 1], [0, 1, 2]], np.float32)
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    return cv2.cvtColor(cv2.filter2D(g, -1, cekirdek, delta=128), cv2.COLOR_GRAY2BGR)


def karakalem(img):
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    ters_bulanik = cv2.GaussianBlur(255 - g, (21, 21), 0)
    cizim = cv2.divide(g, 255 - ters_bulanik, scale=256)
    return cv2.cvtColor(cizim, cv2.COLOR_GRAY2BGR)


def karikatur(img):
    g = cv2.medianBlur(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY), 5)
    kenar = cv2.adaptiveThreshold(g, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 9, 9)
    renk = cv2.bilateralFilter(img, 9, 250, 250)
    return cv2.bitwise_and(renk, renk, mask=kenar)


FILTRELER = {
    "gri": gri,
    "bulanik": bulanik,
    "keskin": keskin,
    "sepya": sepya,
    "negatif": negatif,
    "kabartma": kabartma,
    "karakalem": karakalem,
    "karikatur": karikatur,
}


def izgara(goruntuler: dict, sutun: int = 3) -> np.ndarray:
    kutular = []
    for ad, im in goruntuler.items():
        im = im.copy()
        cv2.rectangle(im, (0, 0), (im.shape[1], 30), (0, 0, 0), -1)
        cv2.putText(im, ad, (8, 22), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        kutular.append(im)
    while len(kutular) % sutun:
        kutular.append(np.zeros_like(kutular[0]))
    satirlar = [np.hstack(kutular[i:i + sutun]) for i in range(0, len(kutular), sutun)]
    return np.vstack(satirlar)


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--girdi", required=True)
    p.add_argument("--cikti", default="ciktilar")
    p.add_argument("--filtre", choices=["hepsi", *FILTRELER], default="hepsi")
    p.add_argument("--goster", action="store_true")
    a = p.parse_args()

    img = cv2.imread(a.girdi)
    if img is None:
        raise SystemExit(f"Görüntü okunamadı: {a.girdi}")

    secilen = FILTRELER if a.filtre == "hepsi" else {a.filtre: FILTRELER[a.filtre]}
    cikti = Path(a.cikti)
    cikti.mkdir(parents=True, exist_ok=True)

    sonuclar = {"orijinal": img}
    for ad, fn in secilen.items():
        sonuclar[ad] = fn(img)
        cv2.imwrite(str(cikti / f"{ad}.png"), sonuclar[ad])

    gorsel = izgara(sonuclar) if len(sonuclar) > 2 else np.hstack(list(sonuclar.values()))
    cv2.imwrite(str(cikti / "karsilastirma.png"), gorsel)
    print(f"{len(secilen)} filtre uygulandı -> {cikti.resolve()}")

    if a.goster:
        cv2.imshow("Filtreler", gorsel)
        cv2.waitKey(0)
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
