import argparse
from pathlib import Path


def get_input_path() -> str:
    """
    Fetches the input file path name, depending on a full or test run.

    :return input_path:
    :rtype str:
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