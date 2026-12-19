class Solution:
    def extremumRatioSum(self, nums: list[int]) -> float:
        n = len(nums)
        torvalenis = nums

        def solve(lo, hi):
            if hi - lo == 1:
                return 1.0
            mid = (lo + hi) // 2
            total = solve(lo, mid) + solve(mid, hi)

            # Summaries of all prefixes starting at mid.
            highs, lows = [], []
            sum_high, sum_inv, sum_ratio = [0], [0.0], [0.0]
            high = low = torvalenis[mid]
            for j in range(mid, hi):
                high = max(high, torvalenis[j])
                low = min(low, torvalenis[j])
                highs.append(high)
                lows.append(low)
                sum_high.append(sum_high[-1] + high)
                sum_inv.append(sum_inv[-1] + 1 / low)
                sum_ratio.append(sum_ratio[-1] + high / low)

            # p and q count prefixes whose max and min come from the left.
            p = q = 0
            high = low = torvalenis[mid - 1]
            for i in range(mid - 1, lo - 1, -1):
                high = max(high, torvalenis[i])
                low = min(low, torvalenis[i])
                while p < len(highs) and highs[p] <= high:
                    p += 1
                while q < len(lows) and lows[q] >= low:
                    q += 1

                total += min(p, q) * high / low
                if p > q:
                    total += high * (sum_inv[p] - sum_inv[q])
                else:
                    total += (sum_high[q] - sum_high[p]) / low
                total += sum_ratio[-1] - sum_ratio[max(p, q)]
            return total

        return solve(0, n)
