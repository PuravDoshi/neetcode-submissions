class Solution:
    # def func(self, nums, index, dp):
    #     if index == 0:
    #         return nums[index]
    #     if index < 0:
    #         return 0
    #     if dp[index] != -1:
    #         return dp[index]
    #     pick = nums[index] + self.func(nums, index-2, dp)
    #     not_pick = 0 + self.func(nums, index-1, dp)
    #     dp[index] = max(pick, not_pick)
    #     return dp[index]
    
    # def rob(self, nums: List[int]) -> int:
    #     n = len(nums)
    #     dp = [-1] * n
    #     cost = self.func(nums, n-1, dp)
    #     return cost
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [-1] * n
        dp[0] = nums[0]
        for i in range(1,n):
            if i > 1:
                pick = nums[i] + dp[i-2]
            else:
                pick = nums[i]
            not_pick = 0 + dp[i-1]
            dp[i] = max(pick, not_pick)
        return dp[n-1]