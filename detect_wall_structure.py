import cv2
import numpy as np

def detect_structural_walls(input_path, save_path):
    img = cv2.imread(input_path)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # 1️⃣ Threshold
    _, th = cv2.threshold(gray, 200, 255, cv2.THRESH_BINARY_INV)

    # 2️⃣ Remove curves (doors) using erosion with circular kernel
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5,5))
    no_curves = cv2.morphologyEx(th, cv2.MORPH_OPEN, kernel)

    # 3️⃣ Light close to reconnect straight walls only
    no_curves = cv2.morphologyEx(no_curves, cv2.MORPH_CLOSE, np.ones((5,5), np.uint8))

    # 4️⃣ Remove small blobs but keep thin walls
    num_labels, labels, stats, _ = cv2.connectedComponentsWithStats(no_curves, connectivity=8)
    clean = np.zeros_like(no_curves)

    for i in range(1, num_labels):
        if stats[i, cv2.CC_STAT_AREA] > 200:   # LOWER threshold
            clean[labels == i] = 255

    cv2.imwrite(save_path, clean)
    print("Structural walls saved:", save_path)

    # --- Close medium straight gaps (windows) ---
kernel_h = np.ones((1,11), np.uint8)
kernel_v = np.ones((11,1), np.uint8)

close_h = cv2.morphologyEx(th, cv2.MORPH_CLOSE, kernel_h)
close_v = cv2.morphologyEx(th, cv2.MORPH_CLOSE, kernel_v)

# Only accept newly added pixels if gap is small
added_h = close_h - th
added_v = close_v - th

# Keep only thin additions (windows)
mask_h = cv2.morphologyEx(added_h, cv2.MORPH_OPEN, np.ones((3,3), np.uint8))
mask_v = cv2.morphologyEx(added_v, cv2.MORPH_OPEN, np.ones((3,3), np.uint8))

th = th + mask_h + mask_v

# --- Normalize wall thickness (fills window slots) ---
th = cv2.dilate(th, np.ones((5,5), np.uint8), iterations=1)
th = cv2.erode(th, np.ones((3,3), np.uint8), iterations=1)

# --- Fill thin notches inside walls (windows) ---
kernel = np.ones((7,7), np.uint8)
mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)

