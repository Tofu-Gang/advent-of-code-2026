__author__ = "Jakub Franěk"
__email__ = "tofugangsw@gmail.com"

from operator import itemgetter
from typing import Tuple
from math import prod

"""
--- Day 1 ---
"""

from src.utils.utils import print_puzzle_solution

INPUT_FILE_PATH = "src/day_01/input.txt"


########################################################################################################################

def _load_ids() -> Tuple[int, ...]:
    """
    :return: tuple of ints of puzzle input ids
    """

    with open(INPUT_FILE_PATH, "r") as f:
        return tuple(int(value) for value in f.readlines())

########################################################################################################################

def _get_sorted_ids(ids: Tuple[int, ...]) -> tuple[int, ...]:
    """
    :param ids: should be used with puzzle input ids as tuple of ints
    :return: ids sorted from least common to most common as tuple of ints
    """

    unique_ids = set(ids)
    quantities = {value: ids.count(value) for value in unique_ids}
    return tuple(dict(sorted(quantities.items(), key=itemgetter(1))).keys())

########################################################################################################################

def _product(ids: Tuple[int, ...]) -> int:
    """
    :param ids: tuple of ids as ints
    :return: product of the ids as int
    """

    return prod(ids)

########################################################################################################################

def _get_three_most_common_ids(ids: Tuple[int, ...]) -> tuple[int, ...]:
    """
    :param ids: should be used with puzzle input ids as tuple of ints
    :return: three most common ids as tuple of ints
    """

    return tuple(reversed(_get_sorted_ids(ids)))[:3]

########################################################################################################################

def _get_three_least_common_ids(ids: Tuple[int, ...]) -> tuple[int, ...]:
    """
    :param ids: should be used with puzzle input ids as tuple of ints
    :return: three least common ids as tuple of ints
    """

    return _get_sorted_ids(ids)[:3]

########################################################################################################################

def puzzle_01() -> None:
    """
    :return: None; Answer should be 126865256
    """

    ids = _load_ids()
    three_most_common_ids = _get_three_most_common_ids(ids)
    product = _product(three_most_common_ids)
    print_puzzle_solution(product)

########################################################################################################################

def puzzle_02() -> None:
    """
    :return: None; Answer should be 22929900
    """

    ids = _load_ids()
    three_least_common_ids = _get_three_least_common_ids(ids)
    product = _product(three_least_common_ids)
    print_puzzle_solution(product)

########################################################################################################################
