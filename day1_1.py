def compute_statistic(puzzle_input: list[str]):
    statistic = {}

    for line in puzzle_input:    
        number = int(line)
        
        if (number in statistic) == False:
            statistic[number] = 1
        else:
            statistic[number] += 1
    
    return statistic

def get_most_frequent(statistic):    
    max_number = 0
    max_freq = 0

    for x in statistic:
        if statistic[x] > max_freq:
            max_number = x
            max_freq = statistic[x]

    return max_number


def get_top_n(statistic: dict, n: int, next_id_func: function):
    ids = []
    while n != 0:
        next_id = next_id_func(statistic)
        ids.append(next_id)
        statistic.pop(next_id)
        n -= 1

    ids.reverse()
    return ids

file = open("data/day1.txt", "r")
statistic = compute_statistic(file.readlines())

top_ids = get_top_n(statistic, 3, get_most_frequent)

solution = 1

for id in top_ids:
    solution *= id

print(solution)