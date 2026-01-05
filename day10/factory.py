from __future__ import annotations

from argparse import ArgumentParser, ArgumentTypeError
from collections import deque
from dataclasses import astuple, dataclass
from pathlib import Path
from typing import cast, Deque, List, Set, Tuple

from z3 import Optimize, Int, IntNumRef, sat as SAT, Sum


@dataclass
class Manual:
    lights: List[str]
    wirings: List[List[int]]
    joltages: List[int]

class Factory:
    ON = "#"
    OFF = "."

    def __init__(self, manuals: List[Manual]):
        self.manuals = manuals

    @staticmethod
    def load_from_file(file_path: Path) -> Factory:
        manuals: List[Manual] = list()
        with open(file_path, "r") as file:
            for line in file.readlines():
                chunks = line.strip().split()
                lights = chunks[0].removeprefix("[").removesuffix("]")
                wirings = list(map(
                    lambda chunk: list(map(int, chunk.split(","))),
                    map(
                        lambda chunk: chunk.removeprefix("(").removesuffix(")"),
                        chunks[1: len(chunks) - 1],
                    )
                ))
                joltages = list(map(int, chunks[-1].removeprefix("{").removesuffix("}").split(",")))
                manuals.append(Manual(lights, wirings, joltages))
        return Factory(manuals)

    def solve_part_one(self) -> int:
        min_button_presses: List[int] = list()
        for manual in self.manuals:
            target_lights, buttons, _ = astuple(manual)
            queue: Deque[Tuple[List[str], int]] = deque()
            queue.append(([self.OFF for _ in target_lights], 0))
            visited: Set[str] = set()
            while queue:
                light_state, steps = queue.popleft()
                lights = "".join(light_state)
                if lights == target_lights:
                    min_button_presses.append(steps)
                    break
                if lights in visited:
                    continue
                visited.add(lights)
                for button in buttons:
                    next_light_state = light_state[:]
                    for pos in button:
                        next_light_state[pos] = self.OFF if (next_light_state[pos] == self.ON) else self.ON
                    queue.append((next_light_state, steps + 1))
        return sum(min_button_presses)

    def solve_part_two(self) -> int:
        min_button_presses: List[int] = list()
        for idx, manual in enumerate(self.manuals):
            _, buttons, joltage_requirements = astuple(manual)
            button_matrix: List[List[int]] = list()
            for button_group in buttons:
                row = [0 for _ in joltage_requirements]
                for button in button_group:
                    row[button] = 1
                button_matrix.append(row)

            matrix_a = [list(row) for row in zip(*button_matrix)]
            matrix_x = [Int(f"x{i}") for i in range(len(matrix_a[0]))]
            matrix_b = joltage_requirements

            optimiser = Optimize()
            for xi in matrix_x:
                optimiser.add(xi >= 0)
            for row, bi in zip(matrix_a, matrix_b):
                optimiser.add(Sum(row[i] * matrix_x[i] for i in range(len(matrix_a[0]))) == bi)
            optimiser.minimize(Sum(matrix_x))

            if optimiser.check() == SAT:
                model = optimiser.model()
                solution = [cast(IntNumRef, model[xi]).as_long() for xi in matrix_x]
                min_button_presses.append(sum(solution))
            else:
                raise ValueError(f"[{idx}] No exact integer solution for x")
        return sum(min_button_presses)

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

    solver = Factory.load_from_file(input_file)
    print(f"Part One:   {solver.solve_part_one()}")  # 535
    print(f"Part Two:   {solver.solve_part_two()}")  # 21021

if __name__ == "__main__":
    main()
