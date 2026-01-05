from __future__ import annotations

from argparse import ArgumentParser, ArgumentTypeError
from copy import deepcopy
from pathlib import Path
from typing import List, Tuple

type Grid = List[List[str]]
type Coord = Tuple[int, int]

class PrintingDepartment:
    FLOOR = "."
    TOILET_ROLL = "@"
    REPLACED = "_"

    def __init__(self, grid: Grid):
        self.grid = grid

    @staticmethod
    def load_from_file(file_path: Path) -> PrintingDepartment:
        grid: Grid = list()
        with open(file_path, "r") as file:
            for line in file.readlines():
                grid.append(list(line.strip()))
        return PrintingDepartment(grid)

    @staticmethod
    def get_neighbouring_rolls(grid: Grid, cell: Coord) -> List[Coord]:
        r, c = cell
        rows = len(grid)
        cols = len(grid[0])
        accessible_rolls: List[Coord] = list()
        directions = [
            (-1, -1),
            (-1, 0),
            (-1, 1),
            (0, -1),
            (0, 1),
            (1, -1),
            (1, 0),
            (1, 1),
        ]
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == PrintingDepartment.TOILET_ROLL:
                accessible_rolls.append((nr, nc))
        return accessible_rolls

    def solve_part_one(self) -> int:
        accessible_rolls = 0
        for r, row in enumerate(self.grid):
            for c, cell in enumerate(row):
                if cell != self.TOILET_ROLL:
                    continue
                neighbouring_rolls = self.get_neighbouring_rolls(self.grid, (r, c))
                if len(neighbouring_rolls) < 4:
                    accessible_rolls += 1
        return accessible_rolls

    def solve_part_two(self) -> int:
        accessible_rolls = 0
        new_grid = deepcopy(self.grid)
        while True:
            selected_rolls: List[Coord] = list()
            for r, row in enumerate(new_grid):
                for c, cell in enumerate(row):
                    if cell != self.TOILET_ROLL:
                        continue
                    neighbouring_rolls = self.get_neighbouring_rolls(new_grid, (r, c))
                    if len(neighbouring_rolls) < 4:
                        selected_rolls.append((r, c))
            for (r, c) in selected_rolls:
                new_grid[r][c] = self.REPLACED
                accessible_rolls += 1
            if not selected_rolls:
                break
        return accessible_rolls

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

    solver = PrintingDepartment.load_from_file(input_file)
    print(f"Part One:   {solver.solve_part_one()}")  # 1537
    print(f"Part Two:   {solver.solve_part_two()}")  # 8707

if __name__ == "__main__":
    main()
