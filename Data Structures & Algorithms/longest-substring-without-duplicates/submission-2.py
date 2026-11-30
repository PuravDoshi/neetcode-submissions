class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        my_dict = {}
        max_str = 0
        n = len(s)
        left = 0
        right = 0
        for right in range(n):
            if s[right] in my_dict:
                left = max(left, my_dict[s[right]] + 1)
            my_dict[s[right]] = right
            max_str = max(max_str, (right - left + 1))
        return max_str
