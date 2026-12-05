def verify(instruction, barcode):
    instruction_parts = list(instruction)

    for idx in range(len(barcode)):
        b = barcode[idx]
        i = instruction_parts[idx % len(instruction)]

        if b != "?" and i == "?":
            instruction_parts[idx % len(instruction)] = b
        if b != "?" and i != "?" and i != b:
            return False

    return True


def find_shortest_instruction(barcode):
    barcode = barcode.strip()
    inst = barcode[0]

    while not verify(inst, barcode):
        inst += barcode[len(inst)]

    return inst


if __name__ == "__main__":
    with open("data/day4.txt") as f:
        total = 0

        for line in f:
            total += len(find_shortest_instruction(line))

        print(total)
