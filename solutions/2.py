# this one got a bit weird

from collections import defaultdict

from solutions.common import get_data

SEQUENCE = "roygbv"

MAP = {colour: SEQUENCE.index(colour) for colour in SEQUENCE}


def part_1(route: str):
    print("# Part 1")
    total_distance = 0
    current_colour = SEQUENCE[0]

    for dest_colour in route:
        print(f"{current_colour} -> {dest_colour}")

        if MAP[dest_colour] > MAP[current_colour]:
            distance = MAP[dest_colour] - MAP[current_colour]
        else:
            distance = (MAP[dest_colour] + len(SEQUENCE)) - MAP[current_colour]

        total_distance += distance
        current_colour = dest_colour

        print(f"++ {distance}")
        print()

    print(f"Result: {total_distance}\n")


def part_2(route: str):
    print("# Part 2")
    letter_count = defaultdict(int)

    for colour in route:
        letter_count[colour] += 1

    total_distance = 0
    current_colour = "r"
    longest_route = ""

    for _ in range(len(route)):
        colour_priority = [
            # jumping to the next instance of current_colour will always be the biggest jump
            current_colour,
            # then the next instance of the colours before the current one in SEQUENCE (reversed)
            *SEQUENCE[: MAP[current_colour]][::-1],
            # then the next instance of the colours after the current one in SEQUENCE (reversed)
            *SEQUENCE[MAP[current_colour] + 1 :][::-1],
        ]
        print(f"{current_colour = }")
        print(f"{colour_priority = }")
        print()

        for priority in colour_priority:
            if letter_count[priority]:
                longest_route += priority
                letter_count[priority] -= 1

                total_distance += 0  # todo

                if MAP[priority] > MAP[current_colour]:
                    distance = MAP[priority] - MAP[current_colour]
                else:
                    distance = (MAP[priority] + len(SEQUENCE)) - MAP[current_colour]

                current_colour = priority
                total_distance += distance

                print(f"-> {current_colour}")
                print(f"++ {distance}")

                break

    print(f"{longest_route = }")
    print(f"Result: {total_distance}")


def main():
    route = get_data("2.txt")
    part_1(route)
    part_2(route)


if __name__ == "__main__":
    main()
