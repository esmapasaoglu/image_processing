"""Yüz ve Göz Tespiti: OpenCV ile gelen Haar Cascade sınıflandırıcılarını
kullanarak fotoğrafta veya webcam görüntüsünde yüz ve göz bulur.
İsteğe bağlı olarak yüzleri bulanıklaştırarak anonimleştirir.

Kullanım:
    python yuz_tespiti.py --girdi grup_fotografi.jpg
    python yuz_tespiti.py --girdi grup_fotografi.jpg --anonim
    python yuz_tespiti.py --kamera
"""
import argparse
from pathlib import Path

import cv2
import numpy as np

if not hasattr(cv2, "CascadeClassifier"):
    raise SystemExit("Bu OpenCV sürümünde Haar Cascade yok (OpenCV 5+). "
                     "Lütfen kurun: pip install \"opencv-python>=4.8,<5\"")

YUZ = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
GOZ = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_eye.xml")


def yuzleri_bul(img: np.ndarray, anonim: bool = False):
    gri = cv2.equalizeHist(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY))
    yuzler = YUZ.detectMultiScale(gri, scaleFactor=1.1, minNeighbors=5, minSize=(40, 40))
    sonuc = img.copy()
    for (x, y, w, h) in yuzler:
        if anonim:
            bolge = sonuc[y:y + h, x:x + w]
            k = max(w // 3, 1) | 1  # tek sayı çekirdek
            sonuc[y:y + h, x:x + w] = cv2.GaussianBlur(bolge, (k, k), 0)
            continue
        cv2.rectangle(sonuc, (x, y), (x + w, y + h), (255, 120, 0), 2)
        ust_yari = gri[y:y + h // 2, x:x + w]
        for (ex, ey, ew, eh) in GOZ.detectMultiScale(ust_yari, 1.1, 8, minSize=(15, 15)):
            cv2.rectangle(sonuc, (x + ex, y + ey), (x + ex + ew, y + ey + eh), (0, 220, 0), 2)
    cv2.putText(sonuc, f"Yuz sayisi: {len(yuzler)}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 255), 2)
    return sonuc, len(yuzler)


def kamera_modu(anonim: bool) -> None:
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        raise SystemExit("Kamera açılamadı.")
    print("Çıkmak için 'q' tuşuna basın.")
    while True:
        ok, kare = cap.read()
        if not ok:
            break
        sonuc, _ = yuzleri_bul(cv2.flip(kare, 1), anonim)
        cv2.imshow("Yuz Tespiti", sonuc)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
    cap.release()
    cv2.destroyAllWindows()


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--girdi", help="Girdi görüntüsü")
    p.add_argument("--kamera", action="store_true", help="Webcam ile canlı tespit")
    p.add_argument("--anonim", action="store_true", help="Yüzleri bulanıklaştır")
    p.add_argument("--cikti", default="ciktilar")
    p.add_argument("--goster", action="store_true")
    a = p.parse_args()

    if a.kamera:
        return kamera_modu(a.anonim)
    if not a.girdi:
        p.error("--girdi ya da --kamera verilmeli")

    img = cv2.imread(a.girdi)
    if img is None:
        raise SystemExit(f"Görüntü okunamadı: {a.girdi}")

    sonuc, sayi = yuzleri_bul(img, a.anonim)
    cikti = Path(a.cikti)
    cikti.mkdir(parents=True, exist_ok=True)
    ad = "anonim.png" if a.anonim else "tespit.png"
    cv2.imwrite(str(cikti / ad), sonuc)
    print(f"{sayi} yüz bulundu -> {(cikti / ad).resolve()}")

    if a.goster:
        cv2.imshow("Yuz Tespiti", sonuc)
        cv2.waitKey(0)
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
