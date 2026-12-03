from day3_1 import load_trees, compute_remaining_corners

trees = load_trees("data/day3.txt")

square_count = 0

for t in trees:
    candidates = list(filter(lambda item: item[0] > t[0] and item[1] >= t[1], trees))

    for c in candidates:
        t1, t2 = compute_remaining_corners(t, c)
        if t1 in trees and t2 in trees:
            square_count += 1

print(square_count)