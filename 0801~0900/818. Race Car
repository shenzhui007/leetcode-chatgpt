class Solution:
    def racecar(self, target: int) -> int:
        dp = [0] * (target + 1)
        for distance in range(1, target + 1):
            steps = distance.bit_length()
            full = (1 << steps) - 1
            if full == distance:
                dp[distance] = steps
                continue

            # Overshoot, reverse, and cover the shorter remaining distance.
            best = steps + 1 + dp[full - distance]
            # Alternatively, reverse just before the target, accelerate
            # backwards for a while, reverse again, and solve the rest.
            forward = (1 << (steps - 1)) - 1
            for back in range(steps - 1):
                remaining = distance - forward + (1 << back) - 1
                best = min(best, steps + back + 1 + dp[remaining])
            dp[distance] = best
        return dp[target]
