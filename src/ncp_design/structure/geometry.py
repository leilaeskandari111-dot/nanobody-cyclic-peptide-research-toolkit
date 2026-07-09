import math
def atom_distance(a,b): return math.sqrt((a.x-b.x)**2+(a.y-b.y)**2+(a.z-b.z)**2)
def minimum_distance(group_a, group_b):
    best=None
    for a in group_a:
        for b in group_b:
            d=atom_distance(a,b)
            if best is None or d<best[0]: best=(d,a,b)
    return best
