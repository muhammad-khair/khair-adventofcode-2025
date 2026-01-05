from __future__ import annotations

from argparse import ArgumentParser, ArgumentTypeError
from dataclasses import dataclass
from pathlib import Path
from typing import List, Tuple


@dataclass
class FreshRanges:
    start: int
    end: int

class Cafeteria:
    def __init__(self, fresh_ranges: List[FreshRanges], query_ids: List[int]):
        self.fresh_ranges = fresh_ranges
        self.query_ids = query_ids

    @staticmethod
    def load_from_file(file_path: Path) -> Cafeteria:
        fresh_ranges: List[FreshRanges] = list()
        query_ids: List[int] = list()
        with open(file_path, "r") as file:
            has_read_blank_line = False
            for line in file.readlines():
                if line.strip() == "":
                    has_read_blank_line = True
                    continue
                if has_read_blank_line:
                    query_ids.append(int(line.strip()))
                else:
                    start_str, end_str = line.strip().split("-")
                    fresh_ranges.append((int(start_str), int(end_str)))
        return Cafeteria(fresh_ranges, query_ids)

    def solve_part_one(self) -> int:
        fresh_count = 0
        for query_id in self.query_ids:
            for start, end in self.fresh_ranges:
                if start <= query_id <= end:
                    fresh_count += 1
                    break
        return fresh_count

    def solve_part_two(self) -> int:
        sorted_ranges = sorted(self.fresh_ranges)
        unique_ranges: List[Tuple[int, int]] = list()
        for start, end in sorted_ranges:
            if not unique_ranges:
                unique_ranges.append((start, end))
                continue
            last_start, last_end = unique_ranges.pop()
            if start > last_end:
                unique_ranges.append((last_start, last_end))
                unique_ranges.append((start, end))
            else:
                unique_ranges.append((last_start, max(last_end, end)))
        fresh_id_count = 0
        for start, end in unique_ranges:
            fresh_id_count += (end - start + 1)
        return fresh_id_count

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

    solver = Cafeteria.load_from_file(input_file)
    print(f"Part One:   {solver.solve_part_one()}")  # 761
    print(f"Part Two:   {solver.solve_part_two()}")  # 345755049374932

if __name__ == "__main__":
    main()
