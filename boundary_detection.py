import numpy as np

def detect_outer_boundary(vertical_centerlines, horizontal_centerlines):
    """
    Finds the 'largest' group of connected centerlines to mark as the shell.
    """
    all_walls = vertical_centerlines + horizontal_centerlines
    if not all_walls:
        return [], []

    # Calculate bounding box area for each wall to find the 'spread'
    # In a simple sketch, the boundary is the group that contains 
    # the min/max X and Y coordinates.
    v_xs = [w["start"][0] for w in vertical_centerlines]
    h_ys = [w["start"][1] for w in horizontal_centerlines]

    if not v_xs or not h_ys:
        return all_walls, []

    x_min, x_max = min(v_xs), max(v_xs)
    y_min, y_max = min(h_ys), max(h_ys)

    outer_boundary = []
    internal_walls = []

    # Rule: Mark walls that touch the extreme edges of the plan as 'outer'
    # Use a small tolerance (e.g., 20px) to catch the boundary lines
    tolerance = 20 
    for wall in all_walls:
        x1, y1 = wall["start"]
        x2, y2 = wall["end"]
        
        is_outer = (
            abs(x1 - x_min) < tolerance or abs(x1 - x_max) < tolerance or
            abs(y1 - y_min) < tolerance or abs(y1 - y_max) < tolerance or
            abs(x2 - x_min) < tolerance or abs(x2 - x_max) < tolerance or
            abs(y2 - y_min) < tolerance or abs(y2 - y_max) < tolerance
        )
        
        if is_outer:
            outer_boundary.append(wall)
        else:
            internal_walls.append(wall)

    return outer_boundary, internal_walls