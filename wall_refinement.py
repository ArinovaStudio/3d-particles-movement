import cv2
import numpy as np

def refine_walls(input_path, save_path):
    walls = cv2.imread(input_path, 0)

    # 1️⃣ Light thickness repair only
    walls = cv2.dilate(walls, np.ones((3,3), np.uint8), iterations=1)

    # 2️⃣ Close ONLY horizontal gaps
    kernel_h = np.ones((1,7), np.uint8)
    walls = cv2.morphologyEx(walls, cv2.MORPH_CLOSE, kernel_h)

    # 3️⃣ Close ONLY vertical gaps
    kernel_v = np.ones((7,1), np.uint8)
    walls = cv2.morphologyEx(walls, cv2.MORPH_CLOSE, kernel_v)

    # 4️⃣ Remove small noise
    num_labels, labels, stats, _ = cv2.connectedComponentsWithStats(walls, connectivity=8)
    clean = np.zeros_like(walls)

    for i in range(1, num_labels):
        if stats[i, cv2.CC_STAT_AREA] > 400:
            clean[labels == i] = 255

    cv2.imwrite(save_path, clean)
    print("Refined walls saved:", save_path)
