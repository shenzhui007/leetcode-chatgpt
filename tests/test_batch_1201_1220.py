from collections import Counter
import random
import unittest
from tests.helpers import load_solution


class Batch1201To1220Tests(unittest.TestCase):
    def test_1201(self):
        f=load_solution(1201)().nthUglyNumber
        self.assertEqual(f(3,2,3,5),4)
        self.assertEqual(f(4,2,3,4),6)
        self.assertEqual(f(5,2,11,13),10)
        self.assertEqual(f(10**9,2,3,5),1363636364)

    def test_1202(self):
        f=load_solution(1202)().smallestStringWithSwaps
        self.assertEqual(f("dcab",[[0,3],[1,2]]),"bacd")
        self.assertEqual(f("dcab",[[0,3],[1,2],[0,2]]),"abcd")
        self.assertEqual(f("cba",[[0,1],[1,2]]),"abc")
        self.assertEqual(f("cba",[]),"cba")

    def test_1203(self):
        f=load_solution(1203)().sortItems
        group=[-1,-1,1,0,0,1,0,-1]
        before=[[],[6],[5],[6],[3,6],[],[],[]]
        result=f(8,2,group,before)
        self.assertEqual(set(result),set(range(8)))
        pos={v:i for i,v in enumerate(result)}
        self.assertTrue(all(pos[j]<pos[i] for i,deps in enumerate(before) for j in deps))
        for g in [0,1]:
            positions=sorted(pos[i] for i,x in enumerate(group) if x==g)
            self.assertEqual(positions,list(range(positions[0],positions[-1]+1)))
        self.assertEqual(f(8,2,group,[[],[6],[5],[6],[3],[],[4],[]]),[])
        self.assertEqual(f(2,2,[0,1],[[1],[0]]),[])

    def test_1206(self):
        cls=load_solution(1206,"Skiplist")
        s=cls()
        for x in [1,2,3,3]:s.add(x)
        self.assertFalse(s.search(0))
        self.assertTrue(s.search(3))
        self.assertTrue(s.erase(3))
        self.assertTrue(s.search(3))
        self.assertTrue(s.erase(3))
        self.assertFalse(s.search(3))
        rng=random.Random(1206);s=cls();reference=Counter()
        for _ in range(5000):
            value=rng.randrange(100);op=rng.randrange(3)
            if op==0:
                s.add(value);reference[value]+=1
            elif op==1:
                self.assertEqual(s.search(value),reference[value]>0)
            else:
                self.assertEqual(s.erase(value),reference[value]>0)
                if reference[value]:reference[value]-=1

    def test_1207(self):
        f=load_solution(1207)().uniqueOccurrences
        self.assertTrue(f([1,2,2,1,1,3]))
        self.assertFalse(f([1,2]))
        self.assertTrue(f([-3,0,1,-3,1,1,1,-3,10,0]))

    def test_1208(self):
        f=load_solution(1208)().equalSubstring
        self.assertEqual(f("abcd","bcdf",3),3)
        self.assertEqual(f("abcd","cdef",3),1)
        self.assertEqual(f("abcd","acde",0),1)
        self.assertEqual(f("a","z",0),0)

    def test_1209(self):
        f=load_solution(1209)().removeDuplicates
        self.assertEqual(f("abcd",2),"abcd")
        self.assertEqual(f("deeedbbcccbdaa",3),"aa")
        self.assertEqual(f("pbbcggttciiippooaais",2),"ps")
        self.assertEqual(f("a"*100000,10000),"")

    def test_1210(self):
        f=load_solution(1210)().minimumMoves
        self.assertEqual(f([[0,0,0,0,0,1],[1,1,0,0,1,0],[0,0,0,0,1,1],[0,0,1,0,1,0],[0,1,1,0,0,0],[0,1,1,0,0,0]]),11)
        self.assertEqual(f([[0,0],[0,0]]),1)
        self.assertEqual(f([[0,0],[1,0]]),-1)
        self.assertEqual(f([[0]*100 for _ in range(100)]),197)

    def test_1217(self):
        f=load_solution(1217)().minCostToMoveChips
        self.assertEqual(f([1,2,3]),1)
        self.assertEqual(f([2,2,2,3,3]),2)
        self.assertEqual(f([1,3,5]),0)

    def test_1218(self):
        f=load_solution(1218)().longestSubsequence
        self.assertEqual(f([1,2,3,4],1),4)
        self.assertEqual(f([1,3,5,7],1),1)
        self.assertEqual(f([1,5,7,8,5,3,4,2,1],-2),4)
        self.assertEqual(f([5]*100000,0),100000)

    def test_1219(self):
        f=load_solution(1219)().getMaximumGold
        grid=[[0,6,0],[5,8,7],[0,9,0]]
        self.assertEqual(f(grid),24)
        self.assertEqual(grid,[[0,6,0],[5,8,7],[0,9,0]])
        self.assertEqual(f([[1,0,7],[2,0,6],[3,4,5],[0,3,0],[9,0,20]]),28)
        self.assertEqual(f([[0]]),0)

    def test_1220(self):
        f=load_solution(1220)().countVowelPermutation
        self.assertEqual([f(n) for n in [1,2,5]],[5,10,68])
        transitions={"a":"e","e":"ai","i":"aeou","o":"iu","u":"a"}
        counts={ch:1 for ch in transitions}
        for n in range(1,20):
            self.assertEqual(f(n),sum(counts.values())%(10**9+7))
            nxt=Counter()
            for a,b in transitions.items():
                for c in b:nxt[c]+=counts[a]
            counts=nxt
