from day2_1 import get_total_length

program = open("data/day2.txt").readline().strip()

def optimize_program(program):
    priority = "rvbgyo"

    solution = ""

    for c in priority:
        solution += c * program.count(c)

    return solution

optimized_program = optimize_program(program)

print(get_total_length(optimize_program))
