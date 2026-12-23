class Solution(object):
    def climbStairs(self, n):
        memo = {}

        def dp(k):
            if k <= 2:
                return k
            if k not in memo:
                memo[k] = dp(k - 1) + dp(k - 2)
            return memo[k]

        return dp(n)