from __future__ import annotations

from argparse import ArgumentParser, ArgumentTypeError
from pathlib import Path
from typing import List, Tuple

from shapely.geometry import Polygon

type Coord = Tuple[int, int]

class MovieTheater:
    def __init__(self, coords: List[Coord]):
        self.coords = coords

    @staticmethod
    def load_from_file(file_path: Path) -> MovieTheater:
        coords: List[Coord] = list()
        with open(file_path, "r") as file:
            for line in file.readlines():
                raw_coords = list(map(int, line.strip().split(",")))
                coords.append((raw_coords[0], raw_coords[1]))
        return MovieTheater(coords)

    def solve_part_one(self) -> int:
        coords = self.coords
        largest_area = 0
        for li in range(len(coords)):
            for ri in range(li + 1, len(coords)):
                l_x, l_y = coords[li]
                r_x, r_y = coords[ri]
                area = (abs(l_x - r_x) + 1) * (abs(l_y - r_y) + 1)
                largest_area = max(largest_area, area)
        return largest_area

    def solve_part_two(self) -> int:
        coords = self.coords
        largest_area = 0
        borders = Polygon(coords)
        for li in range(len(coords)):
            for ri in range(li + 1, len(coords)):
                l_x, l_y = coords[li]
                r_x, r_y = coords[ri]
                c1 = l_x, l_y
                c2 = l_x, r_y
                c3 = r_x, r_y
                c4 = r_x, l_y
                rectangle = Polygon([c1, c2, c3, c4])
                is_inside = rectangle.within(borders)
                if is_inside:
                    area = (abs(l_x - r_x) + 1) * (abs(l_y - r_y) + 1)
                    largest_area = max(largest_area, area)
        return largest_area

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

    solver = MovieTheater.load_from_file(input_file)
    print(f"Part One:   {solver.solve_part_one()}")  # 4729332959
    print(f"Part Two:   {solver.solve_part_two()}")  # 1474477524

if __name__ == "__main__":
    main()
