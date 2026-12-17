"""Belge Tarayıcı: fotoğraftaki kağıdı bulur, perspektifini düzeltir ve
taranmış gibi siyah-beyaz hale getirir.

Adımlar:
    1. Gri tonlama + bulanıklaştırma + Canny kenar tespiti
    2. En büyük dörtgen konturu bulma
    3. Köşeleri sıralayıp perspektif dönüşümü (kuş bakışı görünüm)
    4. Uyarlamalı eşikleme ile "tarama" efekti

Kullanım:
    python belge_tarayici.py --girdi ../ornekler/belge.png
"""
import argparse
from pathlib import Path

import cv2
import numpy as np


def koseleri_sirala(pts: np.ndarray) -> np.ndarray:
    """Köşeleri sol-üst, sağ-üst, sağ-alt, sol-alt sırasına koyar."""
    pts = pts.reshape(4, 2).astype(np.float32)
    toplam = pts.sum(axis=1)
    fark = np.diff(pts, axis=1).ravel()
    return np.array([
        pts[np.argmin(toplam)],  # sol-üst
        pts[np.argmin(fark)],    # sağ-üst
        pts[np.argmax(toplam)],  # sağ-alt
        pts[np.argmax(fark)],    # sol-alt
    ], np.float32)


def belgeyi_bul(img: np.ndarray):
    gri = cv2.GaussianBlur(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY), (5, 5), 0)
    kenar = cv2.Canny(gri, 50, 150)
    kenar = cv2.dilate(kenar, np.ones((3, 3), np.uint8), iterations=1)
    konturlar, _ = cv2.findContours(kenar, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    for c in sorted(konturlar, key=cv2.contourArea, reverse=True)[:5]:
        yaklasik = cv2.approxPolyDP(c, 0.02 * cv2.arcLength(c, True), True)
        if len(yaklasik) == 4:
            return yaklasik, kenar
    return None, kenar


def perspektif_duzelt(img: np.ndarray, koseler: np.ndarray) -> np.ndarray:
    (tl, tr, br, bl) = koseler
    genislik = int(max(np.linalg.norm(br - bl), np.linalg.norm(tr - tl)))
    yukseklik = int(max(np.linalg.norm(tr - br), np.linalg.norm(tl - bl)))
    hedef = np.array([[0, 0], [genislik - 1, 0], [genislik - 1, yukseklik - 1], [0, yukseklik - 1]], np.float32)
    M = cv2.getPerspectiveTransform(koseler, hedef)
    return cv2.warpPerspective(img, M, (genislik, yukseklik))


def tara(img: np.ndarray) -> np.ndarray:
    gri = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    return cv2.adaptiveThreshold(gri, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 21, 10)


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--girdi", required=True)
    p.add_argument("--cikti", default="ciktilar")
    p.add_argument("--goster", action="store_true")
    a = p.parse_args()

    img = cv2.imread(a.girdi)
    if img is None:
        raise SystemExit(f"Görüntü okunamadı: {a.girdi}")

    kontur, kenar = belgeyi_bul(img)
    if kontur is None:
        raise SystemExit("Görüntüde dört köşeli bir belge bulunamadı.")

    koseler = koseleri_sirala(kontur)
    isaretli = img.copy()
    cv2.drawContours(isaretli, [kontur], -1, (0, 255, 0), 3)
    for x, y in koseler.astype(int):
        cv2.circle(isaretli, (x, y), 8, (0, 0, 255), -1)

    duz = perspektif_duzelt(img, koseler)
    taranmis = tara(duz)

    cikti = Path(a.cikti)
    cikti.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(cikti / "1_kenarlar.png"), kenar)
    cv2.imwrite(str(cikti / "2_tespit.png"), isaretli)
    cv2.imwrite(str(cikti / "3_duzeltilmis.png"), duz)
    cv2.imwrite(str(cikti / "4_taranmis.png"), taranmis)
    print(f"Belge bulundu ve tarandı -> {cikti.resolve()}")

    if a.goster:
        cv2.imshow("Tespit", isaretli)
        cv2.imshow("Taranmis", taranmis)
        cv2.waitKey(0)
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
