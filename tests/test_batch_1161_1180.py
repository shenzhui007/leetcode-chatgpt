import random
import unittest
from collections import Counter
from itertools import product
from tests.helpers import TreeNode,linked_list,list_values,load_solution


class Batch1161To1180Tests(unittest.TestCase):
    def test_1161(self):
        f=load_solution(1161)().maxLevelSum
        self.assertEqual(f(TreeNode(1,TreeNode(7,TreeNode(7),TreeNode(-8)),TreeNode(0))),2)
        self.assertEqual(f(TreeNode(-1,TreeNode(-1))),1)
        self.assertEqual(f(TreeNode(-10,TreeNode(-1))),2)

    def test_1162(self):
        f=load_solution(1162)().maxDistance
        self.assertEqual(f([[1,0,1],[0,0,0],[1,0,1]]),2)
        self.assertEqual(f([[1,0,0],[0,0,0],[0,0,0]]),4)
        self.assertEqual(f([[0]]),-1)
        self.assertEqual(f([[1]]),-1)

    def test_1163(self):
        f=load_solution(1163)().lastSubstring
        self.assertEqual(f("abab"),"bab")
        self.assertEqual(f("leetcode"),"tcode")
        self.assertEqual(f("z"*400000),"z"*400000)
        for n in range(1,9):
            for chars in product("abc",repeat=n):
                s="".join(chars)
                self.assertEqual(f(s),max(s[i:] for i in range(n)))

    def test_1169(self):
        f=load_solution(1169)().invalidTransactions
        inp=["alice,20,800,mtv","alice,50,100,beijing"]
        self.assertCountEqual(f(inp),inp)
        self.assertEqual(f(["alice,20,800,mtv","alice,50,1200,mtv"]),["alice,50,1200,mtv"])
        inp=["a,10,1,x","a,10,1,x","a,70,1,y"]
        self.assertCountEqual(f(inp),inp)
        self.assertEqual(f(["a,10,1,x","a,71,1,y"]),[])

    def test_1170(self):
        f=load_solution(1170)().numSmallerByFrequency
        self.assertEqual(f(["cbd"],["zaaaz"]),[1])
        self.assertEqual(f(["bbb","cc"],["a","aa","aaa","aaaa"]),[1,2])
        self.assertEqual(f(["a"*10],["a"*10]),[0])

    def test_1171(self):
        f=load_solution(1171)().removeZeroSumSublists
        self.assertEqual(list_values(f(linked_list([1,2,-3,3,1]))),[3,1])
        self.assertEqual(list_values(f(linked_list([1,2,3,-3,4]))),[1,2,4])
        self.assertEqual(list_values(f(linked_list([1,2,3,-3,-2]))),[1])
        self.assertIsNone(f(linked_list([0,0,0])))

    def test_1172(self):
        f=load_solution(1172,"DinnerPlates")(2)
        for value in range(1,6):f.push(value)
        self.assertEqual(f.popAtStack(0),2)
        f.push(20);f.push(21)
        self.assertEqual(f.popAtStack(0),20);self.assertEqual(f.popAtStack(2),21)
        self.assertEqual([f.pop() for _ in range(5)],[5,4,3,1,-1])

    def test_1175(self):
        f=load_solution(1175)().numPrimeArrangements
        self.assertEqual(f(5),12)
        self.assertEqual(f(100),682289015)
        self.assertEqual(f(1),1)

    def test_1177(self):
        f=load_solution(1177)().canMakePaliQueries
        self.assertEqual(f("abcda",[[3,3,0],[1,2,0],[0,3,1],[0,3,2],[0,4,1]]),[True,False,False,True,True])
        self.assertEqual(f("a"*100000,[[0,99999,0]]),[True])

    def test_1178(self):
        f=load_solution(1178)().findNumOfValidWords
        self.assertEqual(f(["aaaa","asas","able","ability","actt","actor","access"],["aboveyz","abrodyz","abslute","absoryz","actresz","gaswxyz"]),[1,1,3,2,4,0])
        self.assertEqual(f(["apple","pleas","please"],["aelwxyz","aelpxyz","aelpsxy","saelpxy","xaelpsy"]),[0,1,3,2,0])

    def test_randomized_dinner_stacks(self):
        cls=load_solution(1172,"DinnerPlates");rng=random.Random(1172)
        for cap in [1,2,3,10]:
            f=cls(cap);stacks=[]
            for i in range(2000):
                op=rng.randrange(3)
                if op==0:
                    f.push(i)
                    j=next((j for j,s in enumerate(stacks) if len(s)<cap),len(stacks))
                    if j==len(stacks):stacks.append([])
                    stacks[j].append(i)
                elif op==1:
                    j=rng.randrange(len(stacks)+2)
                    self.assertEqual(f.popAtStack(j),stacks[j].pop() if j<len(stacks) and stacks[j] else -1)
                else:
                    j=next((j for j in range(len(stacks)-1,-1,-1) if stacks[j]),None)
                    self.assertEqual(f.pop(),stacks[j].pop() if j is not None else -1)

    def test_randomized_puzzles(self):
        f=load_solution(1178)().findNumOfValidWords;rng=random.Random(1178)
        letters="abcdefghijk"
        words=["".join(rng.choices(letters,k=rng.randint(4,12))) for _ in range(150)]
        puzzles=["".join(rng.sample(letters,7)) for _ in range(100)]
        self.assertEqual(f(words,puzzles),[sum(p[0] in w and set(w)<=set(p) for w in words) for p in puzzles])
