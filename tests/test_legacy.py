import unittest

from tests.helpers import linked_list, list_values, load_solution


class LegacySmokeTests(unittest.TestCase):
    def test_two_sum(self):
        self.assertEqual(load_solution(1)().twoSum([3, 3], 6), [0, 1])

    def test_add_two_numbers(self):
        result = load_solution(2)().addTwoNumbers(linked_list([9, 9]), linked_list([1]))
        self.assertEqual(list_values(result), [0, 0, 1])

    def test_reverse_k_group(self):
        head = linked_list([1, 2, 3, 4, 5])
        self.assertEqual(list_values(load_solution(25)().reverseKGroup(head, 2)), [2, 1, 4, 3, 5])

    def test_lru_cache(self):
        cache = load_solution(146, "LRUCache")(2)
        cache.put(1, 1)
        cache.put(2, 2)
        self.assertEqual(cache.get(1), 1)
        cache.put(3, 3)
        self.assertEqual(cache.get(2), -1)
        self.assertEqual(cache.get(3), 3)

    def test_champagne_tower(self):
        self.assertAlmostEqual(load_solution(799)().champagneTower(2, 1, 1), 0.5)


if __name__ == "__main__":
    unittest.main()
