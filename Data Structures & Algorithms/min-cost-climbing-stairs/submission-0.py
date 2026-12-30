class Solution:
    def solve(self, nums, index, dp):
        if index == 0:
            return nums[0]
        if index < 0:
            return 0
        if dp[index] != -1:
            return dp[index]
        o1 = nums[index] + self.solve(nums,index-1,dp)
        o2 = nums[index] + self.solve(nums,index-2,dp)
        dp[index] = min(o1,o2)
        return dp[index]
        
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        dp = [-1] * n
        a = self.solve(cost,n-1,dp)
        dp = [-1] * n
        b = self.solve(cost,n-2,dp)
        return min(a,b)