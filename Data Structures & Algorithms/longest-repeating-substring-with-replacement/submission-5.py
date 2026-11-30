class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        left = 0
        right = 0
        n = len(s)
        max_str = 0
        for right in range(n):
            if s[right] not in count:
                count[s[right]] = 1
            else:
                count[s[right]] = count[s[right]] + 1
            while ((right - left + 1) - max(count.values())) > k:
                count[s[left]] = count[s[left]] - 1
                left = left + 1
            max_str = max(max_str, right - left + 1)
        return max_str
