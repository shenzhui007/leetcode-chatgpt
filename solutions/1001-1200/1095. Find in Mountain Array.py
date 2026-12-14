class Solution:
    def findInMountainArray(self, target: int, mountain_arr: "MountainArray") -> int:
        cache = {}

        def get(i):
            if i not in cache:
                cache[i] = mountain_arr.get(i)
            return cache[i]

        left,right = 0,mountain_arr.length()-1
        while left < right:
            mid = (left+right)//2
            if get(mid) < get(mid+1):
                left = mid+1
            else:
                right = mid
        peak = left

        def search(left,right,ascending):
            while left <= right:
                mid = (left+right)//2
                value = get(mid)
                if value == target:
                    return mid
                if (value < target) == ascending:
                    left = mid+1
                else:
                    right = mid-1
            return -1

        result = search(0,peak,True)
        if result >= 0:
            return result
        return search(peak+1,mountain_arr.length()-1,False)
