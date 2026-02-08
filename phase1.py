import cv2
import numpy as np


def detect_thick_walls(input_path, save_path):
    img = cv2.imread(input_path)
    if img is None:
        print("Image not found")
        return

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # 1️⃣ Threshold (dark walls)
    _, th = cv2.threshold(gray, 170, 255, cv2.THRESH_BINARY_INV)

    # 2️⃣ Remove thin clutter (text etc.)
    th = cv2.morphologyEx(th, cv2.MORPH_OPEN, np.ones((3,3), np.uint8))

    # 3️⃣ Distance transform → wall thickness
    dist = cv2.distanceTransform(th, cv2.DIST_L2, 5)

    mask = np.zeros_like(dist)
    mask[dist > 1.2] = 255
    mask = mask.astype(np.uint8)

    # 4️⃣ Remove curved door arcs
    kernel_curve = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7,7))
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel_curve)

    # =================================================
    # 🔥 WINDOW FIX — ONLY CHANGE YOU WANTED
    # =================================================

    inv = cv2.bitwise_not(mask)
    dist_cavity = cv2.distanceTransform(inv, cv2.DIST_L2, 5)

    window_fill = np.zeros_like(mask)
    window_fill[(dist_cavity > 1) & (dist_cavity < 4)] = 255

    mask = cv2.bitwise_or(mask, window_fill)

    # =================================================

    # 5️⃣ Remove tiny noise
    num_labels, labels, stats, _ = cv2.connectedComponentsWithStats(mask, connectivity=8)
    clean = np.zeros_like(mask)

    for i in range(1, num_labels):
        if stats[i, cv2.CC_STAT_AREA] > 200:
            clean[labels == i] = 255

    cv2.imwrite(save_path, clean)
    print("✅ Structural walls saved:", save_path)
