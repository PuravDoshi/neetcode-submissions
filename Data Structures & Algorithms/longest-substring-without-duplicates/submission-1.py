class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        my_dict = {}
        left = 0
        right = 0
        max_str = 0
        n = len(s)
        while right < n:
            if s[right] in my_dict:
                left = max(left, (my_dict[s[right]]+1))
            max_str = max(max_str, (right-left+1))
            my_dict[s[right]] = right
            right = right + 1
        return max_str