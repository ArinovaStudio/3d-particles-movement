from phase1 import detect_thick_walls
from phase2_clean import clean_structure
from boundary_seperation import separate_boundaries


img = input("Enter image path: ")

detect_thick_walls(img, "phase1.png")
clean_structure("phase1.png", "phase2_clean.png")

print("Phase 2 complete.")

from structural_walls import detect_structural_walls

img = input("Enter complex plan image: ")

detect_structural_walls(img, "STRUCTURAL_WALLS.png")

print("Structural wall detection complete")

separate_boundaries(
    "STRUCTURAL_WALLS.png",
    "OUTER_BOUNDARY.png",
    "INNER_WALLS.png"
)

from room_detection import detect_rooms
detect_rooms("STRUCTURAL_WALLS_REFINED.png", "ROOMS.png")

from wall_refinement import refine_walls
refine_walls("STRUCTURAL_WALLS.png", "STRUCTURAL_WALLS_REFINED.png")

from structural_walls import detect_structural_walls

img_path = input("Enter image path: ")

detect_structural_walls(img_path, "STRUCTURAL_WALLS.png")
print("Phase 2 complete.")
