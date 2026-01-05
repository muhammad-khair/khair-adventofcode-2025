from __future__ import annotations

from argparse import ArgumentParser, ArgumentTypeError
from dataclasses import dataclass
from enum import Enum
from pathlib import Path
from typing import List


class Direction(Enum):
    R = "R"
    L = "L"

@dataclass
class Turn:
    direction: Direction
    steps: int

class SecretEntrance:
    def __init__(self, instructions: List[Turn]):
        self.instructions = instructions

    @staticmethod
    def load_from_file(file_path: Path) -> SecretEntrance:
        instructions: List[Turn] = list()
        with open(file_path, "r") as file:
            for line in file.readlines():
                line = line.strip()
                direction, steps = line[0], int(line[1:])
                instructions.append(Turn(
                    direction=Direction[direction],
                    steps=steps,
                ))
        return SecretEntrance(instructions)

    def solve_part_one(self, dial: int = 50) -> int:
        zero_count = 0
        for turn in self.instructions:
            if turn.direction == Direction.R:
                dial = (dial + turn.steps) % 100
            elif turn.direction == Direction.L:
                dial = (dial - turn.steps) % 100
            if dial == 0:
                zero_count += 1
        return zero_count

    def solve_part_two(self, dial: int = 50) -> int:
        zero_count = 0
        for turn in self.instructions:
            for _ in range(turn.steps):
                if turn.direction == Direction.R:
                    dial = (dial + 1) % 100
                elif turn.direction == Direction.L:
                    dial = (dial - 1) % 100
                if dial == 0:
                    zero_count += 1
        return zero_count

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

    solver = SecretEntrance.load_from_file(input_file)
    print(f"Part One:   {solver.solve_part_one()}")  # 962
    print(f"Part Two:   {solver.solve_part_two()}")  # 5782

if __name__ == "__main__":
    main()
