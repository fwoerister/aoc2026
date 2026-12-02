pattern = "roygbv"

program = open("data/day2.txt").readline().strip()

def get_distance(start, end):
    if start == end:
        return len(pattern)
    elif pattern.index(end) < pattern.index(start):        
        return len(pattern) - pattern.index(start) + pattern.index(end)
    else:
        return abs(pattern.index(end) - pattern.index(start))
        

def get_total_length(program):
    pos = 1
    total_distance = get_distance('r', program[0])

    while pos < len(program):
        start = program[pos-1]
        end = program[pos]

        total_distance += get_distance(start, end)

        pos += 1

    return total_distance

print(get_total_length(program))