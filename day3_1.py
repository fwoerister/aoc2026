def load_trees(path):
    trees = []
    
    with open(path) as f:
        current_line = 0
        line = f.readline()

        while line != "":
            for col in range(len(line)):
                if line[col] == '#':
                    trees.append((col, current_line))

            current_line += 1
            line = f.readline()
    
    return trees


def get_trees_per_line(trees):
    trees_per_line = {}

    for t in trees:
        if t[1] in trees_per_line:
            trees_per_line[t[1]].append(t)
        else:
            trees_per_line[t[1]] = [t]

    return trees_per_line

def compute_remaining_corners(t1, t2):
    delta_x = t1[0] - t2[0]
    delta_y = t1[1] - t2[1]
    
    t3 = (t1[0]-delta_y, t1[1]+delta_x) 
    t4 = (t2[0]-delta_y, t2[1]+delta_x)

    return t3, t4



if __name__ == "__main__":
    trees = load_trees("data/day3.txt")
    tree_lines = get_trees_per_line(trees)

    square_count = 0

    for l in tree_lines:
        line = tree_lines[l]
        for t1 in range(len(line)):
            for t2 in range(t1+1, len(line)):
                tree1 = line[t1]
                tree2 = line[t2]

                tree3, tree4 = compute_remaining_corners(tree1, tree2)
                if tree3 in trees and tree4 in trees:
                    square_count += 1

    print(square_count)






