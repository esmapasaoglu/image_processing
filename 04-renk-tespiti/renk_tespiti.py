"""Renk Tabanlı Nesne Tespiti: HSV renk uzayında maskeleme yaparak belirli
renkteki nesneleri bulur, sınırlayıcı kutu çizer ve alanlarını raporlar.

Kullanım:
    python renk_tespiti.py --girdi ../ornekler/sekiller.png                 # tüm renkler
    python renk_tespiti.py --girdi ../ornekler/sekiller.png --renk kirmizi
    python renk_tespiti.py --kamera --renk mavi                              # canlı webcam
"""
import argparse
from pathlib import Path

import cv2
import numpy as np

# OpenCV'de H: 0-179, S: 0-255, V: 0-255
RENKLER = {
    "kirmizi": [((0, 120, 70), (10, 255, 255)), ((170, 120, 70), (179, 255, 255))],
    "sari":    [((20, 100, 100), (35, 255, 255))],
    "yesil":   [((36, 80, 60), (85, 255, 255))],
    "mavi":    [((90, 80, 60), (130, 255, 255))],
}
CIZIM_RENGI = {"kirmizi": (0, 0, 255), "sari": (0, 255, 255), "yesil": (0, 200, 0), "mavi": (255, 0, 0)}


def maske_olustur(hsv: np.ndarray, renk: str) -> np.ndarray:
    maske = np.zeros(hsv.shape[:2], np.uint8)
    for alt, ust in RENKLER[renk]:
        maske |= cv2.inRange(hsv, np.array(alt), np.array(ust))
    cekirdek = np.ones((5, 5), np.uint8)
    maske = cv2.morphologyEx(maske, cv2.MORPH_OPEN, cekirdek)
    return cv2.morphologyEx(maske, cv2.MORPH_CLOSE, cekirdek)


def tespit_et(img: np.ndarray, renkler, min_alan: int = 500):
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    sonuc = img.copy()
    bulunanlar = []
    birlesik_maske = np.zeros(img.shape[:2], np.uint8)
    for renk in renkler:
        maske = maske_olustur(hsv, renk)
        birlesik_maske |= maske
        konturlar, _ = cv2.findContours(maske, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        for c in konturlar:
            alan = cv2.contourArea(c)
            if alan < min_alan:
                continue
            x, y, w, h = cv2.boundingRect(c)
            M = cv2.moments(c)
            cx, cy = int(M["m10"] / M["m00"]), int(M["m01"] / M["m00"])
            cv2.rectangle(sonuc, (x, y), (x + w, y + h), CIZIM_RENGI[renk], 2)
            cv2.circle(sonuc, (cx, cy), 4, (0, 0, 0), -1)
            cv2.putText(sonuc, renk, (x, max(y - 8, 15)), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 2)
            bulunanlar.append((renk, int(alan), (cx, cy)))
    return sonuc, birlesik_maske, bulunanlar


def kamera_modu(renkler) -> None:
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        raise SystemExit("Kamera açılamadı.")
    print("Çıkmak için 'q' tuşuna basın.")
    while True:
        ok, kare = cap.read()
        if not ok:
            break
        sonuc, maske, _ = tespit_et(cv2.flip(kare, 1), renkler)
        cv2.imshow("Renk Tespiti", sonuc)
        cv2.imshow("Maske", maske)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
    cap.release()
    cv2.destroyAllWindows()


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--girdi", help="Girdi görüntüsü")
    p.add_argument("--kamera", action="store_true", help="Webcam ile canlı tespit")
    p.add_argument("--renk", choices=["hepsi", *RENKLER], default="hepsi")
    p.add_argument("--cikti", default="ciktilar")
    p.add_argument("--goster", action="store_true")
    a = p.parse_args()

    renkler = list(RENKLER) if a.renk == "hepsi" else [a.renk]
    if a.kamera:
        return kamera_modu(renkler)
    if not a.girdi:
        p.error("--girdi ya da --kamera verilmeli")

    img = cv2.imread(a.girdi)
    if img is None:
        raise SystemExit(f"Görüntü okunamadı: {a.girdi}")

    sonuc, maske, bulunanlar = tespit_et(img, renkler)
    cikti = Path(a.cikti)
    cikti.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(cikti / "tespit.png"), sonuc)
    cv2.imwrite(str(cikti / "maske.png"), maske)

    print(f"{len(bulunanlar)} nesne bulundu:")
    for renk, alan, merkez in bulunanlar:
        print(f"  - {renk:8s} alan={alan:6d} px  merkez={merkez}")
    print(f"Sonuçlar -> {cikti.resolve()}")

    if a.goster:
        cv2.imshow("Renk Tespiti", sonuc)
        cv2.imshow("Maske", maske)
        cv2.waitKey(0)
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
