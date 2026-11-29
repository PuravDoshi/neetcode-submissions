class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n1 = len(s1)
        s1_arr = [0] * 26
        for i in range(n1):
            s1_arr[ord(s1[i]) - 97] = s1_arr[ord(s1[i]) - 97] + 1
        n2 = len(s2)
        left = 0
        right = n1 - 1
        while right < n2:
            s2_arr = [0] * 26
            for i in range(left, right + 1):
                s2_arr[ord(s2[i]) - 97] = s2_arr[ord(s2[i]) - 97] + 1
            if s1_arr == s2_arr:
                return True
            left = left + 1
            right = right + 1
        return False
                
