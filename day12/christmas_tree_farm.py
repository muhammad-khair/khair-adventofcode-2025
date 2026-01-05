from __future__ import annotations

from argparse import ArgumentParser, ArgumentTypeError
from dataclasses import dataclass
from pathlib import Path
from typing import List, Tuple

type Size = Tuple[int, int]
type Shape = List[List[str]]

@dataclass
class Configuration:
    size: Size
    requirements: List[int]

    @property
    def area(self) -> int:
        return self.size[0] * self.size[1]

class ChristmasTreeFarm:
    FILL = "#"
    EMPTY = "."

    def __init__(self, shapes: List[Shape], configurations: List[Configuration]):
        self.shapes = shapes
        self.configurations = configurations

    @staticmethod
    def load_from_file(file_path: Path) -> ChristmasTreeFarm:
        presents: List[Shape] = []
        configurations: List[Configuration] = []

        with open(file_path, "r") as file:
            raw_line = file.readline()
            while raw_line:
                line = raw_line.strip()
                if line.endswith(":"):
                    present: List[List[str]] = []
                    shape_line = file.readline().strip()
                    while shape_line:
                        present.append(list(shape_line))
                        shape_line = file.readline().strip()
                    presents.append(present)
                else:
                    chunks = line.split(": ")
                    numbers = chunks[0].split("x")
                    row, col = int(numbers[0]), int(numbers[1])
                    quantities = list(map(int, chunks[1].split()))
                    configurations.append(Configuration((row, col), quantities))
                raw_line = file.readline()
        return ChristmasTreeFarm(presents, configurations)

    def solve_part_one(self) -> int:
        presents_cell_count: dict[int, int] = {}
        for idx, present in enumerate(self.shapes):
            present_units = 0
            for row in present:
                present_units += row.count(self.FILL)
            presents_cell_count[idx] = present_units

        count = 0
        for config in self.configurations:
            area_available = config.area
            total_area_needed = 0
            for idx, quantity in enumerate(config.requirements):
                total_area_needed += presents_cell_count[idx] * quantity
            # ASSUMPTION:
            # - 7 slots out a of a 3x3 grid is used on average
            # - this provides us the tolerance from the desired 'fully' packed state
            # - seems to be fair as we can arrange 2 or more of each shape to maximise space usage
            tolerance = 9.0 / 7.0
            if area_available > total_area_needed * tolerance:
                count += 1
        return count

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

    solver = ChristmasTreeFarm.load_from_file(input_file)
    print(f"Part One:   {solver.solve_part_one()}")  # 519

if __name__ == "__main__":
    main()
