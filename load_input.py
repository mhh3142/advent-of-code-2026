import argparse
from pathlib import Path


"""
Need to improve this function to use __file__ to locate the input
this will make the code more robust. Code should look like 

Path(current_file).resolve().parent / input_path

current_file should be pased as an arg when the func is called,
e.g "day-02".

DO NOT USE __file__
"""


def get_input_path() -> str:
    """
    Fetches the input file path name, depending on a full or test run flag.

    :return: input_path
    :rtype: str
    """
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

    return p.name