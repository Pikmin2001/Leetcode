class Solution:
    def climbStairs(self, n: int) -> int:
        #[1, 1, 1, 1] n = 2 
        #[0, 1, 2, 3] 
        dp = [0] * (n+2)
        dp[n], dp[n+1] = 1, 1
        one, two = 1, 1
        for i in range(n-1, -1, -1):
            tmp = dp[i]
            dp[i] = dp[i+1] + dp[i+2]
            one = tmp
        return dp[i+1]
            