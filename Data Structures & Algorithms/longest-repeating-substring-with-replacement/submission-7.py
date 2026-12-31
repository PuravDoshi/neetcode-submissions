class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        hash_map = {}
        n = len(s)
        left = 0
        right = 0
        res = 0
        for i in range(n):
            if s[i] not in hash_map:
                hash_map[s[i]] = 1
            else:
                hash_map[s[i]] = hash_map[s[i]] + 1
            while ((right-left+1) - max(hash_map.values())) > k:
                hash_map[s[left]] = hash_map[s[left]] - 1
                left = left + 1
            res = max(res, right-left+1)
            right = right + 1
        return res
