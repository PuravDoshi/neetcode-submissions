class Solution:
#   def func(self, nums, index, dp):
#         if index == 0:
#             return nums[index]
#         if index < 0:
#             return 0
#         if dp[index] != -1:
#             return dp[index]
#         pick = nums[index] + self.func(nums, index-2, dp)
#         not_pick = 0 + self.func(nums, index-1, dp)
#         dp[index] = max(pick, not_pick)
#         return dp[index]

#   def rob(self, nums: List[int]) -> int:
#         n = len(nums)
#         if n == 1:
#             return nums[0]

#         arr1 = nums[:n-1]
#         arr2 = nums[1:]
#         dp = [-1] * len(arr1)
#         o1 = self.func(arr1, len(arr1)-1, dp)
#         dp = [-1] * len(arr2)
#         o2 = self.func(arr2, len(arr2)-1, dp)
#         return max(o1,o2)
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]

        arr1 = nums[:n-1]
        arr2 = nums[1:]

        def solve(nums, index):
            n = len(nums)
            dp = [-1] * n
            dp[0] = nums[0]
            for i in range(1,n):
                if i > 1:
                    pick = nums[i] + dp[i-2]
                else:
                    pick = nums[i]
                not_pick = 0 + dp[i-1]
                dp[i] = max(pick,not_pick)
            return dp
        
        a = solve(arr1, n-2)
        b = solve(arr2, n-2)
        return max(a[n-2],b[n-2])
        