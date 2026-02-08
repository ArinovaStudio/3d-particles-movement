import cv2
import numpy as np

def detect_structural_walls(input_path, save_path):
    img = cv2.imread(input_path)
    if img is None:
        print("Image not found")
        return

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # 1️⃣ Threshold
    _, th = cv2.threshold(gray, 200, 255, cv2.THRESH_BINARY_INV)

    # 2️⃣ Remove curved doors (elliptical open)
    kernel_curve = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7,7))
    th = cv2.morphologyEx(th, cv2.MORPH_OPEN, kernel_curve)

    # 3️⃣ Close SMALL straight gaps (windows only)
    kernel_small_h = np.ones((1,5), np.uint8)
    kernel_small_v = np.ones((5,1), np.uint8)

    th = cv2.morphologyEx(th, cv2.MORPH_CLOSE, kernel_small_h)
    th = cv2.morphologyEx(th, cv2.MORPH_CLOSE, kernel_small_v)

    # 4️⃣ Remove noise
    num_labels, labels, stats, _ = cv2.connectedComponentsWithStats(th, connectivity=8)
    clean = np.zeros_like(th)

    for i in range(1, num_labels):
        if stats[i, cv2.CC_STAT_AREA] > 200:
            clean[labels == i] = 255

    cv2.imwrite(save_path, clean)
    print("Structural walls saved:", save_path)
