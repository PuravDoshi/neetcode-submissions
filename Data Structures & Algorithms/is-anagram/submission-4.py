class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_map = [0] * 26
        t_map = [0] * 26
        n1 = len(s)
        n2 = len(t)
        if n1 != n2:
            return False
        for i in range(n1):
            s_map[ord(s[i]) - 97] = s_map[ord(s[i]) - 97] + 1
        for i in range(n2):
            t_map[ord(t[i]) - 97] = t_map[ord(t[i]) - 97] + 1
        return s_map == t_map