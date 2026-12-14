__author__ = "Jakub Franěk"
__email__ = "tofugangsw@gmail.com"

"""
--- Day 2 ---
"""

from src.day_02.robot import Robot
from src.utils.utils import print_puzzle_solution

INPUT_FILE_PATH = "src/day_02/input.txt"


########################################################################################################################

def _load_program() -> str:
    """
    :return: robot program as a string of instructions
    """

    with open(INPUT_FILE_PATH, "r") as f:
        return f.read().strip()

########################################################################################################################

def puzzle_01() -> None:
    """
    :return: None; Answer should be 3225
    """

    program = _load_program()
    robot = Robot(program)
    robot.run_program()
    print_puzzle_solution(robot.total_distance)

########################################################################################################################

def puzzle_02() -> None:
    """
    :return: None; Answer should be 5455
    """

    program = _load_program()
    robot = Robot(program)
    robot.run_program(optimize_for_longest_distance=True)
    print_puzzle_solution(robot.total_distance)

########################################################################################################################
