import cv2
import numpy as np

walls = cv2.imread(wall_image_path, 0)

if walls is None:
    print("❌ STRUCTURAL_WALLS_REFINED.png not found")
    return


def detect_rooms(wall_image_path, save_path):
    walls = cv2.imread(wall_image_path, 0)

    # --- Step 1: Close gaps (doors)
    walls_closed = cv2.morphologyEx(walls, cv2.MORPH_CLOSE,
                                    np.ones((15,15), np.uint8))

    # --- Step 2: Invert to get spaces
    spaces = cv2.bitwise_not(walls_closed)

    # --- Step 3: Remove outside area (flood fill)
    h, w = spaces.shape
    mask = np.zeros((h+2, w+2), np.uint8)
    cv2.floodFill(spaces, mask, (0,0), 0)

    # --- Step 4: Detect rooms
    num_labels, labels, stats, _ = cv2.connectedComponentsWithStats(spaces, connectivity=8)

    room_mask = np.zeros_like(walls)

    for i in range(1, num_labels):
        area = stats[i, cv2.CC_STAT_AREA]
        if area > 2000:  # ignore tiny regions
            room_mask[labels == i] = 255

    cv2.imwrite(save_path, room_mask)
    print("Rooms detected:", save_path)
