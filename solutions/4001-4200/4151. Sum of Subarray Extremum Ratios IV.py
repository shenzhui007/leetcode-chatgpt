class Solution:
    def extremumRatioSum(self, nums: list[int]) -> int:
        n = len(nums)
        left = [-1] * n
        right = [n] * n
        stack = []
        for i, x in enumerate(nums):
            while stack and nums[stack[-1]] > x:
                right[stack.pop()] = i
            if stack:
                left[i] = stack[-1]
            stack.append(i)

        # Sparse table for constant-time range maxima.
        table = [nums]
        step = 1
        while 2 * step <= n:
            a = table[-1]
            table.append(list(map(max, a, a[step:])))
            step *= 2

        ans = 0
        for i, x in enumerate(nums):
            lo = left[i] + 1
            hi = right[i]
            width = hi - lo
            total = (i - lo + 1) * (hi - i)
            ans += total
            k = width.bit_length() - 1
            peak = max(table[k][lo], table[k][hi - (1 << k)])
            # Count one more point for every multiple reached by the maximum.
            l, r = i, i + 1
            for target in range(2 * x, peak + 1, x):
                # Extend the interval containing i with all values below target.
                for j in range(k, -1, -1):
                    size = 1 << j
                    if l - size >= lo and table[j][l - size] < target:
                        l -= size
                    if r + size <= hi and table[j][r] < target:
                        r += size
                ans += total - (i - l + 1) * (r - i)
        return ans
