__author__ = "Tofu-Gang"
__email__ = "tofugangsw@gmail.com"

from unittest import TestCase, main
from puzzle import _get_sorted_ids, _get_three_most_common_ids, _get_three_least_common_ids, _product


########################################################################################################################

class TestDay01(TestCase):
    TEST_IDS = (57, 57, 55, 57, 76, 78, 57, 45, 43, 78, 43, 76, 43, 78, 57, 45, 57, 76, 43, 43, 76)

########################################################################################################################

    def test_get_sorted_ids(self) -> None:
        """
        Test ids sorted by their count in ascending order should be tuple of ints: (55, 45, 78, 76, 43, 57).
        """

        sorted_ids = _get_sorted_ids(self.TEST_IDS)
        self.assertEqual(sorted_ids, (55, 45, 78, 76, 43, 57))

########################################################################################################################

    def test_get_three_most_common_ids(self) -> None:
        """
        The three most common test ids should be ints of 57, 43, and 76.
        Multiplying them together should be int of 186276.
        """

        three_most_common_ids = _get_three_most_common_ids(self.TEST_IDS)
        self.assertTrue(three_most_common_ids, 57)
        self.assertTrue(three_most_common_ids, 43)
        self.assertTrue(three_most_common_ids, 76)
        product = _product(_get_three_most_common_ids(self.TEST_IDS))
        self.assertEqual(product, 186276)

########################################################################################################################

    def test_get_three_least_common_ids(self) -> None:
        """
        The three least common ids should be ints of 55, 45, and 78.
        Multiplying them together should be int of 193050.
        """

        three_least_common_ids = _get_three_least_common_ids(self.TEST_IDS)
        self.assertTrue(three_least_common_ids, 55)
        self.assertTrue(three_least_common_ids, 45)
        self.assertTrue(three_least_common_ids, 78)
        product = _product(_get_three_least_common_ids(self.TEST_IDS))
        self.assertEqual(product, 193050)

########################################################################################################################

if __name__ == '__main__':
    main()

########################################################################################################################
