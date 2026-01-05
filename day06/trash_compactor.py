from __future__ import annotations

from argparse import ArgumentParser, ArgumentTypeError
from pathlib import Path
from typing import List

type Matrix = List[List[str]]

class TrashCompactor:
    PLUS = "+"
    MULTIPLY = "*"
    SPACE = " "

    def __init__(self, matrix: Matrix, operations: List[str]):
        self.matrix = matrix
        self.operations = operations

    @staticmethod
    def load_from_file(file_path: Path) -> TrashCompactor:
        transposed_matrix: Matrix = list()
        operations: List[str] = list()
        with open(file_path, "r") as file:
            lines = file.readlines()
            last_line = lines.pop().rstrip("\n")
            positions: List[int] = list()
            for idx, char in enumerate(last_line):
                if char in (TrashCompactor.PLUS, TrashCompactor.MULTIPLY):
                    operations.append(char)
                    positions.append(idx)
            positions.append(len(last_line) + 1)
            for raw_line in lines:
                line = raw_line.rstrip("\n")
                row: List[str] = list()
                for idx in range(1, len(positions)):
                    start, end = positions[idx - 1], positions[idx] - 1
                    number_str = line[start:end]
                    row.append(number_str)
                transposed_matrix.append(row)
        transposed_matrix = [list(row) for row in zip(*transposed_matrix)]
        return TrashCompactor(transposed_matrix, operations)

    def solve_part_one(self) -> int:
        total = 0
        for numbers, operation in zip(self.matrix, self.operations):
            row = [int(num.strip()) for num in numbers]
            if operation == TrashCompactor.PLUS:
                total += sum(row)
            elif operation == TrashCompactor.MULTIPLY:
                row_product = 1
                for num in row:
                    row_product *= num
                total += row_product
        return total

    def solve_part_two(self) -> int:
        total = 0
        for numbers, operation in zip(self.matrix, self.operations):
            cephalopod_matrix: List[str] = [
                "".join(filter(lambda x: x != TrashCompactor.SPACE, row))
                for row in zip(*numbers)
            ]
            row = [int(num.strip()) for num in cephalopod_matrix]
            if operation == TrashCompactor.PLUS:
                total += sum(row)
            elif operation == TrashCompactor.MULTIPLY:
                row_product = 1
                for num in row:
                    row_product *= num
                total += row_product
        return total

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

    solver = TrashCompactor.load_from_file(input_file)
    print(f"Part One:   {solver.solve_part_one()}")  # 6172481852142
    print(f"Part Two:   {solver.solve_part_two()}")  # 10188206723429

if __name__ == "__main__":
    main()
