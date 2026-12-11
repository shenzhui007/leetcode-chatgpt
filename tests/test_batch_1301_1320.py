import random
import unittest
from tests.helpers import load_solution,TreeNode


class Batch1301To1320Tests(unittest.TestCase):
    def test_1301(self):
        f=load_solution(1301)().pathsWithMaxScore
        self.assertEqual(f(["E23","2X2","12S"]),[7,1])
        self.assertEqual(f(["E12","1X1","21S"]),[4,2])
        self.assertEqual(f(["E11","XXX","11S"]),[0,0])

    def test_1302(self):
        f=load_solution(1302)().deepestLeavesSum
        self.assertEqual(f(TreeNode(1,TreeNode(2,TreeNode(4)),TreeNode(3,None,TreeNode(5)))),9)
        self.assertEqual(f(TreeNode(1)),1)

    def test_1304(self):
        f=load_solution(1304)().sumZero
        for n in [1,2,5,1000]:
            result=f(n)
            self.assertEqual(len(set(result)),n)
            self.assertEqual(sum(result),0)

    def test_1305(self):
        f=load_solution(1305)().getAllElements
        self.assertEqual(f(TreeNode(2,TreeNode(1),TreeNode(4)),TreeNode(1,TreeNode(0),TreeNode(3))),[0,1,1,2,3,4])
        self.assertEqual(f(None,TreeNode(5)),[5])

    def test_1306(self):
        f=load_solution(1306)().canReach
        self.assertTrue(f([4,2,3,0,3,1,2],5))
        self.assertFalse(f([3,0,2,1,2],2))

    def test_1307(self):
        f=load_solution(1307)().isSolvable
        self.assertTrue(f(["SEND","MORE"],"MONEY"))
        self.assertTrue(f(["SIX","SEVEN","SEVEN"],"TWENTY"))
        self.assertFalse(f(["LEET","CODE"],"POINT"))
        self.assertFalse(f(["AB","C"],"D"))
        self.assertTrue(f(["A","A"],"A"))

    def test_1309(self):
        f=load_solution(1309)().freqAlphabets
        self.assertEqual(f("10#11#12"),"jkab")
        self.assertEqual(f("1326#"),"acz")

    def test_1310(self):
        f=load_solution(1310)().xorQueries
        self.assertEqual(f([1,3,4,8],[[0,1],[1,2],[0,3],[3,3]]),[2,7,14,8])

    def test_1311(self):
        f=load_solution(1311)().watchedVideosByFriends
        videos=[["A","B"],["C"],["B","C"],["D"]]
        friends=[[1,2],[0,3],[0,3],[1,2]]
        self.assertEqual(f(videos,friends,0,1),["B","C"])
        self.assertEqual(f(videos,friends,0,2),["D"])

    def test_1312(self):
        f=load_solution(1312)().minInsertions
        self.assertEqual(f("zzazz"),0)
        self.assertEqual(f("mbadm"),2)
        self.assertEqual(f("leetcode"),5)

    def test_1313(self):
        f=load_solution(1313)().decompressRLElist
        self.assertEqual(f([1,2,3,4]),[2,4,4,4])

    def test_1314(self):
        f=load_solution(1314)().matrixBlockSum
        self.assertEqual(f([[1,2,3],[4,5,6],[7,8,9]],1),[[12,21,16],[27,45,33],[24,39,28]])
        self.assertEqual(f([[1,2],[3,4]],99),[[10,10],[10,10]])

    def test_1315(self):
        f=load_solution(1315)().sumEvenGrandparent
        self.assertEqual(f(TreeNode(2,TreeNode(3,TreeNode(4),TreeNode(5)))),9)
        self.assertEqual(f(TreeNode(1)),0)

    def test_1316(self):
        f=load_solution(1316)().distinctEchoSubstrings
        self.assertEqual(f("abcabcabc"),3)
        self.assertEqual(f("leetcodeleetcode"),2)
        self.assertEqual(f("a"*2000),1000)
        rng=random.Random(1316)
        for _ in range(100):
            s="".join(rng.choices("abc",k=rng.randint(1,20)))
            self.assertEqual(f(s),len({s[i:i+k] for k in range(1,len(s)//2+1) for i in range(len(s)-2*k+1) if s[i:i+k]==s[i+k:i+2*k]}))

    def test_1317(self):
        f=load_solution(1317)().getNoZeroIntegers
        for n in [2,11,1000,10000]:
            a,b=f(n)
            self.assertEqual(a+b,n)
            self.assertTrue(a>0 and b>0 and "0" not in str(a)+str(b))

    def test_1318(self):
        f=load_solution(1318)().minFlips
        self.assertEqual(f(2,6,5),3)
        self.assertEqual(f(4,2,7),1)
        self.assertEqual(f(1,2,3),0)

    def test_1319(self):
        f=load_solution(1319)().makeConnected
        self.assertEqual(f(4,[[0,1],[0,2],[1,2]]),1)
        self.assertEqual(f(6,[[0,1],[0,2],[0,3],[1,2]]),-1)
        self.assertEqual(f(1,[]),0)

    def test_1320(self):
        f=load_solution(1320)().minimumDistance
        self.assertEqual(f("CAKE"),3)
        self.assertEqual(f("HAPPY"),6)
        self.assertEqual(f("AAAA"),0)
        self.assertEqual(f("AZAZ"),0)
