__author__ = "Tofu-Gang"
__email__ = "tofugangsw@gmail.com"

from unittest import TestCase, main
from robot import Robot


########################################################################################################################

class TestDay01(TestCase):
    PROGRAM = "PROGRAM"
    TOTAL_DISTANCE = "TOTAL_DISTANCE"

    TEST_PROGRAMS_PART_1 = [
        {PROGRAM: "obbvb", TOTAL_DISTANCE: 16},
        {PROGRAM: "roygbv", TOTAL_DISTANCE: 11},
        {PROGRAM: "vbgyor", TOTAL_DISTANCE: 30},
        {PROGRAM: "vvvvvv", TOTAL_DISTANCE: 35}
    ]

    TEST_PROGRAMS_PART_2 = [
        {PROGRAM: "rybryb", TOTAL_DISTANCE: 32},
        {PROGRAM: "vrvbvg", TOTAL_DISTANCE: 33},
        {PROGRAM: "groovyyoyo", TOTAL_DISTANCE: 55},
        {PROGRAM: "roygbvroygbvroygbv", TOTAL_DISTANCE: 103}
    ]

########################################################################################################################

    def test_robot_part_1(self) -> None:
        """
        Run test programs from part 1 on robot and compare expected total distance with actual distance the robot took.
        """

        for test_program in self.TEST_PROGRAMS_PART_1:
            robot = Robot(test_program[self.PROGRAM])
            robot.run_program()
            self.assertEqual(robot.total_distance, test_program[self.TOTAL_DISTANCE])

########################################################################################################################

    def test_robot_part_2(self) -> None:
        """
        Run test programs from part 2 on robot and compare expected total distance with actual distance the robot took.
        """

        for test_program in self.TEST_PROGRAMS_PART_2:
            robot = Robot(test_program[self.PROGRAM])
            robot.run_program(optimize_for_longest_distance=True)
            self.assertEqual(robot.total_distance, test_program[self.TOTAL_DISTANCE])

########################################################################################################################

if __name__ == '__main__':
    main()

########################################################################################################################
