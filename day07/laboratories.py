from __future__ import annotations

from argparse import ArgumentParser, ArgumentTypeError
from collections import deque
from pathlib import Path
from typing import Deque, Dict, List, Set, Tuple

type Matrix = List[List[str]]
type Cell = Tuple[int, int]

class Laboratories:
    START = "S"
    SPLITTER = "^"

    def __init__(self, matrix: Matrix):
        self.matrix = matrix

    @staticmethod
    def load_from_file(file_path: Path) -> Laboratories:
        matrix: Matrix = list()
        with open(file_path, "r") as file:
            for raw_line in file.readlines():
                line = raw_line.rstrip("\n")
                matrix.append(list(line))
        return Laboratories(matrix)

    def solve_part_one(self) -> int:
        start_row, start_col = 1, self.matrix[0].index(self.START)
        splitters_visited = 0
        queue: Deque[Cell] = deque()
        queue.append((start_row, start_col))
        visited: Set[Cell] = set()
        while queue:
            r, c = queue.popleft()
            if r < 0 or r >= len(self.matrix) or c < 0 or c >= len(self.matrix[0]):
                continue
            if (r, c) in visited:
                continue
            visited.add((r, c))
            if self.matrix[r][c] == self.SPLITTER:
                splitters_visited += 1
                queue.append((r, c - 1))
                queue.append((r, c + 1))
            else:
                queue.append((r + 1, c))
        return splitters_visited

    def solve_part_two(self) -> int:
        start_row, start_col = 1, self.matrix[0].index(self.START)
        visited_splitters: Dict[Cell, int] = dict()

        def dfs(cell: Cell) -> int:
            if cell in visited_splitters:
                return visited_splitters[cell]
            r, c = cell
            if r < 0 or r >= len(self.matrix) or c < 0 or c >= len(self.matrix[0]):
                return 0
            if r == len(self.matrix) - 1:
                return 1
            if self.matrix[r][c] == self.SPLITTER:
                split_left = dfs((r, c - 1))
                split_righ = dfs((r, c + 1))
                total_paths = split_left + split_righ
                visited_splitters[cell] = total_paths
                return total_paths
            else:
                return dfs((r + 1, c))
        
        return dfs((start_row, start_col))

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

    solver = Laboratories.load_from_file(input_file)
    print(f"Part One:   {solver.solve_part_one()}")  # 1626
    print(f"Part Two:   {solver.solve_part_two()}")  # 48989920237096

if __name__ == "__main__":
    main()
