import cv2
import numpy as np

def extract_vectors(edge_image_path):
    img = cv2.imread(edge_image_path, cv2.IMREAD_GRAYSCALE)

    if img is None:
        raise ValueError("Edge image not found!")

    lines = cv2.HoughLinesP(
    img,
    rho=1,
    theta=np.pi / 180,
    threshold=140,        # stronger vote requirement
    minLineLength=120,    # ignore small segments
    maxLineGap=25         # allow long wall continuity
)


    vectors = []

    if lines is not None:
        for line in lines:
            x1, y1, x2, y2 = line[0]

            vectors.append({
                "int": {
                    "start": (int(x1), int(y1)),
                    "end": (int(x2), int(y2))
                },
                "float": {
                    "start": (float(x1), float(y1)),
                    "end": (float(x2), float(y2))
                }
            })

    return vectors
