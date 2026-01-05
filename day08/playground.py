from __future__ import annotations

from argparse import ArgumentParser, ArgumentTypeError
from pathlib import Path
from typing import Dict, List, Set, Tuple

type Coord = Tuple[int, int, int]

class Playground:
    def __init__(self, coords: List[Coord], limit: int):
        self.coords = coords
        self.limit = limit

    @staticmethod
    def load_from_file(file_path: Path) -> Playground:
        coords: List[Coord] = list()
        with open(file_path, "r") as file:
            for line in file.readlines():
                raw_coords = list(map(int, line.strip().split(",")))
                coords.append((raw_coords[0], raw_coords[1], raw_coords[2]))
        limit = 1000 if ("input.txt" in str(file_path)) else 10
        return Playground(coords, limit)

    @staticmethod
    def calculate_squared_distance(a: Coord, b: Coord) -> int:
        ax, ay, az = a
        bx, by, bz = b
        return (ax - bx) ** 2 + (ay - by) ** 2 + (az - bz) ** 2

    def solve_part_one(self) -> int:
        distances: List[int, Coord, Coord] = list()
        for li in range(len(self.coords)):
            for ri in range(li + 1, len(self.coords)):
                left = self.coords[li]
                right = self.coords[ri]
                distance = self.calculate_squared_distance(left, right)
                distances.append((distance, left, right))
        distances.sort()

        circuits: Dict[Coord, int] = dict()
        reverse_circuits: Dict[int, Set[Coord]] = dict()
        for i, c in enumerate(self.coords):
            circuits[c] = i + 1
            reverse_circuits[i + 1] = {c}

        for _, l, r in distances[:self.limit]:
            l_circuit = circuits[l]
            r_circuit = circuits[r]
            if l_circuit == r_circuit:
                continue
            if len(reverse_circuits[l_circuit]) > len(reverse_circuits[r_circuit]):
                # merge right into left group
                for r_item in reverse_circuits[r_circuit]:
                    circuits[r_item] = l_circuit
                    reverse_circuits[l_circuit].add(r_item)
                reverse_circuits.pop(r_circuit)
            else:
                # merge left into right group
                for l_item in reverse_circuits[l_circuit]:
                    circuits[l_item] = r_circuit
                    reverse_circuits[r_circuit].add(l_item)
                reverse_circuits.pop(l_circuit)

        sizes: Dict[int, int] = dict()
        for group_id, group in reverse_circuits.items():
            sizes[group_id] = len(group)
        top_three_sizes = sorted(set(sizes.values()), reverse=True)[:3]
        product = 1
        for size in top_three_sizes:
            product *= size
        return product

    def solve_part_two(self) -> int:
        distances: List[int, Coord, Coord] = list()
        for li in range(len(self.coords)):
            for ri in range(li + 1, len(self.coords)):
                left = self.coords[li]
                right = self.coords[ri]
                distance = self.calculate_squared_distance(left, right)
                distances.append((distance, left, right))
        distances.sort()

        circuits: Dict[Coord, int] = dict()
        reverse_circuits: Dict[int, Set[Coord]] = dict()
        for i, c in enumerate(self.coords):
            circuits[c] = i + 1
            reverse_circuits[i + 1] = {c}

        for _, l, r in distances:
            l_circuit = circuits[l]
            r_circuit = circuits[r]
            if l_circuit == r_circuit:
                continue
            if len(reverse_circuits[l_circuit]) > len(reverse_circuits[r_circuit]):
                # merge right into left group
                for r_item in reverse_circuits[r_circuit]:
                    circuits[r_item] = l_circuit
                    reverse_circuits[l_circuit].add(r_item)
                reverse_circuits.pop(r_circuit)
            else:
                # merge left into right group
                for l_item in reverse_circuits[l_circuit]:
                    circuits[l_item] = r_circuit
                    reverse_circuits[r_circuit].add(l_item)
                reverse_circuits.pop(l_circuit)
            if len(reverse_circuits) == 1:
                return l[0] * r[0]
        return -1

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

    solver = Playground.load_from_file(input_file)
    print(f"Part One:   {solver.solve_part_one()}")  # 81536
    print(f"Part Two:   {solver.solve_part_two()}")  # 7017750530

if __name__ == "__main__":
    main()
