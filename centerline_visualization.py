import cv2
import numpy as np

def draw_centerlines(vertical_centerlines, horizontal_centerlines, image_shape, output_path):
    # Create a pure black canvas
    canvas = np.zeros(image_shape, dtype=np.uint8)

    # Draw all centerlines in white
    all_centers = vertical_centerlines + horizontal_centerlines
    for wall in all_centers:
        pt1 = (int(wall["start"][0]), int(wall["start"][1]))
        pt2 = (int(wall["end"][0]), int(wall["end"][1]))
        
        # Use thickness 2 for clear, crisp lines like your sample output
        cv2.line(canvas, pt1, pt2, 255, 2)

    cv2.imwrite(output_path, canvas)