class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        n1 = len(s1)
        n2 = len(s2)
        s1_map = {}
        s2_map = {}
        for i in range(n1):
            if s1[i] not in s1_map:
                s1_map[s1[i]] = 1
            else:
                s1_map[s1[i]] = s1_map[s1[i]] + 1
        for i in range(n1):
            if s2[i] not in s2_map:
                s2_map[s2[i]] = 1
            else:
                s2_map[s2[i]] = s2_map[s2[i]] + 1
        left = 0
        for right in range(n1, n2):
            if s1_map == s2_map:
                return True
            if s2[right] not in s2_map:
                s2_map[s2[right]] = 1
            else:
                s2_map[s2[right]] = s2_map[s2[right]] + 1
            
            s2_map[s2[left]] = s2_map[s2[left]] - 1
            if s2_map[s2[left]] == 0:
                del s2_map[s2[left]]
            left = left + 1
        return s1_map == s2_map