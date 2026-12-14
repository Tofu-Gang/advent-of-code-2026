__author__ = "Jakub Franěk"
__email__ = "tofugangsw@gmail.com"

"""
Robot implementation for day 02 puzzles.
"""

from operator import itemgetter


########################################################################################################################

class Robot:

    def __init__(self, program: str):
        """
        There is a set of colored waypoints: red, orange, yellow, green, blue and violet. The robot operates on
        a program consisting of those colors (r, o, y, g, b and v) (the only param). The waypoints are sorted in this
        order and chained, so the robot can move between them for however many instructions.

        The robot always starts on 'r' waypoint with zero distance moved.

        :param program: robot program
        """

        self._colors = "roygbv"
        self._waypoints = "roygbvroygbv"
        self._program = program
        self._position = 0
        self._distance = 0

########################################################################################################################

    @property
    def total_distance(self) -> int:
        """
        :return: total distance the robot moved as int
        """

        return self._distance

########################################################################################################################

    def _get_longest_possible_distance(self) -> str:
        """
        :return: the waypoint color (as string) which would cause the robot to move the furthest, were it the next
        instruction
        """

        # create a dict of all colors which instructions are still present in the program as keys and the distance the
        # robot would move if this was the next program instruction. Then, it is sorted in descending order by the
        # distance, so the first key is the instruction which causes the robot to move the furthest.
        distances = dict(reversed(sorted({
            color: self._get_distance(color) for color in self._colors if color in self._program
        }.items(), key=itemgetter(1))))

        return tuple(distances.keys())[0]

########################################################################################################################

    def _get_distance(self, instruction: str) -> int:
        """
        :param instruction: waypoint color as program instruction (string)
        :return: the distance (as int) the robot would move by executing the instruction
        """

        return self._waypoints[self._position + 1:].index(instruction) + 1

########################################################################################################################

    def _execute_instruction(self, optimize_for_longest_distance=False) -> None:
        """
        Execute the next instruction in the program:
        Move the robot, account for the distance it made and pop the instruction from the program.

        :param optimize_for_longest_distance: True for puzzle 2, False for puzzle 1
        """

        if optimize_for_longest_distance:
            # pick the instruction that causes the robot to move the furthest for execution
            instruction = self._get_longest_possible_distance()
        else:
            # pick the next instruction in the program for execution
            instruction = self._program[0]

        step = self._get_distance(instruction)
        self._distance += step
        self._position += step
        self._position %= 6

        # pop the instruction from the program
        temp = list(self._program)
        del temp[self._program.index(instruction)]
        self._program = "".join(temp)

########################################################################################################################

    def run_program(self, optimize_for_longest_distance=False) -> None:
        """
        Run the full program.

        :param optimize_for_longest_distance: True for puzzle 2, False for puzzle 1
        """

        while len(self._program) > 0:
            self._execute_instruction(optimize_for_longest_distance)

########################################################################################################################
