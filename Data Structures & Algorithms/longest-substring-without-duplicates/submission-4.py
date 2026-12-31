class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        hash_map = {}
        n = len(s)
        left = 0
        right = 0
        length = 0
        for i in range(n):
            if s[i] not in hash_map:
                hash_map[s[i]] = i
            else:
                left = max(left, hash_map[s[i]] + 1)
                hash_map[s[i]] = i
            length = max(length, (right - left + 1))
            right = right + 1
        return length