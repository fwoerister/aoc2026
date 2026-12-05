from day5_1 import parse_input, button_to_action

def find_numbers(actions: list, current: int) -> set[int]:
    found = {current}
    available_actions = {current: list(actions)}

    while True:
        next = set()
        for v in found:
            for a in actions:
                r = a(v)
                if r <= 9999:
                    next.add(r)
                    
        diff = next.difference(found)
        found = found.union(next)

        if not diff:
            break
        

    return found


if __name__ == "__main__":
    with open("data/day5.txt") as f:
        button_str = f.readline().strip()

    actions = parse_input(button_str)

    print(sum(find_numbers(actions, 0)))
