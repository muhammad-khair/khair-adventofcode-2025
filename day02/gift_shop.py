from __future__ import annotations

from argparse import ArgumentParser, ArgumentTypeError
from dataclasses import dataclass
from pathlib import Path
from typing import List


@dataclass
class IdRange:
    start: int
    end: int

class GiftShop:
    def __init__(self, ranges: List[IdRange]):
        self.ranges = ranges

    @staticmethod
    def load_from_file(file_path: Path) -> GiftShop:
        ranges: List[IdRange] = list()
        with open(file_path, "r") as file:
            for line in file.read().split(","):
                line = line.strip().split("-")
                start, end = int(line[0]), int(line[1])
                ranges.append(IdRange(start, end))
        return GiftShop(ranges)

    @staticmethod
    def is_invalid_id(string_repr: str, chunk_count: int) -> bool:
        if (len(string_repr) % chunk_count) != 0:
            return False
        chunk_size = len(string_repr) // chunk_count
        reference = string_repr[:chunk_size]
        for pos in range(1, chunk_count):
            chunk = string_repr[pos * chunk_size : (pos + 1) * chunk_size]
            if chunk != reference:
                return False
        return True

    def solve_part_one(self) -> int:
        invalid_ids = 0
        for id_range in self.ranges:
            for value in range(id_range.start, id_range.end + 1):
                string_repr = str(value)
                if self.is_invalid_id(string_repr, chunk_count = 2):
                    invalid_ids += value
        return invalid_ids

    def solve_part_two(self) -> int:
        invalid_ids = 0
        for id_range in self.ranges:
            for value in range(id_range.start, id_range.end + 1):
                string_repr = str(value)
                for chunk_count in range(2, len(string_repr) + 1):
                    if self.is_invalid_id(string_repr, chunk_count):
                        invalid_ids += value
                        break
        return invalid_ids

def file_argument_type(path_string: str) -> Path:
    path_object = Path(path_string)
    if not path_object.is_file():
        raise ArgumentTypeError(f"Invalid file path: {path_string} does not exist or is not a file.")
    return path_object

def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("file", type=file_argument_type)
    input_file: Path = parser.parse_args().file
    print(f"Using file: {input_file}")

    solver = GiftShop.load_from_file(input_file)
    print(f"Part One:   {solver.solve_part_one()}")  # 56660955519
    print(f"Part Two:   {solver.solve_part_two()}")  # 79183223243

if __name__ == "__main__":
    main()
