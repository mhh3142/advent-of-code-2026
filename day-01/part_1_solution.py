"""
Task: Find the 3 most common IDs from the ID list and multiply them together.
"""
import argparse

def order_by_key():
    """"""


def main(ids: list[int]):
    """"""
    print(ids) # test output

    count_dict = {}
    for id in ids:
        count_dict[id] = count_dict.get(id, 0) + 1

    print(count_dict) # test output

    # new idea
    top_three = sorted(
        [(row[1], row[0]) for row in list(count_dict.items())],
        reverse=True
    )[:3]

    top_three = sorted([(row[1], row[0]) for row in list(count_dict.items())[:3]])

    unique_ids = list(count_dict.keys())



    top_three = sorted(unique_ids, reverse=True)[:3]
    print(top_three)

    

    for id in unique_ids[3:]:
        for idx, freq in enumerate(top_three):
            if count_dict[id] > freq:
                top_three[idx] = count_dict[id]


    """
    for a dict implementation
    key is id, value is count
    key is freq, value is coun
    if I collect a freq dict then I may still need to order those freq
    to get 3 most common, that list will be the same len as orig list
    This could be the type of problem where I need to be clever with space
    optimision, and fix time optimisation with early exit conditions
    """



if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--full",
        action="store_true",
        help="Flags a full input run rather than a test run."
    )
    args = parser.parse_args()

    input_file = r".\test_input.txt"

    if args.full:
        input_file = r".\input.txt"

    with open(input_file, "r") as file:
        ids = [int(num.strip()) for num in file.readlines()]

    main(ids=ids)
