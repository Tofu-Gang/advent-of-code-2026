__author__ = "Tofu-Gang"
__email__ = "tofugangsw@gmail.com"

from unittest import TestCase, main
from forest import Forest


########################################################################################################################

class TestDay01(TestCase):
    MAP = "MAP"
    SQUARES_COUNT = "SQUARES_COUNT"

    TEST_MAPS_GRID_ALIGNED = (
        { MAP: ("#...#", ".....", ".....", ".....", "#...#"), SQUARES_COUNT: 1 },
        { MAP: (".#..#", ".....", ".....", ".#..#", "....."), SQUARES_COUNT: 1 },
        { MAP: (".....", ".....", ".##..", ".##..", "....."), SQUARES_COUNT: 1 },
        { MAP: ("#.###", ".##.#", "##.##", ".#.#.", ".##.#"), SQUARES_COUNT: 1 },
        { MAP: ("#..#", ".##.", ".##.", "#..#"), SQUARES_COUNT: 2 },
        { MAP: ("#...#", ".....", "..#.#", ".....", "#.#.#"), SQUARES_COUNT: 2 },
        { MAP: ("#...#..", ".......", "..#...#", ".......", "#...#..", ".......", "..#...#"), SQUARES_COUNT: 2 },
        { MAP: (".##..", ".##.#", ".....", "#.##.", "..##."), SQUARES_COUNT: 2 },
        { MAP: ("#.#.#", ".....", "#.#.#", ".....", "#.#.#"), SQUARES_COUNT: 5 },
        { MAP: ("#####", "#####", "#####", "#####", "#####"), SQUARES_COUNT: 30 }
    )

    TEST_MAPS = (
        { MAP: ("#...#", ".....", ".....", ".....", "#...#"), SQUARES_COUNT: 1 },
        { MAP: (".#...", "....#", ".....", "#....", "...#."), SQUARES_COUNT: 1 },
        { MAP: ("..#..", ".....", "#...#", ".....", "..#.."), SQUARES_COUNT: 1 },
        { MAP: ("....#..", ".......", "#......", ".......", "......#", ".......", "..#...."), SQUARES_COUNT: 1 },
        { MAP: ("#..#..#", ".......", ".......", "#..#..#", ".......", ".......", "#..#..#"), SQUARES_COUNT: 6 },
        { MAP: ("..#....", "....#..", ".#....#", "...#...", "#....#.", "..#....", "....#.."), SQUARES_COUNT: 6 },
        { MAP: ("#.###", ".##.#", "##.##", ".#.#.", ".##.#"), SQUARES_COUNT: 5 },
        { MAP: ("#######", "#######", "#######", "#######", "#######", "#######", "#######"), SQUARES_COUNT: 196 }
    )

########################################################################################################################

    def test_forest_part_1(self) -> None:
        """
        Search test forest maps from part 1 for grid-aligned squares and test their count.
        """

        for entry in self.TEST_MAPS_GRID_ALIGNED:
            forest_map = entry[self.MAP]
            expected_squares_count = entry[self.SQUARES_COUNT]
            forest = Forest(forest_map)
            forest.search_grid_aligned_squares()
            self.assertEqual(expected_squares_count, forest.grid_aligned_squares_count)

########################################################################################################################

    def test_forest_part_2(self) -> None:
        """
        Search test forest maps from part 2 for all squares and test their count.
        """

        for entry in self.TEST_MAPS:
            forest_map = entry[self.MAP]
            expected_squares_count = entry[self.SQUARES_COUNT]
            forest = Forest(forest_map)
            forest.search_all_squares()
            self.assertEqual(expected_squares_count, forest.all_squares_count)

########################################################################################################################

if __name__ == '__main__':
    main()

########################################################################################################################
