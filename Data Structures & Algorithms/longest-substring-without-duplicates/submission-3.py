class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        my_dict = {}
        left = 0
        right = 0
        count = 0
        while right < n:
            if s[right] in my_dict:
                left = max(left, my_dict[s[right]] + 1)
            my_dict[s[right]] = right
            count = max(count, right - left + 1)
            right = right + 1
        return count