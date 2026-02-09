from statistics import mean

# Updated per handwritten notes: "Merge only 5-8 px"
CLUSTER_DIST = 8           #
MIN_OVERLAP_RATIO = 0.3    #
MIN_WALL_SPAN = 80         # Filter "short junk"

def overlap_ratio(a1, a2, b1, b2):
    a1, a2 = sorted([a1, a2])
    b1, b2 = sorted([b1, b2])
    overlap = max(0, min(a2, b2) - max(a1, b1))
    span = min(a2 - a1, b2 - b1)
    return overlap / span if span > 0 else 0

def cluster_vertical_walls(walls):
    walls = sorted(walls, key=lambda w: w["float"]["start"][0])
    clusters = []
    for wall in walls:
        x, y1, y2 = wall["float"]["start"][0], wall["float"]["start"][1], wall["float"]["end"][1]
        placed = False
        for cluster in clusters:
            cx, cy1, cy2 = cluster[0]["float"]["start"][0], cluster[0]["float"]["start"][1], cluster[0]["float"]["end"][1]
            if abs(x - cx) <= CLUSTER_DIST and overlap_ratio(y1, y2, cy1, cy2) >= MIN_OVERLAP_RATIO:
                cluster.append(wall)
                placed = True
                break
        if not placed: clusters.append([wall])

    centerlines = []
    for cluster in clusters:
        xs = [w["float"]["start"][0] for w in cluster]
        ys = [w["float"]["start"][1] for w in cluster] + [w["float"]["end"][1] for w in cluster]
        y_start, y_end = min(ys), max(ys)
        if abs(y_end - y_start) >= MIN_WALL_SPAN:
            centerlines.append({"type": "wall", "orientation": "vertical", "start": (mean(xs), y_start), "end": (mean(xs), y_end)})
    return centerlines

def cluster_horizontal_walls(walls):
    walls = sorted(walls, key=lambda w: w["float"]["start"][1])
    clusters = []
    for wall in walls:
        y, x1, x2 = wall["float"]["start"][1], wall["float"]["start"][0], wall["float"]["end"][0]
        placed = False
        for cluster in clusters:
            cy, cx1, cx2 = cluster[0]["float"]["start"][1], cluster[0]["float"]["start"][0], cluster[0]["float"]["end"][0]
            if abs(y - cy) <= CLUSTER_DIST and overlap_ratio(x1, x2, cx1, cx2) >= MIN_OVERLAP_RATIO:
                cluster.append(wall)
                placed = True
                break
        if not placed: clusters.append([wall])

    centerlines = []
    for cluster in clusters:
        ys = [w["float"]["start"][1] for w in cluster]
        xs = [w["float"]["start"][0] for w in cluster] + [w["float"]["end"][0] for w in cluster]
        x_start, x_end = min(xs), max(xs)
        if abs(x_end - x_start) >= MIN_WALL_SPAN:
            centerlines.append({"type": "wall", "orientation": "horizontal", "start": (x_start, mean(ys)), "end": (x_end, mean(ys))})
    return centerlines