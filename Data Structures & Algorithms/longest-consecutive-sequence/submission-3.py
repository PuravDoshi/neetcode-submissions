class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        max_count= float("-inf")
        myset = set()
        n = len(nums)
        if n == 0:
            return 0
        for i in range(n):
            myset.add(nums[i])
        for i in myset:
            count = 1
            x = i
            if i - 1 in myset:
                continue
            while x + 1 in myset:
                count = count + 1
                x = x + 1
            max_count = max(max_count, count)
        return max_count