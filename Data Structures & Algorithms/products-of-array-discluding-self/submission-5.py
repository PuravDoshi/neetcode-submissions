class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        left_prod = [1] * n
        right_prod = [1] * n
        final = [1] * n
        left = 1
        right = 1
        for i in range(n):
            left_prod[i] = left * left_prod[i]
            left = left * nums[i]
        for i in range(n-1, -1, -1):
            right_prod[i] = right * right_prod[i]
            right = right * nums[i]
        for i in range(n):
            final[i] = left_prod[i] * right_prod[i]
        return final