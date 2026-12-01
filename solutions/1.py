from collections import defaultdict

from solutions.common import newline_separated_list_int, get_data


def main():
    # This would be trivial with collections.Counter and a bunch of other built-in stuff but
    # I wanted to solve this using just basic types so it's ugly as sin...
    p1_data = get_data("1-1.txt", newline_separated_list_int)

    found_ids = defaultdict(int)

    for _id in p1_data:
        found_ids[_id] += 1

    top_list: list[tuple[int | None, int]] = [(None, 0), (None, 0), (None, 0)]

    for _id, count in found_ids.items():
        for entry_idx in range(len(top_list)):
            if count >= top_list[entry_idx][1]:
                top_list = [*top_list[:entry_idx], (_id, count), *top_list[entry_idx:]][
                    : len(found_ids)
                ]
                break

    top_3_vals = [id_count[0] for id_count in top_list][:3]
    bottom_3_vals = [id_count[0] for id_count in top_list][-3:]

    print(f"1-1 Solution = {top_3_vals[0] * top_3_vals[1] * top_3_vals[2]}")
    print(f"1-2 Solution = {bottom_3_vals[0] * bottom_3_vals[1] * bottom_3_vals[2]}")


if __name__ == "__main__":
    main()
