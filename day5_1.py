from re import match

def parse_input(buttons_str):
    buttons = buttons_str.split(' ')

    actions = []

    for button in buttons:
        actions.append(button_to_action(button))

    return actions

def button_to_action(button):
    if match(r"^\[\d\]$", button):
        return lambda x: int(str(x) + button[1])
    elif match(r"^\[\*\d\]$", button):
        return lambda x: x * int(button[2])
    elif match(r"^\[/\d\]$", button):
        return lambda x: x // int(button[2])
    elif match(r"^\[\d->\d\]$", button):
        return lambda x: int(str(x).replace(button[1], button[4]))
    elif button == "[oct]":
        return lambda x: int(format(x, 'o'))
    elif button == "[bksp]":
        return lambda x: 0 if x < 10 else int(str(x)[:-1])


def find_numbers(actions: list, depth: int, current: int) -> set[int]:
    if depth == 0:
        return {current}

    found = set()

    for action in actions:
        found = found.union(find_numbers(actions, depth - 1, action(current)))

    return found


if __name__ == "__main__":
    with open("data/day5.txt") as f:
        button_str = f.readline().strip()
        actions = parse_input(button_str)
        print(sum(find_numbers(actions, 3, 0)))