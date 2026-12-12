__author__ = "Jakub Franěk"
__email__ = "tofugangsw@gmail.com"

"""
Main execution; import puzzles from specific days and run them.
"""

from src.day_01 import puzzle as day_01_puzzle

########################################################################################################################

if __name__ == "__main__":
    """
    Runs specified puzzles.
    """

    day_01_puzzle.puzzle_01()
    day_01_puzzle.puzzle_02()

########################################################################################################################
