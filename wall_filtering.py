import math
import numpy as np

EPS = 12
MIN_WALL_LENGTH = 80  #

def classify_and_filter_vectors(vectors):
    v_walls, h_walls = [], []
    for vec in vectors:
        (x1, y1), (x2, y2) = vec["float"]["start"], vec["float"]["end"]
        length = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
        if length < MIN_WALL_LENGTH: continue #

        wall = {"length": length, "float": vec["float"], "int": vec["int"]}
        if abs(x1 - x2) < EPS: v_walls.append(wall)
        elif abs(y1 - y2) < EPS: h_walls.append(wall)
    return v_walls, h_walls

def filter_lonely_lines(walls, gap_threshold=8):
    """Rule: Lonely lines are never walls."""
    connected = []
    for i, w1 in enumerate(walls):
        has_neighbor = False
        p1a, p2a = np.array(w1["float"]["start"]), np.array(w1["float"]["end"])
        for j, w2 in enumerate(walls):
            if i == j: continue
            p1b, p2b = np.array(w2["float"]["start"]), np.array(w2["float"]["end"])
            dists = [np.linalg.norm(p1a-p1b), np.linalg.norm(p1a-p2b), np.linalg.norm(p2a-p1b), np.linalg.norm(p2a-p2b)]
            if min(dists) <= gap_threshold:
                has_neighbor = True
                break
        if has_neighbor: connected.append(w1)
    return connected
def filter_by_thickness(vectors, thickness_range=(5, 15)):
    """
    Only keep lines that have a parallel 'partner' within the wall thickness range.
    This effectively deletes single-line dimensions and grid lines.
    """
    wall_candidates = []
    for i, v1 in enumerate(vectors):
        has_partner = False
        for j, v2 in enumerate(vectors):
            if i == j: continue
            # Check if lines are parallel and within thickness distance
            dist = calculate_parallel_distance(v1, v2) 
            if thickness_range[0] <= dist <= thickness_range[1]:
                has_partner = True
                break
        if has_partner:
            wall_candidates.append(v1)
    return wall_candidates