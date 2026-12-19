class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        arr = []
        for i in range(n+1):
            arr.append([])
        hash_map = {}
        for i in range(n):
            if nums[i] not in hash_map:
                hash_map[nums[i]] = 1
            else:
                hash_map[nums[i]] = hash_map[nums[i]] + 1
        for key,val in hash_map.items():
            arr[val].append(key)
        
        final = []
        for i in range(n,-1,-1):
            for j in arr[i]:
                final.append(j)
                k = k - 1
                if k == 0:
                    return final