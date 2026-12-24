class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        myset = set()
        result = set()
        n = len(nums)
        for i in range(n):
            myset = set()
            for j in range(i+1,n):
                third = -(nums[i] + nums[j])
                if third in myset:
                    temp = [nums[i], nums[j], third]
                    temp.sort()
                    result.add(tuple(temp))
                myset.add(nums[j])
        final = []
        for i in result:
            final.append(list(i))
        return final