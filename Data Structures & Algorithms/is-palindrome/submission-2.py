class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        final = ""
        for i in range(len(s)):
            if (s[i] >= "a" and s[i] <= "z") or (s[i] >= "0" and s[i] <= "9"):
                final = final + s[i]
        n = len(final)
        low = 0
        high = n-1
        while low <= high:
            if final[low] != final[high]:
                return False
            low = low + 1
            high = high - 1
        return True