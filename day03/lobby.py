from __future__ import annotations

from argparse import ArgumentParser, ArgumentTypeError
from pathlib import Path
from typing import Dict, List, Tuple

type Joltage = List[int]
type Range = Tuple[int, int]

class Lobby:
    def __init__(self, joltages: List[Joltage]):
        self.joltages = joltages

    @staticmethod
    def load_from_file(file_path: Path) -> Lobby:
        joltages: List[Joltage] = list()
        with open(file_path, "r") as file:
            for line in file.readlines():
                joltages.append(list(map(int, line.strip())))
        return Lobby(joltages)

    def solve_part_one(self) -> int:
        joltage = 0
        for bank in self.joltages:
            max_joltage = 0
            ranges: Dict[int, Tuple[int, int]] = dict()
            for idx, battery in enumerate(bank):
                if battery not in ranges:
                    ranges[battery] = (idx, idx)
                else:
                    start, _ = ranges[battery]
                    ranges[battery] = (start, idx)
            for value in range(9, -1, -1):
                if value not in ranges:
                    continue
                head, _ = ranges[value]
                for complement in range(9, -1, -1):
                    if complement not in ranges:
                        continue
                    _, tail = ranges[complement]
                    if tail > head:
                        max_joltage = max(max_joltage, value * 10 + complement)
            joltage += max_joltage
        return joltage

    def solve_part_two(self) -> int:
        joltage = 0
        for bank in self.joltages:
            raw_bank = "".join([str(b) for b in bank])
            local_digits: List[str] = list()
            local_cache: Dict[Range, int] = dict()

            def dfs(start_position: int = 0, depth: int = 12) -> int:
                if depth == 0:
                    return int("".join(local_digits))
                for position in range(start_position, len(raw_bank) - depth):
                    if local_cache.get((position, depth)) is not None:
                        return local_cache[(position, depth)]
                best = 0
                for digit in "987654321":
                    try:
                        search = raw_bank.index(digit, start_position)
                    except ValueError:
                        continue
                    local_digits.append(digit[:])
                    next_best = dfs(search + 1, depth - 1)
                    best = max(best, next_best)
                    local_digits.pop()
                local_cache[(start_position, depth)] = best
                return best

            bank_joltage = dfs()
            joltage += bank_joltage
        return joltage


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

    solver = Lobby.load_from_file(input_file)
    print(f"Part One:   {solver.solve_part_one()}")  # 17085
    print(f"Part Two:   {solver.solve_part_two()}")  # 169408143086082

if __name__ == "__main__":
    main()
