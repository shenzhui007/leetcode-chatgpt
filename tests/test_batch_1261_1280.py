import random
import unittest
from itertools import product
from tests.helpers import load_solution,TreeNode


class Batch1261To1280Tests(unittest.TestCase):
    def test_1261(self):
        root=TreeNode(-1,None,TreeNode(-1,TreeNode(-1)))
        f=load_solution(1261,"FindElements")(root)
        self.assertEqual((root.val,root.right.val,root.right.left.val),(0,2,5))
        self.assertTrue(f.find(5))
        self.assertFalse(f.find(1))

    def test_1262(self):
        f=load_solution(1262)().maxSumDivThree
        self.assertEqual(f([3,6,5,1,8]),18)
        self.assertEqual(f([4]),0)
        self.assertEqual(f([1,2,3,4,4]),12)
        rng=random.Random(1262)
        for _ in range(100):
            a=[rng.randint(1,20) for _ in range(rng.randint(1,8))]
            totals=[sum(v*b for v,b in zip(a,bits)) for bits in product((0,1),repeat=len(a))]
            self.assertEqual(f(a),max(x for x in totals if x%3==0))

    def test_1263(self):
        f=load_solution(1263)().minPushBox
        self.assertEqual(f([list(row) for row in ["######","#T####","#..B.#","#.##.#","#...S#","######"]]),3)
        self.assertEqual(f([list(row) for row in ["######","#T####","#..B.#","####.#","#...S#","######"]]),-1)
        self.assertEqual(f([list(row) for row in ["SBT"]]),1)

    def test_1266(self):
        f=load_solution(1266)().minTimeToVisitAllPoints
        self.assertEqual(f([[1,1],[3,4],[-1,0]]),7)
        self.assertEqual(f([[3,2],[-2,2]]),5)
        self.assertEqual(f([[0,0]]),0)

    def test_1267(self):
        f=load_solution(1267)().countServers
        self.assertEqual(f([[1,0],[0,1]]),0)
        self.assertEqual(f([[1,0],[1,1]]),3)
        self.assertEqual(f([[1]*250 for _ in range(250)]),62500)

    def test_1268(self):
        f=load_solution(1268)().suggestedProducts
        self.assertEqual(f(["mobile","mouse","moneypot","monitor","mousepad"],"mouse"),[["mobile","moneypot","monitor"],["mobile","moneypot","monitor"],["mouse","mousepad"],["mouse","mousepad"],["mouse","mousepad"]])
        self.assertEqual(f(["a"],"xyz"),[[],[],[]])

    def test_1269(self):
        f=load_solution(1269)().numWays
        self.assertEqual(f(3,2),4)
        self.assertEqual(f(2,4),2)
        self.assertEqual(f(4,2),8)
        self.assertEqual(f(500,1),1)

    def test_1275(self):
        f=load_solution(1275)().tictactoe
        self.assertEqual(f([[0,0],[2,0],[1,1],[2,1],[2,2]]),"A")
        self.assertEqual(f([[0,0],[1,1],[0,1],[0,2],[1,0],[2,0]]),"B")
        self.assertEqual(f([[0,0]]),"Pending")

    def test_1276(self):
        f=load_solution(1276)().numOfBurgers
        self.assertEqual(f(16,7),[1,6])
        self.assertEqual(f(17,4),[])
        self.assertEqual(f(0,0),[0,0])

    def test_1277(self):
        f=load_solution(1277)().countSquares
        self.assertEqual(f([[0,1,1,1],[1,1,1,1],[0,1,1,1]]),15)
        self.assertEqual(f([[1]*300 for _ in range(300)]),sum(i*i for i in range(1,301)))

    def test_1278(self):
        f=load_solution(1278)().palindromePartition
        self.assertEqual(f("abc",2),1)
        self.assertEqual(f("aabbc",3),0)
        self.assertEqual(f("leetcode",8),0)
        self.assertEqual(f("abcd",1),2)
