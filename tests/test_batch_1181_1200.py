import random
import threading
import unittest
from tests.helpers import load_solution


class Batch1181To1200Tests(unittest.TestCase):
    def test_1184(self):
        f=load_solution(1184)().distanceBetweenBusStops
        self.assertEqual([f([1,2,3,4],0,x) for x in range(4)],[0,1,3,4])
        self.assertEqual(f([1,2,3,4],3,0),4)

    def test_1185(self):
        f=load_solution(1185)().dayOfTheWeek
        self.assertEqual(f(31,8,2019),"Saturday")
        self.assertEqual(f(18,7,1999),"Sunday")
        self.assertEqual(f(29,2,2000),"Tuesday")

    def test_1186(self):
        f=load_solution(1186)().maximumSum
        self.assertEqual(f([1,-2,0,3]),4)
        self.assertEqual(f([1,-2,-2,3]),3)
        self.assertEqual(f([-1]*10),-1)
        self.assertEqual(f([1]*100000),100000)

    def test_1187(self):
        f=load_solution(1187)().makeArrayIncreasing
        self.assertEqual(f([1,5,3,6,7],[1,3,2,4]),1)
        self.assertEqual(f([1,5,3,6,7],[4,3,1]),2)
        self.assertEqual(f([1,5,3,6,7],[1,6,3,3]),-1)
        self.assertEqual(f(list(range(2000)),[1]),0)

    def test_1189(self):
        f=load_solution(1189)().maxNumberOfBalloons
        self.assertEqual(f("nlaebolko"),1)
        self.assertEqual(f("loonbalxballpoon"),2)
        self.assertEqual(f("leetcode"),0)

    def test_1190(self):
        f=load_solution(1190)().reverseParentheses
        self.assertEqual(f("(abcd)"),"dcba")
        self.assertEqual(f("(u(love)i)"),"iloveu")
        self.assertEqual(f("(ed(et(oc))el)"),"leetcode")
        self.assertEqual(f("("*999+"ab"+")"*999),"ba")

    def test_1191(self):
        f=load_solution(1191)().kConcatenationMaxSum
        self.assertEqual(f([1,2],3),9)
        self.assertEqual(f([1,-2,1],5),2)
        self.assertEqual(f([-1,-2],7),0)
        self.assertEqual(f([10000]*100000,100000),10**14%(10**9+7))

    def test_1192(self):
        f=load_solution(1192)().criticalConnections
        self.assertEqual({frozenset(x) for x in f(4,[[0,1],[1,2],[2,0],[1,3]])},{frozenset((1,3))})
        self.assertEqual(len(f(100000,[[i,i+1] for i in range(99999)])),99999)

    def test_1195(self):
        cls=load_solution(1195,"FizzBuzz")
        for n in [1,5,15,50]:
            f=cls(n);out=[]
            calls=[lambda:f.fizz(lambda:out.append("fizz")),lambda:f.buzz(lambda:out.append("buzz")),lambda:f.fizzbuzz(lambda:out.append("fizzbuzz")),lambda:f.number(out.append)]
            threads=[threading.Thread(target=c,daemon=True) for c in calls]
            for t in reversed(threads):t.start()
            for t in threads:t.join(2)
            self.assertFalse(any(t.is_alive() for t in threads))
            self.assertEqual(out,["fizzbuzz" if i%15==0 else "fizz" if i%3==0 else "buzz" if i%5==0 else i for i in range(1,n+1)])

    def test_1200(self):
        f=load_solution(1200)().minimumAbsDifference
        self.assertEqual(f([4,2,1,3]),[[1,2],[2,3],[3,4]])
        self.assertEqual(f([1,3,6,10,15]),[[1,3]])
        self.assertEqual(f([-5,5]),[[-5,5]])

    def test_randomized_array_dp(self):
        f=load_solution(1186)().maximumSum
        concat=load_solution(1191)().kConcatenationMaxSum
        rng=random.Random(1186)
        for _ in range(150):
            arr=[rng.randint(-4,4) for _ in range(rng.randint(1,8))]
            expected=max(sum(arr[i:j])-min(0,min(arr[i:j])) if j-i>1 else arr[i]
                         for i in range(len(arr)) for j in range(i+1,len(arr)+1))
            self.assertEqual(f(arr),expected)
            k=rng.randint(1,4);expanded=arr*k
            self.assertEqual(concat(arr,k),max(sum(expanded[i:j]) for i in range(len(expanded)+1) for j in range(i,len(expanded)+1)))

    def test_randomized_bridges(self):
        f=load_solution(1192)().criticalConnections;rng=random.Random(1192)
        for _ in range(80):
            n=rng.randint(2,9)
            edges={(i,i+1) for i in range(n-1)}
            for _ in range(n):
                a,b=sorted(rng.sample(range(n),2));edges.add((a,b))
            expected=set()
            for cut in edges:
                seen={0}
                while True:
                    prev=len(seen)
                    for a,b in edges-{cut}:
                        if a in seen or b in seen:seen.update((a,b))
                    if len(seen)==prev:break
                if len(seen)<n:expected.add(frozenset(cut))
            self.assertEqual({frozenset(x) for x in f(n,list(edges))},expected)
