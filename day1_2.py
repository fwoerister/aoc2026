from day1_1 import get_top_n, compute_statistic

def get_least_frequent(statistic: dict):    
    min_number = 0
    min_freq = max(statistic.values()) + 1

    for x in statistic:
        if statistic[x] < min_freq:
            min_number = x
            min_freq = statistic[x]

    return min_number

file = open("data/day1.txt", "r")

statistic = compute_statistic(file.readlines())

top_ids = get_top_n(statistic, 3, get_least_frequent)

solution = 1

for id in top_ids:
    solution *= id

print(solution)