"""
Task: Find the 3 most common IDs from the ID list and multiply them together.
"""
import argparse
from math import prod
from pathlib import Path


def main(ids: list[int]):
    """"""
    count_dict = {}
    for id in ids:
        count_dict[id] = count_dict.get(id, 0) + 1

    # output top 3 in the format [(freq, id), (freq, id), (freq, id)]
    top_three = sorted(
        [(row[1], row[0]) for row in list(count_dict.items())],
        reverse=True
    )[:3]

    checksum = prod(id for freq, id in top_three)
    
    print(checksum)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--full",
        action="store_true",
        help="Flags a full input run rather than a test run."
    )
    args = parser.parse_args()

    input_file_raw = "./test_input.txt"

    if args.full:
        input_file_raw = "./input.txt"

    p = Path(input_file_raw)

    with open(p.name, "r") as file:
        ids = [int(num.strip()) for num in file.readlines()]

    main(ids=ids)
