class Solution:
    def solve(self, s, i, dp):
        if i == len(s):
            return 1

        if s[i] == '0':
            return 0

        if dp[i] != -1:
            return dp[i]

        one = self.solve(s, i + 1, dp)
        two = 0
        if i + 1 < len(s) and int(s[i:i+2]) <= 26:
            two = self.solve(s, i + 2, dp)
        dp[i] = one + two
        return dp[i]

    def numDecodings(self, s: str) -> int:
        dp = [-1] * len(s)
        return self.solve(s, 0, dp)