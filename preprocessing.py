import cv2
import os
import numpy as np

def preprocess_image(input_path, output_path):
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"Image not found at: {input_path}")

    img = cv2.imread(input_path)
    if img is None:
        raise ValueError("Failed to read image. Unsupported format.")

    # Convert to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Noise removal
    blur = cv2.GaussianBlur(gray, (5, 5), 0)

    kernel = np.ones((3,3), np.uint8)
    blur = cv2.dilate(blur, kernel, iterations=1)

    # Edge detection
    edges = cv2.Canny(blur, 50, 150)

    # Ensure output directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    cv2.imwrite(output_path, edges)
    return edges
