import random
import threading
import unittest
from tests.helpers import load_solution,TreeNode,tree_values


class Batch1101To1120Tests(unittest.TestCase):
    def run_threads(self, calls):
        errors=[]
        def run(f):
            try:
                f()
            except BaseException as exc:
                errors.append(exc)
        threads=[threading.Thread(target=run,args=(f,),daemon=True) for f in calls]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(2)
        self.assertFalse(any(t.is_alive() for t in threads),"Threads deadlocked")
        self.assertEqual(errors,[])

    def test_1103(self):
        f=load_solution(1103)().distributeCandies
        self.assertEqual(f(7,4),[1,2,3,1])
        self.assertEqual(f(10,3),[5,2,3])
        self.assertEqual(sum(f(10**9,1000)),10**9)

    def test_1104(self):
        f=load_solution(1104)().pathInZigZagTree
        self.assertEqual(f(14),[1,3,4,14])
        self.assertEqual(f(26),[1,2,6,10,26])
        self.assertEqual(f(1),[1])

    def test_1105(self):
        f=load_solution(1105)().minHeightShelves
        self.assertEqual(f([[1,1],[2,3],[2,3],[1,1],[1,1],[1,1],[1,2]],4),6)
        self.assertEqual(f([[1,3],[2,4],[3,2]],6),4)
        self.assertEqual(f([[1,10]]*1000,1000),10)

    def test_1106(self):
        f=load_solution(1106)().parseBoolExpr
        self.assertFalse(f("&(|(f))"))
        self.assertTrue(f("|(f,f,f,t)"))
        self.assertTrue(f("!(&(f,t))"))
        self.assertTrue(f("!(" * 6000 + "t"+")"*6000))

    def test_1108(self):
        f=load_solution(1108)().defangIPaddr
        self.assertEqual(f("1.1.1.1"),"1[.]1[.]1[.]1")
        self.assertEqual(f("255.100.50.0"),"255[.]100[.]50[.]0")

    def test_1109(self):
        f=load_solution(1109)().corpFlightBookings
        self.assertEqual(f([[1,2,10],[2,3,20],[2,5,25]],5),[10,55,45,25,25])
        self.assertEqual(f([[1,2,10],[2,2,15]],2),[10,25])
        self.assertEqual(f([[1,1,10000]],1),[10000])

    def test_1110(self):
        f=load_solution(1110)().delNodes
        root=TreeNode(1,TreeNode(2,TreeNode(4),TreeNode(5)),TreeNode(3,TreeNode(6),TreeNode(7)))
        actual={tree_values(t) for t in f(root,[3,5])}
        self.assertEqual(actual,{(1,(2,(4,None,None),None),None),(6,None,None),(7,None,None)})
        self.assertEqual(f(TreeNode(1),[1]),[])
        self.assertEqual(len(f(TreeNode(1,TreeNode(2),TreeNode(3)),[1])),2)

    def test_1111(self):
        f=load_solution(1111)().maxDepthAfterSplit
        for s in ["(()())","()(())()","("*5000+")"*5000]:
            assignment=f(s)
            depths=[0,0];peaks=[0,0];global_depth=maximum=0
            for ch,group in zip(s,assignment):
                delta=1 if ch=="(" else -1
                depths[group]+=delta
                global_depth+=delta
                maximum=max(maximum,global_depth)
                peaks[group]=max(peaks[group],depths[group])
                self.assertGreaterEqual(depths[group],0)
            self.assertEqual(depths,[0,0])
            self.assertEqual(max(peaks),(maximum+1)//2)

    def test_1114(self):
        cls=load_solution(1114,"Foo")
        for _ in range(10):
            f=cls();out=[]
            self.run_threads([lambda:f.third(lambda:out.append("third")),lambda:f.second(lambda:out.append("second")),lambda:f.first(lambda:out.append("first"))])
            self.assertEqual(out,["first","second","third"])

    def test_1115(self):
        f=load_solution(1115,"FooBar")(50)
        out=[]
        self.run_threads([lambda:f.bar(lambda:out.append("bar")),lambda:f.foo(lambda:out.append("foo"))])
        self.assertEqual(out,["foo","bar"]*50)

    def test_1116(self):
        for n in [1,2,5,100]:
            f=load_solution(1116,"ZeroEvenOdd")(n)
            out=[]
            self.run_threads([lambda:f.even(out.append),lambda:f.odd(out.append),lambda:f.zero(out.append)])
            self.assertEqual(out,[x for i in range(1,n+1) for x in (0,i)])

    def test_1117(self):
        cls=load_solution(1117,"H2O")
        rng=random.Random(1117)
        for _ in range(5):
            f=cls();out=[]
            inputs=list("HHO"*10);rng.shuffle(inputs)
            calls=[(lambda:f.hydrogen(lambda:out.append("H"))) if ch=="H" else (lambda:f.oxygen(lambda:out.append("O"))) for ch in inputs]
            self.run_threads(calls)
            self.assertEqual(len(out),30)
            self.assertTrue(all(sorted(out[i:i+3])==["H","H","O"] for i in range(0,30,3)))
