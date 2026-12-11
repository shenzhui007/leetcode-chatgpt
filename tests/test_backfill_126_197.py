import unittest
from tests.helpers import load_solution


class Backfill126To197Tests(unittest.TestCase):
    def test_126(self):
        f=load_solution(126)().findLadders
        self.assertCountEqual(f("hit","cog",["hot","dot","dog","lot","log","cog"]),
                              [["hit","hot","dot","dog","cog"],["hit","hot","lot","log","cog"]])
        self.assertEqual(f("hit","cog",["hot","dot","dog","lot","log"]),[])
        self.assertEqual(f("a","c",["a","b","c"]),[["a","c"]])
        self.assertCountEqual(f("red","tax",["ted","tex","red","tax","tad","den","rex","pee"]),
                              [["red","ted","tad","tax"],["red","ted","tex","tax"],["red","rex","tex","tax"]])
