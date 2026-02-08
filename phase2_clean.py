import cv2
import numpy as np

def clean_structure(input_path, save_path):
    img = cv2.imread(input_path, 0)

    # --- STEP 1: Remove only tiny noise (not walls)
    num_labels, labels, stats, _ = cv2.connectedComponentsWithStats(img, connectivity=8)

    cleaned = np.zeros_like(img)

    for i in range(1, num_labels):
        area = stats[i, cv2.CC_STAT_AREA]
        if area > 250:   # smaller threshold → keep wall parts
            cleaned[labels == i] = 255

    # --- STEP 2: Close door gaps + reconnect walls
    cleaned = cv2.morphologyEx(cleaned, cv2.MORPH_CLOSE, np.ones((7,7), np.uint8))

    # --- STEP 3: Smooth wall edges
    cleaned = cv2.morphologyEx(cleaned, cv2.MORPH_OPEN, np.ones((3,3), np.uint8))

    cv2.imwrite(save_path, cleaned)
