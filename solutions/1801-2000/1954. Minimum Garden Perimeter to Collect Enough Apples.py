class Solution:
    def minimumPerimeter(self, neededApples: int) -> int:
        def apples(radius):
            return 2*radius*(radius+1)*(2*radius+1)
        low,high = 1,1
        while apples(high) < neededApples:
            high *= 2
        while low < high:
            middle = (low+high)//2
            if apples(middle) >= neededApples:
                high = middle
            else:
                low = middle+1
        return 8*low
