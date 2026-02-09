import os
import cv2
from preprocessing import preprocess_image
from vectorization import extract_vectors
from wall_filtering import classify_and_filter_vectors, filter_lonely_lines
from wall_clustering import cluster_vertical_walls, cluster_horizontal_walls
from centerline_visualization import draw_centerlines

def main():
    # Fix: Create directories before processing
    os.makedirs("data/processed_images", exist_ok=True)
    os.makedirs("data/raw_images", exist_ok=True)

    path = input("Enter image path: ").strip().replace('"', '')
    if not os.path.exists(path):
        print(f"File not found: {path}")
        return
    
    name = os.path.splitext(os.path.basename(path))[0]
    edge_out = f"data/processed_images/{name}_edges.png"
    final_out = f"data/raw_images/{name}_centerlines.png"

    # Step 1: Preprocessing & Extraction
    preprocess_image(path, edge_out)
    vectors = extract_vectors(edge_out)

    # Step 2: Directional Separation & Noise Removal (Lonely Line Filter)
    v_raw, h_raw = classify_and_filter_vectors(vectors)
    v_walls = filter_lonely_lines(v_raw, gap_threshold=8)
    h_walls = filter_lonely_lines(h_raw, gap_threshold=8)

    # Step 3: Clustering with 8px Threshold
    v_centers = cluster_vertical_walls(v_walls)
    h_centers = cluster_horizontal_walls(h_walls)

    # Step 4: High-Contrast Visualization
    img_shape = cv2.imread(edge_out, 0).shape
    draw_centerlines(v_centers, h_centers, img_shape, final_out)
    
    print(f"🎉 Success! Final output image saved at: {final_out}")

if __name__ == "__main__":
    main()