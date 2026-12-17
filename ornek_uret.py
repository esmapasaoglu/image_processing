"""Projelerde kullanılacak örnek görüntüleri sentetik olarak üretir.

Kullanım:
    python ornek_uret.py
Çıktılar `ornekler/` klasörüne kaydedilir.
"""
from pathlib import Path

import cv2
import numpy as np

KLASOR = Path(__file__).parent / "ornekler"


def sekiller() -> np.ndarray:
    """Renkli geometrik şekiller içeren bir sahne."""
    img = np.full((480, 640, 3), 235, np.uint8)
    cv2.rectangle(img, (40, 60), (220, 220), (40, 40, 200), -1)        # kırmızı kare
    cv2.circle(img, (360, 140), 85, (40, 180, 40), -1)                # yeşil daire
    cv2.ellipse(img, (530, 330), (80, 50), 30, 0, 360, (200, 90, 30), -1)  # mavi elips
    pts = np.array([[120, 430], [230, 270], [330, 430]], np.int32)
    cv2.fillPoly(img, [pts], (20, 200, 230))                          # sarı üçgen
    cv2.putText(img, "OpenCV", (380, 440), cv2.FONT_HERSHEY_SIMPLEX, 1.4, (60, 60, 60), 3)
    return img


def belge() -> np.ndarray:
    """Koyu bir masa üzerinde eğik duran bir kağıt."""
    img = np.full((600, 800, 3), (45, 60, 80), np.uint8)
    noise = np.random.default_rng(0).integers(0, 20, img.shape, dtype=np.uint8)
    img = cv2.add(img, noise)

    sayfa = np.full((500, 380, 3), 250, np.uint8)
    cv2.putText(sayfa, "BELGE", (110, 70), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (20, 20, 20), 3)
    for i in range(10):
        y = 130 + i * 34
        cv2.line(sayfa, (35, y), (345 - (i % 3) * 40, y), (90, 90, 90), 3)

    kaynak = np.float32([[0, 0], [380, 0], [380, 500], [0, 500]])
    hedef = np.float32([[230, 60], [600, 120], [560, 560], [170, 500]])
    M = cv2.getPerspectiveTransform(kaynak, hedef)
    warped = cv2.warpPerspective(sayfa, M, (800, 600))
    maske = cv2.warpPerspective(np.full((500, 380), 255, np.uint8), M, (800, 600))
    img[maske > 0] = warped[maske > 0]
    return img


def dusuk_kontrast() -> np.ndarray:
    """Dar bir parlaklık aralığına sıkışmış, karanlık bir görüntü."""
    gri = cv2.cvtColor(sekiller(), cv2.COLOR_BGR2GRAY)
    return (gri.astype(np.float32) * 0.25 + 30).astype(np.uint8)


def main() -> None:
    KLASOR.mkdir(exist_ok=True)
    cv2.imwrite(str(KLASOR / "sekiller.png"), sekiller())
    cv2.imwrite(str(KLASOR / "belge.png"), belge())
    cv2.imwrite(str(KLASOR / "dusuk_kontrast.png"), dusuk_kontrast())
    print(f"Örnek görüntüler oluşturuldu: {KLASOR}")


if __name__ == "__main__":
    main()
