from itertools import permutations
points = {(x, y) for y, line in enumerate([l.strip() for l in open('input.txt')]) for x, c in enumerate(line) if c == '#'}

def countSquares(rotation):
    found = 0
    for (px, py), (qx, qy) in permutations(points, 2):
        dx, dy = qx - px, qy - py
        if not rotation and dy != 0: continue
        found += (px - dy, py + dx) in points and (qx - dy, qy + dx) in points
    return found // (4 if rotation else 2)


print(countSquares(False))
print(countSquares(True))