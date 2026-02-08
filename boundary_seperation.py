import cv2
import numpy as np

def separate_boundaries(input_path, outer_path, inner_path):
    img = cv2.imread(input_path, 0)

    num_labels, labels, stats, _ = cv2.connectedComponentsWithStats(img, connectivity=8)

    # Find largest component (ignore background 0)
    largest = 1 + np.argmax(stats[1:, cv2.CC_STAT_AREA])

    outer = np.zeros_like(img)
    inner = np.zeros_like(img)

    for i in range(1, num_labels):
        if i == largest:
            outer[labels == i] = 255
        else:
            inner[labels == i] = 255

    cv2.imwrite(outer_path, outer)
    cv2.imwrite(inner_path, inner)

    print("Outer boundary saved:", outer_path)
    print("Inner walls saved:", inner_path)
