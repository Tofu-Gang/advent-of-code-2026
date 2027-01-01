__author__ = "Jakub Franěk"
__email__ = "tofugangsw@gmail.com"

"""
--- Day 3 ---
"""

from src.day_03.forest import Forest
from src.utils.utils import print_puzzle_solution
from typing import Tuple

INPUT_FILE_PATH = "src/day_03/input.txt"


########################################################################################################################

def _load_forest_map() -> Tuple[str, ...]:
    """
    :return: forest map as tuple of strings; each line of map corresponds to one string
    """

    with open(INPUT_FILE_PATH, "r") as f:
        return tuple(line.strip() for line in f.readlines())

########################################################################################################################

def puzzle_01() -> None:
    """
    :return: None; Answer should be 384
    """

    forest_map = _load_forest_map()
    forest = Forest(forest_map)
    forest.search_grid_aligned_squares()
    print_puzzle_solution(forest.grid_aligned_squares_count)

########################################################################################################################

def puzzle_02() -> None:
    """
    :return: None; Answer should be 1785
    """

    forest_map = _load_forest_map()
    forest = Forest(forest_map)
    forest.search_all_squares()
    print_puzzle_solution(forest.all_squares_count)

########################################################################################################################
