from day4_1 import find_shortest_instruction

if __name__ == "__main__":
    with open("data/day4.txt") as f:
        barcode = ""

        for line in f:
            barcode += line.strip()

        print(len(find_shortest_instruction(barcode)))

