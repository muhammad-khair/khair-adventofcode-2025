from __future__ import annotations

from argparse import ArgumentParser, ArgumentTypeError
from pathlib import Path
from typing import Dict, Set, Tuple

type Graph = Dict[str, Set[str]]
type Pair = Tuple[str, str]

class Reactor:
    def __init__(self, paths: Graph, reference_name: str):
        self.paths = paths
        self.reference_name = reference_name

    @staticmethod
    def load_from_file(file_path: Path) -> Reactor:
        paths: Graph = dict()
        with open(file_path, "r") as file:
            for raw_line in file.readlines():
                line = raw_line.strip()
                key = line.split(":")[0]
                children = line.split(": ")[1].split(" ")
                if key not in paths:
                    paths[key] = set()
                for child in children:
                    paths[key].add(child)
                    if child not in paths:
                        paths[child] = set()
        return Reactor(paths, str(file_path))

    def dfs(self, start: str, end: str) -> int:
        visited: Dict[str, int] = dict()
        def _dfs(key: str) -> int:
            if key == end:
                return 1
            if key in visited:
                return visited[key]
            count = 0
            for route in self.paths[key]:
                count += _dfs(route)
            visited[key] = count
            return count
        return _dfs(start)

    def solve_part_one(self) -> int:
        start, end = "you", "out"
        if "sample_02" in self.reference_name:
            start, end = "svr", "out"
        return self.dfs(start, end)

    def solve_part_two(self) -> int:
        if "sample_01" in self.reference_name:
            return self.solve_part_one()

        start, end = "svr", "out"
        check_one, check_two = "dac", "fft"

        combi_one = self.dfs(start, check_one) \
            * self.dfs(check_one, check_two) \
            * self.dfs(check_two, end)
        combi_two = self.dfs(start, check_two) \
            * self.dfs(check_two, check_one) \
            * self.dfs(check_one, end)
        return combi_one + combi_two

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

    solver = Reactor.load_from_file(input_file)
    print(f"Part One:   {solver.solve_part_one()}")  # 724
    print(f"Part Two:   {solver.solve_part_two()}")  # 473930047491888

if __name__ == "__main__":
    main()
