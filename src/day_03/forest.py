__author__ = "Jakub Franěk"
__email__ = "tofugangsw@gmail.com"

"""
Forest implementation for day 03 puzzles.
"""

from typing import Tuple


########################################################################################################################

class Forest:
    GROUND = "."
    TREE = "#"

########################################################################################################################

    def __init__(self, forest_map: Tuple[str, ...]):
        """
        A forest consists of either trees (#) or ground (.). Input map of the forest is a tuple of strings where only
        these two values occur.

        The goal is to find the number of squares formed by four trees as its corners. For puzzle 1, only grid-aligned
        squares count. For puzzle 2, squares can also be rotated.

        :param forest_map: forest map as tuple of strings; each line of map corresponds to one string
        """

        self._map = forest_map
        self._grid_aligned_squares_count = 0
        self._all_squares_count = 0

########################################################################################################################

    @property
    def grid_aligned_squares_count(self) -> int:
        """
        :return: number of grid aligned squares in the forest as int
        """

        return self._grid_aligned_squares_count

########################################################################################################################

    @property
    def all_squares_count(self) -> int:
        """
        :return: number of all squares (including rotated) in the forest as int
        """

        return self._all_squares_count

########################################################################################################################

    def search_grid_aligned_squares(self) -> None:
        """
        Account for all grid-aligned squares formed by four trees as its corners.
        """

        for row in range(len(self._map)):
            for column in range(len(self._map[row])):
                tile1 = self._map[row][column]

                if tile1 == self.TREE:
                    for distance in range(1, len(self._map[row]) - column):
                        try:
                            tile2 = self._map[row][column + distance]
                            tile3 = self._map[row + distance][column]
                            tile4 = self._map[row + distance][column + distance]

                            if tile2 == self.TREE and tile3 == self.TREE and tile4 == self.TREE:
                                self._grid_aligned_squares_count += 1
                        except IndexError:
                            pass

########################################################################################################################

    def search_all_squares(self) -> None:
        """
        Account for all squares (grid-aligned and rotated) formed by four trees as its corners.
        """

        for row in range(len(self._map)):
            for column in range(len(self._map[row])):
                tile1 = self._map[row][column]

                if tile1 == self.TREE:
                    for row_distance in range(len(self._map) - row):
                        # column - row_distance forms y coord of a potential square corner; this value must be > 0,
                        # since -1 is a valid index but produces wrong results in the search algorithm
                        if column >= row_distance:
                            for column_distance in range(1, len(self._map[row]) - column):
                                # column + column_distance - row_distance forms a y coord of a potential square corner;
                                # this value must be > 0, since -1 is a valid index but produces wrong results in the
                                # search algorithm
                                if column + column_distance >= row_distance:
                                    try:
                                        tile2 = self._map[row + row_distance][column + column_distance]
                                        tile3 = self._map[row + row_distance + column_distance][column + column_distance - row_distance]
                                        tile4 = self._map[row + column_distance][column - row_distance]

                                        if tile2 == self.TREE and tile3 == self.TREE and tile4 == self.TREE:
                                            self._all_squares_count += 1
                                    except IndexError:
                                        pass

########################################################################################################################
