import random
import unittest
from collections import Counter
from tests.helpers import load_solution


class Backfill298To439Tests(unittest.TestCase):
    def test_355(self):
        f=load_solution(355,"Twitter")()
        f.postTweet(1,5)
        self.assertEqual(f.getNewsFeed(1),[5])
        f.follow(1,2)
        f.postTweet(2,6)
        self.assertEqual(f.getNewsFeed(1),[6,5])
        f.unfollow(1,2)
        self.assertEqual(f.getNewsFeed(1),[5])
        for i in range(10,25):
            f.postTweet(1,i)
        self.assertEqual(f.getNewsFeed(1),list(range(24,14,-1)))

    def test_420(self):
        f=load_solution(420)().strongPasswordChecker
        self.assertEqual(f("a"),5)
        self.assertEqual(f("aA1"),3)
        self.assertEqual(f("1337C0d3"),0)
        self.assertEqual(f("aaa111"),2)
        self.assertEqual(f("a"*21),7)
        self.assertEqual(f("ABABABABABABABABABAB1"),2)

    def test_432(self):
        f=load_solution(432,"AllOne")()
        state=Counter()
        rng=random.Random(432)
        self.assertEqual(f.getMaxKey(),"")
        for _ in range(3000):
            key=rng.choice("abcdef")
            if state[key] and rng.randrange(2):
                f.dec(key)
                state[key]-=1
                if not state[key]:
                    del state[key]
            else:
                f.inc(key)
                state[key]+=1
            if state:
                self.assertEqual(state[f.getMaxKey()],max(state.values()))
                self.assertEqual(state[f.getMinKey()],min(state.values()))
            else:
                self.assertEqual(f.getMinKey(),"")
