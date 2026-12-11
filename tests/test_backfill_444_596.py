import unittest
from itertools import product
from tests.helpers import load_solution


class Backfill444To596Tests(unittest.TestCase):
    def test_466(self):
        f=load_solution(466)().getMaxRepetitions
        self.assertEqual(f("acb",4,"ab",2),2)
        self.assertEqual(f("acb",1,"acb",1),1)
        self.assertEqual(f("aaa",10**6,"a",2),1500000)
        self.assertEqual(f("ab",3,"z",1),0)

    def test_488(self):
        f=load_solution(488)().findMinStep
        self.assertEqual(f("WRRBBW","RB"),-1)
        self.assertEqual(f("WWRRBBWW","WRBRW"),2)
        self.assertEqual(f("G","GGGGG"),2)
        self.assertEqual(f("RRWWRRBBRR","WB"),2)

    def test_519(self):
        f=load_solution(519)(3,4)
        for _ in range(2):
            seen={tuple(f.flip()) for _ in range(12)}
            self.assertEqual(seen,set(product(range(3),range(4))))
            f.reset()

    def test_552(self):
        f=load_solution(552)().checkRecord
        self.assertEqual(f(2),8)
        self.assertEqual(f(1),3)
        self.assertEqual(f(10101),183236316)

    def test_564(self):
        f=load_solution(564)().nearestPalindromic
        self.assertEqual(f("123"),"121")
        self.assertEqual(f("1"),"0")
        self.assertEqual(f("1000"),"999")
        self.assertEqual(f("999"),"1001")
        for n in range(1,500):
            expected=next(min(x for x in (n-d,n+d) if x>=0 and str(x)==str(x)[::-1])
                          for d in range(1,100) if any(x>=0 and str(x)==str(x)[::-1] for x in (n-d,n+d)))
            self.assertEqual(f(str(n)),str(expected))

    def test_587(self):
        f=load_solution(587)().outerTrees
        self.assertCountEqual(f([[1,1],[2,2],[2,0],[2,4],[3,3],[4,2]]),[[1,1],[2,0],[4,2],[3,3],[2,4]])
        self.assertCountEqual(f([[1,2],[2,2],[4,2]]),[[1,2],[2,2],[4,2]])

    def test_591(self):
        f=load_solution(591)().isValid
        self.assertTrue(f("<DIV>This is the first line <![CDATA[<div>]]></DIV>"))
        self.assertFalse(f("<A>  <B> </A>   </B>"))
        self.assertFalse(f("<A></A><B></B>"))
        self.assertTrue(f("<A><![CDATA[</B>]]></A>"))
        self.assertFalse(f("<A><![CDATA[bad</A>"))
        self.assertFalse(f("text"))

    def test_592(self):
        f=load_solution(592)().fractionAddition
        self.assertEqual(f("-1/2+1/2"),"0/1")
        self.assertEqual(f("-1/2+1/2+1/3"),"1/3")
        self.assertEqual(f("1/3-1/2"),"-1/6")
